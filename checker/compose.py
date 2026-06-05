from __future__ import annotations

from copy import deepcopy
from typing import Any


def compose_instance(scenario: dict[str, Any], case: dict[str, Any]) -> dict[str, Any]:
    """Combine a map scenario and a test case into one checker instance."""
    instance = deepcopy(scenario)
    instance["id"] = case["id"]
    instance["case_id"] = case["id"]
    instance["scenario_id"] = scenario["id"]
    instance["tier"] = case.get("tier", scenario.get("tier"))
    instance["robots"] = deepcopy(case.get("robots", []))
    instance["tasks"] = deepcopy(case.get("tasks", []))
    instance["initial_state"] = deepcopy(case.get("initial_state", {}))
    instance["par_makespan"] = case.get("par_makespan", scenario.get("par_makespan"))
    instance["ideal_action_count"] = case.get("ideal_action_count", scenario.get("ideal_action_count"))
    return instance
