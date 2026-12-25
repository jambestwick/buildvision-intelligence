"""JSON command-line interface for BuildVision."""
import argparse,json,sys
from .assessment import assess_progress,summarize_quality

def main(argv=None):
    parser=argparse.ArgumentParser(description="Construction progress and quality evidence summary")
    parser.add_argument("input",help="JSON file with work_packages and observations")
    args=parser.parse_args(argv)
    try:
        with open(args.input,encoding="utf-8") as f: data=json.load(f)
        result={"progress":assess_progress(data.get("work_packages",[])),
                "quality":summarize_quality(data.get("observations",[])),
                "decision_status":"human_review_required"}
        print(json.dumps(result,ensure_ascii=False,indent=2)); return 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(f"input error: {exc}",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
