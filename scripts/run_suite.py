from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from checker.compose import compose_instance
from checker.evaluator import evaluate_plan
from checker.loader import load_config, load_json


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", required=True, type=Path)
    parser.add_argument("--cases", default=ROOT / "cases", type=Path)
    parser.add_argument("--plans", required=True, type=Path)
    parser.add_argument("--config", default=ROOT / "configs" / "scoring.yaml", type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()

    config = load_config(args.config)
    results = []
    cases_root = args.cases
    for case_path in sorted(cases_root.glob("*/*.json")):
        if case_path.name.endswith(".plan.json"):
            continue
        case = load_json(case_path)
        tier = case_path.parent.name
        scenario_path = args.suite / tier / f"{case['scenario']}.json"
        plan_path = args.plans / tier / f"{case_path.stem}.plan.json"
        if not plan_path.exists():
            results.append({
                "scenario_id": case_path.stem,
                "valid": False,
                "score": 0.0,
                "errors": [f"missing plan: {plan_path}"],
            })
            continue
        scenario = compose_instance(load_json(scenario_path), case)
        results.append(evaluate_plan(scenario, load_json(plan_path), config))

    args.report.parent.mkdir(parents=True, exist_ok=True)
    summary = {
        "total": len(results),
        "valid": sum(1 for r in results if r.get("valid")),
        "average_score": round(sum(r.get("score", 0.0) for r in results) / len(results), 6) if results else 0.0,
        "results": results,
    }
    args.report.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["valid"] == summary["total"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
