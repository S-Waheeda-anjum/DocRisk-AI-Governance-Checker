
# DocRisk — AI Governance & Risk Checker

DocRisk is a small, explainable Python project that screens policy documents against
12 AI governance controls. It returns structured findings with severity, source quotes,
suggested controls, TF-IDF retrieved context, and a quote-grounding flag.

> **Important:** This is a learning/demo tool, not legal advice, an audit opinion,
> a certification, or proof that an organization complies with any law or framework.

## Features

- `docrisk` Python package with 12 labelled governance controls.
- TXT, Markdown, PDF and DOCX document loading.
- TF-IDF retrieval over source sentences (retrieval supports evidence discovery; it
  does not itself prove compliance).
- Offline rules mode.
- Optional LLM extension interface with strict exact-substring quote verification.
- Structured JSON report with control status, severity, evidence quote and recommendation.
- 12 hand-labelled sample policies and per-control accuracy, precision, recall and
  quote-grounding evaluation.
- Unit tests with pytest.
- Optional Streamlit upload UI.

## Install

Python 3.10+ is required.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
```

Optional UI and LLM HTTP client dependencies:

```bash
pip install -e ".[ui,llm]"
```

## Run the checker

```bash
docrisk sample_policies/03_privacy.txt --mode rules --output report.json
```

Or use the library:

```python
from docrisk import RiskAnalyzer
from docrisk.loader import load_document

text = load_document("policy.docx")
report = RiskAnalyzer(mode="rules").analyze_text(text, "policy.docx")
print(report["summary"])
```

## Streamlit upload interface

```bash
streamlit run src/docrisk/streamlit_app.py
```

The optional UI currently runs the offline rules analyzer. It accepts `.txt`, `.md`,
`.pdf`, and `.docx` uploads and provides a JSON download.

## LLM mode

The core package deliberately does not bind to a specific model vendor. Supply an
adapter implementing:

```python
class MyLLMAdapter:
    def suggest(self, source_text, controls, findings):
        # Return {control_id: {"evidence_quote": "...",
        #                     "suggested_control": "..."}}
        ...
```

Then call `RiskAnalyzer(mode="llm", llm_client=MyLLMAdapter())`.

LLM output is advisory. A proposed quote is accepted only if it appears verbatim in
the original document. An ungrounded quote is rejected and recorded. This check
prevents fabricated quotations, but does not prevent incorrect interpretations of
genuine quotations.

## Evaluation

The sample benchmark has 12 short synthetic policies. Labels are manually curated
and each sample has a binary label for all 12 controls. Run:

```bash
python scripts/evaluate_samples.py
```

This writes `evaluation_report.json` with accuracy, precision, recall per control,
micro-averaged metrics, and the quote-grounding rate.

**Interpret the scores cautiously:** the dataset is tiny, synthetic, and deliberately
focused on one control per document. It is not representative of real policy language.
Metrics are useful for regression checks, not claims of real-world model performance.

## Output semantics

- `evidence_found`: a positive phrase matched a control pattern.
- `gap_or_negative_evidence`: a phrase matched but the sentence appears negated.
- `no_evidence_found`: no configured phrase was found. This means *not found in the
  supplied text*, not necessarily absent from the organization's actual practices.
- Severity is a heuristic priority label. A positive match is assigned `low` severity
  to indicate a detected item, not a low risk rating. Gaps use the control's default
  severity.

## Limitations and risks

1. **Keyword dependence:** paraphrases, implicit controls, and unusual terminology may
   be missed; generic phrase matches may be false positives.
2. **Negation is simplistic:** the heuristic can misread complex grammar, exceptions,
   and scope. Human review is required.
3. **No legal mapping:** controls are a compact educational library, not a complete
   mapping to ISO, NIST, EU AI Act, or any jurisdiction's law.
4. **No proof of implementation:** policy language does not show that controls operate
   effectively in practice.
5. **Document extraction:** scanned PDFs need OCR, which is not included. Extraction
   quality can affect findings.
6. **Privacy/security:** do not upload confidential, personal, regulated, or
   commercially sensitive documents to an environment unless authorized. This demo
   has no database, authentication, encryption-at-rest, or retention-management layer.
7. **LLM risks:** model outputs may be wrong, biased, incomplete, or prompt-injected by
   document content. Treat documents as untrusted input; never execute their content.
   The quote verifier validates exact text only, not semantic correctness.
8. **Evaluation limits:** 12 synthetic samples are far too small to support broad
   accuracy claims. Build a larger, independently reviewed benchmark before deployment.

## Project structure

```text
docrisk_project/
├── pyproject.toml
├── README.md
├── src/docrisk/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── controls.py
│   ├── evaluation.py
│   ├── loader.py
│   ├── retrieval.py
│   ├── cli.py
│   └── streamlit_app.py
├── sample_policies/   # 12 synthetic policies + labels.json
├── scripts/evaluate_samples.py
└── tests/
```

## Resume-ready project entry

**DocRisk — AI Governance & Risk Checker | Python, scikit-learn, TF-IDF, NLP, pytest**
- Built a Python tool to screen policy documents against 12 AI governance controls and
  generate structured risk findings with severity, evidence quotes, and recommended controls.
- Implemented TF-IDF evidence retrieval and exact-source quote verification, with an
  extensible rules/LLM analysis interface.
- Created a 12-document labelled evaluation set and automated per-control accuracy,
  precision, recall, and evidence-grounding metrics; added unit tests and documentation.

Only add measured metric values to a resume after running the benchmark and reviewing
its limitations.
