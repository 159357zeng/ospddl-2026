from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from checker.compose import compose_instance
from checker.evaluator import evaluate_plan
from checker.loader import load_config, load_json


def main() -> int:
    parser = argparse.ArgumentParser(description="Run one contestant solver and judge its plan.")
    parser.add_argument("--solver", required=True, help="solver command template")
    parser.add_argument("--scenario", required=True, type=Path)
    parser.add_argument("--case", required=True, type=Path)
    parser.add_argument("--plan", required=True, type=Path)
    parser.add_argument("--config", default=ROOT / "configs" / "scoring.yaml", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()

    args.plan.parent.mkdir(parents=True, exist_ok=True)
    command = args.solver.format(
        scenario=str(args.scenario),
        case=str(args.case),
        output=str(args.plan),
    )
    subprocess.run(shlex.split(command, posix=(os.name != "nt")), cwd=ROOT, check=True)

    scenario = compose_instance(load_json(args.scenario), load_json(args.case))
    result = evaluate_plan(scenario, load_json(args.plan), load_config(args.config))
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
