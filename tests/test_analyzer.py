
from docrisk.analyzer import RiskAnalyzer
from docrisk.controls import CONTROLS

def test_has_twelve_controls():
    assert len(CONTROLS) == 12

def test_positive_evidence_is_returned_and_grounded():
    text = "A designated owner is responsible for each AI system."
    report = RiskAnalyzer().analyze_text(text)
    finding = next(f for f in report["findings"] if f["control_id"] == "GOV-01")
    assert finding["status"] == "evidence_found"
    assert finding["evidence_quote"] == text
    assert finding["grounded"] is True

def test_missing_evidence_is_a_gap():
    report = RiskAnalyzer().analyze_text("This policy covers office stationery.")
    finding = next(f for f in report["findings"] if f["control_id"] == "GOV-06")
    assert finding["status"] == "no_evidence_found"
    assert finding["evidence_quote"] is None

def test_negated_evidence_is_not_positive():
    report = RiskAnalyzer().analyze_text("There is no human review for automated decisions.")
    finding = next(f for f in report["findings"] if f["control_id"] == "GOV-02")
    assert finding["status"] == "gap_or_negative_evidence"

def test_quote_verifier_requires_exact_source_substring():
    assert RiskAnalyzer.verify_quote("source sentence", "A source sentence appears.")
    assert not RiskAnalyzer.verify_quote("invented quote", "A source sentence appears.")

def test_llm_mode_requires_client():
    import pytest
    with pytest.raises(ValueError):
        RiskAnalyzer(mode="llm").analyze_text("policy text")

def test_llm_unverifiable_quote_is_rejected():
    class FakeLLM:
        def suggest(self, source_text, controls, findings):
            return {"GOV-01":{"evidence_quote":"This quote is fabricated."}}
    report = RiskAnalyzer(mode="llm", llm_client=FakeLLM()).analyze_text(
        "A designated owner is responsible for each AI system."
    )
    f = next(x for x in report["findings"] if x["control_id"] == "GOV-01")
    assert f["llm_suggestion_accepted"] is False
    assert f["grounded"] is True  # original rules evidence remains grounded
