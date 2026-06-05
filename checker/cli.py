from __future__ import annotations

import argparse
import json
from pathlib import Path

from .compose import compose_instance
from .evaluator import evaluate_plan
from .loader import load_config, load_json


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m checker")
    sub = parser.add_subparsers(dest="command", required=True)

    evaluate = sub.add_parser("evaluate", help="evaluate one action sequence")
    evaluate.add_argument("--scenario", required=True, type=Path)
    evaluate.add_argument("--case", type=Path, help="test case JSON; optional for legacy combined scenario files")
    evaluate.add_argument("--plan", required=True, type=Path)
    evaluate.add_argument("--config", required=True, type=Path)
    evaluate.add_argument("--json", action="store_true", help="print only JSON")

    args = parser.parse_args()
    if args.command == "evaluate":
        scenario = load_json(args.scenario)
        if args.case:
            scenario = compose_instance(scenario, load_json(args.case))
        plan = load_json(args.plan)
        config = load_config(args.config)
        result = evaluate_plan(scenario, plan, config)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"scenario: {result['scenario_id']}")
            print(f"valid: {result['valid']}")
            print(f"score: {result['score']:.3f}")
            print(f"completed: {result['completed_tasks']}/{result['total_tasks']}")
            print(f"makespan: {result['metrics']['makespan']}")
            print(f"wait_time: {result['metrics']['wait_time']}")
            if result["errors"]:
                print("errors:")
                for error in result["errors"]:
                    print(f"  - {error}")
        return 0 if result["valid"] else 2
    return 1
