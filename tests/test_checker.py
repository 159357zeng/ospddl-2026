from __future__ import annotations

import json
from pathlib import Path

import pytest

from baseline.generate_baseline import generate_plan
from checker.compose import compose_instance
from checker.evaluator import evaluate_plan
from checker.loader import load_config as load_config_file

ROOT = Path(__file__).resolve().parents[1]


def load_config() -> dict:
    return load_config_file(ROOT / "configs" / "scoring.yaml")


@pytest.mark.parametrize("case_path", sorted((ROOT / "cases").glob("*/*.json")))
def test_serial_baseline_is_valid_for_all_cases(case_path: Path) -> None:
    case = json.loads(case_path.read_text(encoding="utf-8"))
    scenario_path = ROOT / "scenarios" / case_path.parent.name / f"{case['scenario']}.json"
    scenario = compose_instance(json.loads(scenario_path.read_text(encoding="utf-8")), case)
    result = evaluate_plan(scenario, generate_plan(scenario), load_config())
    assert result["valid"], result["errors"]
    assert result["completed_tasks"] == result["total_tasks"]


@pytest.mark.parametrize("plan_path", sorted((ROOT / "reference_plans").glob("*/*.json")))
def test_reference_plans_are_valid_and_score_above_baseline(plan_path: Path) -> None:
    tier = plan_path.parent.name
    case_path = ROOT / "cases" / tier / f"{plan_path.stem.replace('.plan', '')}.json"
    case = json.loads(case_path.read_text(encoding="utf-8"))
    scenario_path = ROOT / "scenarios" / tier / f"{case['scenario']}.json"
    scenario = compose_instance(json.loads(scenario_path.read_text(encoding="utf-8")), case)
    config = load_config()
    baseline = evaluate_plan(scenario, generate_plan(scenario), config)
    reference = evaluate_plan(scenario, json.loads(plan_path.read_text(encoding="utf-8")), config)
    assert reference["valid"], reference["errors"]
    assert reference["score"] >= baseline["score"]


@pytest.mark.parametrize(
    ("scenario_rel", "plan_rel", "expected"),
    [
        ("basic/case_001.json", "basic_incomplete.plan.json", "missing completed tasks"),
        ("basic/case_001.json", "basic_illegal_edge.plan.json", "illegal edge"),
        ("deadlock/case_001.json", "deadlock_resource_conflict.plan.json", "resource conflict"),
        ("heterogeneous/case_001.json", "heterogeneous_missing_scan.plan.json", "requires state"),
        ("heterogeneous/case_001.json", "heterogeneous_wrong_capability.plan.json", "robot lacks scan capability"),
    ],
)
def test_invalid_plan_fixtures_are_rejected(scenario_rel: str, plan_rel: str, expected: str) -> None:
    case = json.loads((ROOT / "cases" / scenario_rel).read_text(encoding="utf-8"))
    scenario_path = ROOT / "scenarios" / Path(scenario_rel).parent / f"{case['scenario']}.json"
    scenario = compose_instance(json.loads(scenario_path.read_text(encoding="utf-8")), case)
    plan = json.loads((ROOT / "tests" / "invalid_plans" / plan_rel).read_text(encoding="utf-8"))
    result = evaluate_plan(scenario, plan, load_config())
    assert not result["valid"]
    assert any(expected in error for error in result["errors"])


def test_rejects_node_collision() -> None:
    case = json.loads((ROOT / "cases" / "basic" / "case_001.json").read_text(encoding="utf-8"))
    scenario_map = json.loads((ROOT / "scenarios" / "basic" / f"{case['scenario']}.json").read_text(encoding="utf-8"))
    scenario = compose_instance(scenario_map, case)
    plan = {
        "id": "bad_node_collision",
        "scenario": scenario["id"],
        "actions": [
            {"time": 0, "robot": "bot_a", "action": "move", "from": "depot_a", "to": "shelf_a", "duration": 1},
            {"time": 1, "robot": "bot_a", "action": "pickup", "task": "deliver_a", "duration": 1},
            {"time": 2, "robot": "bot_a", "action": "move", "from": "shelf_a", "to": "drop_a", "duration": 1},
            {"time": 3, "robot": "bot_a", "action": "drop", "task": "deliver_a", "duration": 1},
            {"time": 0, "robot": "bot_b", "action": "move", "from": "depot_b", "to": "shelf_b", "duration": 1},
            {"time": 1, "robot": "bot_b", "action": "pickup", "task": "deliver_b", "duration": 1},
            {"time": 2, "robot": "bot_b", "action": "move", "from": "shelf_b", "to": "drop_b", "duration": 1},
            {"time": 3, "robot": "bot_b", "action": "drop", "task": "deliver_b", "duration": 1},
            {"time": 4, "robot": "bot_b", "action": "move", "from": "drop_b", "to": "shelf_b", "duration": 1}
        ],
    }
    # Create a real collision by temporarily connecting drop_b to drop_a.
    scenario["map"]["edges"].append({"from": "drop_b", "to": "drop_a", "bidirectional": True, "travel_time": 1})
    plan["actions"][-1] = {"time": 4, "robot": "bot_b", "action": "move", "from": "drop_b", "to": "drop_a", "duration": 1}
    result = evaluate_plan(scenario, plan, load_config())
    assert not result["valid"]
    assert any("node collision" in e for e in result["errors"])


def test_rejects_resource_conflict() -> None:
    case = json.loads((ROOT / "cases" / "deadlock" / "case_001.json").read_text(encoding="utf-8"))
    scenario = compose_instance(
        json.loads((ROOT / "scenarios" / "deadlock" / f"{case['scenario']}.json").read_text(encoding="utf-8")),
        case,
    )
    plan = {
        "id": "bad_resource_conflict",
        "scenario": scenario["id"],
        "actions": [
            {"time": 0, "robot": "bot_w", "action": "move", "from": "north_parking", "to": "west", "duration": 1},
            {"time": 1, "robot": "bot_w", "action": "pickup", "task": "west_to_east", "duration": 1},
            {"time": 2, "robot": "bot_w", "action": "move", "from": "west", "to": "corridor_w", "duration": 1, "resource": "single_lane"},
            {"time": 0, "robot": "bot_e", "action": "move", "from": "south_parking", "to": "east", "duration": 1},
            {"time": 1, "robot": "bot_e", "action": "pickup", "task": "east_to_west", "duration": 1},
            {"time": 2, "robot": "bot_e", "action": "move", "from": "east", "to": "corridor_e", "duration": 1, "resource": "single_lane"}
        ],
    }
    result = evaluate_plan(scenario, plan, load_config())
    assert not result["valid"]
    assert any("resource conflict" in e for e in result["errors"])


def test_rejects_unmet_heterogeneous_precondition() -> None:
    case = json.loads((ROOT / "cases" / "heterogeneous" / "case_001.json").read_text(encoding="utf-8"))
    scenario = compose_instance(
        json.loads((ROOT / "scenarios" / "heterogeneous" / f"{case['scenario']}.json").read_text(encoding="utf-8")),
        case,
    )
    plan = {
        "id": "bad_missing_scan",
        "scenario": scenario["id"],
        "actions": [
            {"time": 0, "robot": "ground_1", "action": "move", "from": "ground_home", "to": "loading", "duration": 1},
            {"time": 1, "robot": "ground_1", "action": "pickup", "task": "deliver_service", "duration": 1},
            {"time": 2, "robot": "ground_1", "action": "move", "from": "loading", "to": "gate_w", "duration": 1},
            {"time": 3, "robot": "ground_1", "action": "move", "from": "gate_w", "to": "gate_e", "duration": 1, "resource": "gate_lane"},
            {"time": 4, "robot": "ground_1", "action": "move", "from": "gate_e", "to": "service", "duration": 1},
            {"time": 5, "robot": "ground_1", "action": "drop", "task": "deliver_service", "duration": 1}
        ],
    }
    result = evaluate_plan(scenario, plan, load_config())
    assert not result["valid"]
    assert any("requires state" in e or "unmet task preconditions" in e for e in result["errors"])
