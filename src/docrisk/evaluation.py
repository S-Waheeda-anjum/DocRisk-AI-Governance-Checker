
"""Evaluate binary control evidence labels and evidence quote grounding."""
from collections import defaultdict

def evaluate(dataset, analyzer):
    totals = defaultdict(lambda: {"tp":0, "fp":0, "fn":0, "tn":0})
    grounded = total_quotes = 0
    for item in dataset:
        report = analyzer.analyze_text(item["text"], item.get("name", "sample"))
        predicted = {f["control_id"]: f["status"] == "evidence_found" for f in report["findings"]}
        truth = item["labels"]
        for control_id, actual in truth.items():
            pred = predicted.get(control_id, False)
            t = totals[control_id]
            if pred and actual: t["tp"] += 1
            elif pred and not actual: t["fp"] += 1
            elif not pred and actual: t["fn"] += 1
            else: t["tn"] += 1
        for f in report["findings"]:
            if f["evidence_quote"]:
                total_quotes += 1
                grounded += bool(f["grounded"])
    per_control = {}
    sums = {"tp":0,"fp":0,"fn":0,"tn":0}
    for cid, t in totals.items():
        sums = {k:sums[k]+t[k] for k in sums}
        precision = t["tp"]/(t["tp"]+t["fp"]) if t["tp"]+t["fp"] else 0.0
        recall = t["tp"]/(t["tp"]+t["fn"]) if t["tp"]+t["fn"] else 0.0
        accuracy = (t["tp"]+t["tn"])/sum(t.values()) if sum(t.values()) else 0.0
        per_control[cid] = {**t, "accuracy":round(accuracy,4),
                            "precision":round(precision,4), "recall":round(recall,4)}
    n = sum(sums.values())
    return {
        "per_control": per_control,
        "micro": {
            **sums,
            "accuracy": round((sums["tp"]+sums["tn"])/n,4) if n else 0.0,
            "precision": round(sums["tp"]/(sums["tp"]+sums["fp"]),4) if sums["tp"]+sums["fp"] else 0.0,
            "recall": round(sums["tp"]/(sums["tp"]+sums["fn"]),4) if sums["tp"]+sums["fn"] else 0.0,
        },
        "grounding_rate": round(grounded/total_quotes,4) if total_quotes else 1.0,
        "grounded_quotes": grounded, "quotes_checked": total_quotes,
        "samples": len(dataset),
    }
