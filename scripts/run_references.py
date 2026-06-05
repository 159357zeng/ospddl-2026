from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from checker.compose import compose_instance
from checker.evaluator import evaluate_plan
from checker.loader import load_config, load_json


def main() -> int:
    config = load_config(ROOT / "configs" / "scoring.yaml")
    results = []
    for plan_path in sorted((ROOT / "reference_plans").glob("*/*.json")):
        tier = plan_path.parent.name
        case_id = plan_path.stem.replace(".plan", "")
        case_path = ROOT / "cases" / tier / f"{case_id}.json"
        case = load_json(case_path)
        scenario_path = ROOT / "scenarios" / tier / f"{case['scenario']}.json"
        scenario = compose_instance(load_json(scenario_path), case)
        result = evaluate_plan(scenario, load_json(plan_path), config)
        results.append(result)
    summary = {
        "total": len(results),
        "valid": sum(1 for r in results if r["valid"]),
        "average_score": round(sum(r["score"] for r in results) / len(results), 6) if results else 0.0,
        "results": results,
    }
    out = ROOT / "reports" / "reference_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["valid"] == summary["total"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
