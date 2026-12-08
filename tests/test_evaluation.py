
import json
from pathlib import Path
from docrisk.analyzer import RiskAnalyzer
from docrisk.evaluation import evaluate

def test_evaluation_returns_metrics():
    base = Path(__file__).parents[1] / "sample_policies"
    labels = json.loads((base/"labels.json").read_text())
    dataset = [{"name":name, "text":(base/name).read_text(), "labels": lab}
               for name, lab in labels.items()]
    result = evaluate(dataset, RiskAnalyzer())
    assert result["samples"] == 12
    assert len(result["per_control"]) == 12
    assert 0 <= result["grounding_rate"] <= 1
    for metric in result["per_control"].values():
        assert 0 <= metric["accuracy"] <= 1
        assert 0 <= metric["precision"] <= 1
        assert 0 <= metric["recall"] <= 1
