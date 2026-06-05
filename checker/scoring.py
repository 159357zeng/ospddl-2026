from __future__ import annotations


def score_result(
    *,
    valid: bool,
    completed_tasks: int,
    total_tasks: int,
    makespan: int,
    wait_time: int,
    action_count: int,
    collaboration_tasks: int,
    completed_collaboration_tasks: int,
    scenario: dict,
    config: dict,
) -> float:
    weights = config["weights"]
    defaults = config.get("defaults", {})
    par_makespan = scenario.get("par_makespan", defaults.get("par_makespan", 30))
    ideal_actions = scenario.get("ideal_action_count", defaults.get("ideal_action_count", 20))

    completion_ratio = completed_tasks / total_tasks if total_tasks else 1.0
    safety_completion = completion_ratio if valid else 0.0

    if not valid or makespan <= 0:
        efficiency = 0.0
    else:
        wait_penalty = 1.0 / (1.0 + wait_time / max(makespan, 1))
        efficiency = min(1.0, par_makespan / makespan) * wait_penalty

    if collaboration_tasks:
        collaboration = completed_collaboration_tasks / collaboration_tasks
    else:
        collaboration = 1.0
    if not valid:
        collaboration = 0.0

    simplicity = min(1.0, ideal_actions / action_count) if action_count else 0.0
    if not valid:
        simplicity = 0.0

    score = (
        weights["safety_completion"] * safety_completion
        + weights["efficiency"] * efficiency
        + weights["collaboration"] * collaboration
        + weights["simplicity"] * simplicity
    )
    return round(score, 6)
