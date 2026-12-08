
import argparse, json
from .loader import load_document
from .analyzer import RiskAnalyzer

def main():
    parser = argparse.ArgumentParser(description="Evidence-grounded AI governance risk checker")
    parser.add_argument("document", help="Policy document (.txt, .md, .pdf, .docx)")
    parser.add_argument("--mode", choices=["rules","llm"], default="rules")
    parser.add_argument("--output", help="Write JSON report to this path")
    args = parser.parse_args()
    analyzer = RiskAnalyzer(mode=args.mode)
    report = analyzer.analyze_text(load_document(args.document), args.document)
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f: f.write(rendered)
    print(rendered)

if __name__ == "__main__":
    main()
