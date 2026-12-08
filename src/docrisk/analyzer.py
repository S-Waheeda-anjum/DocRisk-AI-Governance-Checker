
"""Rules-first risk analysis with optional LLM suggestions and quote verification."""
import re
from .controls import CONTROLS
from .retrieval import split_sentences, TfidfRetriever

NEGATIONS = re.compile(r"\b(no|not|never|without|prohibit(?:ed)?|lack(?:s|ing)?|does not|will not)\b", re.I)

class RiskAnalyzer:
    def __init__(self, controls=None, mode="rules", llm_client=None, retrieval_top_k=5):
        if mode not in {"rules", "llm"}:
            raise ValueError("mode must be 'rules' or 'llm'")
        self.controls = controls or CONTROLS
        self.mode = mode
        self.llm_client = llm_client
        self.retrieval_top_k = retrieval_top_k

    @staticmethod
    def _pattern_hits(sentence, patterns):
        lower = sentence.lower()
        return [p for p in patterns if p.lower() in lower]

    def analyze_text(self, text, document_name="pasted text"):
        sentences = split_sentences(text)
        retriever = TfidfRetriever(sentences)
        findings = []
        for control in self.controls:
            hits = []
            for sentence in sentences:
                patterns = self._pattern_hits(sentence, control["patterns"])
                if patterns:
                    hits.append({"quote": sentence, "matched_terms": patterns,
                                 "negated": bool(NEGATIONS.search(sentence))})
            if hits:
                # Negative evidence is not treated as proof of a control being implemented.
                positive = [h for h in hits if not h["negated"]]
                if positive:
                    best = max(positive, key=lambda h: len(h["matched_terms"]))
                    status, severity = "evidence_found", "low"
                    quote = best["quote"]
                    matched = best["matched_terms"]
                else:
                    best = hits[0]
                    status, severity = "gap_or_negative_evidence", control["severity"]
                    quote, matched = best["quote"], best["matched_terms"]
                findings.append({
                    "control_id": control["id"], "control": control["name"],
                    "status": status, "severity": severity, "evidence_quote": quote,
                    "matched_terms": matched, "suggested_control": control["recommendation"],
                    "grounded": self.verify_quote(quote, text),
                })
            else:
                findings.append({
                    "control_id": control["id"], "control": control["name"],
                    "status": "no_evidence_found", "severity": control["severity"],
                    "evidence_quote": None, "matched_terms": [],
                    "suggested_control": control["recommendation"], "grounded": None,
                })

        # TF-IDF retrieval is attached to every finding to make the RAG-style evidence
        # discovery inspectable; it does not independently establish compliance.
        for finding, control in zip(findings, self.controls):
            finding["retrieved_context"] = retriever.search(
                " ".join([control["name"]] + control["patterns"]), self.retrieval_top_k
            )
        if self.mode == "llm" and self.llm_client is not None:
            self._apply_llm_suggestions(text, findings)
        elif self.mode == "llm" and self.llm_client is None:
            raise ValueError("LLM mode requires an llm_client. Rules mode works offline.")
        grounded_quotes = [f for f in findings if f["evidence_quote"]]
        grounding_rate = (sum(bool(f["grounded"]) for f in grounded_quotes) / len(grounded_quotes)
                          if grounded_quotes else 1.0)
        return {
            "document": document_name, "mode": self.mode,
            "summary": {
                "controls_checked": len(self.controls),
                "evidence_found": sum(f["status"] == "evidence_found" for f in findings),
                "gaps_or_negative_evidence": sum(f["status"] == "gap_or_negative_evidence" for f in findings),
                "no_evidence": sum(f["status"] == "no_evidence_found" for f in findings),
                "grounding_rate": round(grounding_rate, 4),
            },
            "findings": findings,
            "disclaimer": "Heuristic screening only; not legal advice, certification, or proof of compliance."
        }

    @staticmethod
    def verify_quote(quote, source_text):
        """Verify that a proposed quote is an exact substring of the source."""
        return bool(quote) and quote in source_text

    def _apply_llm_suggestions(self, source_text, findings):
        """Ask a compatible client for suggestions, but accept only source-grounded quotes.

        llm_client must expose suggest(source_text, controls, findings) and return a
        mapping keyed by control_id with optional evidence_quote/suggested_control.
        """
        suggestions = self.llm_client.suggest(source_text, self.controls, findings) or {}
        for finding in findings:
            suggestion = suggestions.get(finding["control_id"], {})
            quote = suggestion.get("evidence_quote")
            if quote and self.verify_quote(quote, source_text):
                finding["evidence_quote"] = quote
                finding["grounded"] = True
                finding["llm_suggestion_accepted"] = True
            elif quote:
                finding["llm_suggestion_accepted"] = False
                finding["llm_quote_rejected"] = "Quote was not found verbatim in the source document."
            if suggestion.get("suggested_control"):
                finding["llm_suggested_control"] = suggestion["suggested_control"]
