
import json
from pathlib import Path
from docrisk.analyzer import RiskAnalyzer
from docrisk.evaluation import evaluate

root = Path(__file__).parents[1] / "sample_policies"
labels = json.loads((root/"labels.json").read_text())
dataset = [{"name":name, "text":(root/name).read_text(), "labels": values}
           for name, values in labels.items()]
result = evaluate(dataset, RiskAnalyzer(mode="rules"))
out = Path(__file__).parents[1] / "evaluation_report.json"
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
