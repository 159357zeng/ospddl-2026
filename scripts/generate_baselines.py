from __future__ import annotations

import json
import sys
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from baseline.generate_baseline import generate_plan
from checker.compose import compose_instance


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--suite", default=ROOT / "scenarios", type=Path)
    parser.add_argument("--cases", default=ROOT / "cases", type=Path)
    parser.add_argument("--out", default=ROOT / "outputs", type=Path)
    args = parser.parse_args()

    for case_path in sorted(args.cases.glob("*/*.json")):
        tier = case_path.parent.name
        case = json.loads(case_path.read_text(encoding="utf-8"))
        scenario_path = args.suite / tier / f"{case['scenario']}.json"
        scenario = compose_instance(json.loads(scenario_path.read_text(encoding="utf-8")), case)
        out = args.out / tier / f"{case_path.stem}.plan.json"
        plan = generate_plan(scenario)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
