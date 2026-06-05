from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Any

from .scoring import score_result


@dataclass
class RobotState:
    node: str
    carrying: str | None = None
    available_at: int = 0


def evaluate_plan(scenario: dict[str, Any], plan: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    robots = _robots_by_id(scenario, errors)
    graph = _graph(scenario, errors)
    resources = {r["id"] for r in scenario.get("resources", [])}
    tasks = {t["id"]: t for t in scenario.get("tasks", [])}
    actions = _actions(plan, errors)

    states = {
        rid: RobotState(node=robot["start"])
        for rid, robot in robots.items()
    }
    world_state = dict(scenario.get("initial_state", {}))
    item_at = {
        task["item"]: task["pickup"]
        for task in tasks.values()
        if task.get("type") == "deliver"
    }
    completed: set[str] = set()
    completed_collab: set[str] = set()
    timeline_nodes: dict[int, dict[str, str]] = defaultdict(dict)
    timeline_edges: dict[int, list[tuple[str, str, str]]] = defaultdict(list)
    resource_use: dict[str, list[tuple[int, int, str]]] = defaultdict(list)
    wait_time = 0
    makespan = 0

    for action in actions:
        rid = action.get("robot")
        if rid not in states:
            errors.append(_fmt(action, f"unknown robot '{rid}'"))
            continue
        state = states[rid]
        robot = robots[rid]
        name = action.get("action")
        start = _int_field(action, "time", errors)
        duration = _duration(action, graph, errors)
        end = start + duration
        makespan = max(makespan, end)

        if start < state.available_at:
            errors.append(_fmt(action, f"overlaps previous action ending at {state.available_at}"))
            continue
        if start > state.available_at:
            wait_time += start - state.available_at
            _mark_stationary(timeline_nodes, rid, state.node, state.available_at, start)

        if name == "wait":
            _mark_stationary(timeline_nodes, rid, state.node, start, end)
        elif name == "move":
            src = action.get("from")
            dst = action.get("to")
            if src != state.node:
                errors.append(_fmt(action, f"from '{src}' does not match robot location '{state.node}'"))
            edge = graph.get((src, dst))
            if not edge:
                errors.append(_fmt(action, f"illegal edge {src}->{dst}"))
            else:
                required_state = edge.get("required_state")
                if required_state and not world_state.get(required_state):
                    errors.append(_fmt(action, f"edge {src}->{dst} requires state '{required_state}'"))
                resource = edge.get("resource")
                if resource:
                    _reserve(resource_use, resource, start, end, rid, errors, action)
                _mark_move(timeline_nodes, timeline_edges, rid, src, dst, start, end)
                state.node = dst
        elif name == "pickup":
            task = _task_for_action(action, tasks, errors)
            if task and task.get("type") == "deliver":
                required = task.get("required_capability", "carry")
                if required not in robot.get("capabilities", []):
                    errors.append(_fmt(action, f"robot lacks {required} capability"))
                if "carry" not in robot.get("capabilities", []):
                    errors.append(_fmt(action, "robot lacks carry capability"))
                if state.node != task["pickup"]:
                    errors.append(_fmt(action, f"pickup must happen at {task['pickup']}"))
                if item_at.get(task["item"]) != task["pickup"]:
                    errors.append(_fmt(action, f"item {task['item']} is not at pickup"))
                if state.carrying:
                    errors.append(_fmt(action, f"robot already carrying {state.carrying}"))
                state.carrying = task["item"]
                item_at[task["item"]] = f"carried:{rid}"
            _mark_stationary(timeline_nodes, rid, state.node, start, end)
        elif name == "drop":
            task = _task_for_action(action, tasks, errors)
            if task and task.get("type") == "deliver":
                if state.node != task["dropoff"]:
                    errors.append(_fmt(action, f"drop must happen at {task['dropoff']}"))
                if state.carrying != task["item"]:
                    errors.append(_fmt(action, f"robot is not carrying {task['item']}"))
                unmet = [p for p in task.get("preconditions", []) if not world_state.get(p)]
                if unmet:
                    errors.append(_fmt(action, f"unmet task preconditions: {', '.join(unmet)}"))
                state.carrying = None
                item_at[task["item"]] = task["dropoff"]
                completed.add(task["id"])
                if task.get("preconditions"):
                    completed_collab.add(task["id"])
            _mark_stationary(timeline_nodes, rid, state.node, start, end)
        elif name == "scan":
            task = _task_for_action(action, tasks, errors)
            if task and task.get("type") == "scan":
                required = task.get("required_capability", "scan")
                if required not in robot.get("capabilities", []):
                    errors.append(_fmt(action, f"robot lacks {required} capability"))
                if state.node != task["location"]:
                    errors.append(_fmt(action, f"scan must happen at {task['location']}"))
                target_state = task["sets_state"]
                world_state[target_state] = True
                completed.add(task["id"])
                completed_collab.add(task["id"])
            _mark_stationary(timeline_nodes, rid, state.node, start, end)
        else:
            errors.append(_fmt(action, f"unknown action '{name}'"))

        resource = action.get("resource")
        if resource:
            if resource not in resources:
                errors.append(_fmt(action, f"unknown resource '{resource}'"))
            _reserve(resource_use, resource, start, end, rid, errors, action)
        state.available_at = end

    for rid, state in states.items():
        _mark_stationary(timeline_nodes, rid, state.node, state.available_at, makespan)

    _detect_node_collisions(timeline_nodes, errors)
    _detect_edge_conflicts(timeline_edges, errors)

    total_tasks = len(tasks)
    completed_tasks = len(completed)
    hard_complete = completed_tasks == total_tasks
    if config.get("hard_constraints", {}).get("require_all_tasks_complete", True) and not hard_complete:
        missing = sorted(set(tasks) - completed)
        errors.append(f"missing completed tasks: {', '.join(missing)}")

    collaboration_tasks = sum(1 for t in tasks.values() if t.get("type") == "scan" or t.get("preconditions"))
    valid = not errors
    score = score_result(
        valid=valid,
        completed_tasks=completed_tasks,
        total_tasks=total_tasks,
        makespan=makespan,
        wait_time=wait_time,
        action_count=len(actions),
        collaboration_tasks=collaboration_tasks,
        completed_collaboration_tasks=len(completed_collab),
        scenario=scenario,
        config=config,
    )
    return {
        "scenario_id": scenario.get("id", "unknown"),
        "plan_id": plan.get("id", "unknown"),
        "valid": valid,
        "score": score,
        "completed_tasks": completed_tasks,
        "total_tasks": total_tasks,
        "errors": errors,
        "metrics": {
            "makespan": makespan,
            "wait_time": wait_time,
            "action_count": len(actions),
            "collaboration_tasks": collaboration_tasks,
            "completed_collaboration_tasks": len(completed_collab),
        },
    }


def _robots_by_id(scenario: dict[str, Any], errors: list[str]) -> dict[str, dict[str, Any]]:
    robots = {}
    for robot in scenario.get("robots", []):
        rid = robot.get("id")
        if rid in robots:
            errors.append(f"duplicate robot id '{rid}'")
        robots[rid] = robot
    return robots


def _graph(scenario: dict[str, Any], errors: list[str]) -> dict[tuple[str, str], dict[str, Any]]:
    nodes = {n["id"] for n in scenario.get("map", {}).get("nodes", [])}
    graph = {}
    for edge in scenario.get("map", {}).get("edges", []):
        src = edge["from"]
        dst = edge["to"]
        if src not in nodes or dst not in nodes:
            errors.append(f"edge references unknown node: {src}->{dst}")
        graph[(src, dst)] = edge
        if edge.get("bidirectional", True):
            rev = dict(edge)
            rev["from"], rev["to"] = dst, src
            graph[(dst, src)] = rev
    return graph


def _actions(plan: dict[str, Any], errors: list[str]) -> list[dict[str, Any]]:
    actions = plan.get("actions")
    if not isinstance(actions, list):
        errors.append("plan.actions must be a list")
        return []
    normalized = sorted(actions, key=lambda a: (a.get("time", 0), a.get("robot", ""), a.get("action", "")))
    last = -1
    for action in normalized:
        t = action.get("time")
        if not isinstance(t, int) or t < 0:
            errors.append(_fmt(action, "time must be a non-negative integer"))
        if isinstance(t, int) and t < last:
            errors.append(_fmt(action, "time order is invalid"))
        if isinstance(t, int):
            last = max(last, t)
    return normalized


def _int_field(action: dict[str, Any], field: str, errors: list[str]) -> int:
    value = action.get(field)
    if not isinstance(value, int):
        errors.append(_fmt(action, f"{field} must be an integer"))
        return 0
    return value


def _duration(action: dict[str, Any], graph: dict[tuple[str, str], dict[str, Any]], errors: list[str]) -> int:
    if "duration" in action:
        duration = _int_field(action, "duration", errors)
    elif action.get("action") == "move":
        edge = graph.get((action.get("from"), action.get("to")))
        duration = int(edge.get("travel_time", 1)) if edge else 1
    else:
        duration = 1
    if duration <= 0:
        errors.append(_fmt(action, "duration must be positive"))
        return 1
    return duration


def _task_for_action(action: dict[str, Any], tasks: dict[str, dict[str, Any]], errors: list[str]) -> dict[str, Any] | None:
    tid = action.get("task")
    if tid not in tasks:
        errors.append(_fmt(action, f"unknown task '{tid}'"))
        return None
    return tasks[tid]


def _reserve(
    resource_use: dict[str, list[tuple[int, int, str]]],
    resource: str,
    start: int,
    end: int,
    robot: str,
    errors: list[str],
    action: dict[str, Any],
) -> None:
    for other_start, other_end, other_robot in resource_use[resource]:
        if other_robot != robot and max(start, other_start) < min(end, other_end):
            errors.append(_fmt(action, f"resource conflict on {resource} with {other_robot}"))
    resource_use[resource].append((start, end, robot))


def _mark_stationary(timeline_nodes: dict[int, dict[str, str]], robot: str, node: str, start: int, end: int) -> None:
    for t in range(start, end + 1):
        timeline_nodes[t][robot] = node


def _mark_move(
    timeline_nodes: dict[int, dict[str, str]],
    timeline_edges: dict[int, list[tuple[str, str, str]]],
    robot: str,
    src: str,
    dst: str,
    start: int,
    end: int,
) -> None:
    timeline_nodes[start][robot] = src
    for t in range(start, end):
        timeline_edges[t].append((robot, src, dst))
    timeline_nodes[end][robot] = dst


def _detect_node_collisions(timeline_nodes: dict[int, dict[str, str]], errors: list[str]) -> None:
    for t, positions in sorted(timeline_nodes.items()):
        by_node: dict[str, list[str]] = defaultdict(list)
        for robot, node in positions.items():
            by_node[node].append(robot)
        for node, robots in by_node.items():
            if len(robots) > 1:
                errors.append(f"time {t}: node collision at {node} among {', '.join(sorted(robots))}")


def _detect_edge_conflicts(timeline_edges: dict[int, list[tuple[str, str, str]]], errors: list[str]) -> None:
    for t, moves in sorted(timeline_edges.items()):
        seen = {}
        for robot, src, dst in moves:
            if (dst, src) in seen:
                errors.append(f"time {t}: head-on edge conflict {src}<->{dst} between {robot} and {seen[(dst, src)]}")
            if (src, dst) in seen:
                errors.append(f"time {t}: same-edge convoy conflict {src}->{dst} between {robot} and {seen[(src, dst)]}")
            seen[(src, dst)] = robot


def _fmt(action: dict[str, Any], message: str) -> str:
    return f"time {action.get('time', '?')} robot {action.get('robot', '?')}: {message}"
