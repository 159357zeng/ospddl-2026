from __future__ import annotations

import argparse
import json
import os
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from checker.compose import compose_instance
from checker.evaluator import evaluate_plan
from checker.loader import load_config, load_json


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a contestant solver on a case suite and judge all plans.")
    parser.add_argument("--solver", required=True, help="solver entry or command template")
    parser.add_argument("--scenarios", required=True, type=Path, help="scenario root, e.g. scenarios")
    parser.add_argument("--cases", required=True, type=Path, help="case root, e.g. cases")
    parser.add_argument("--work-dir", required=True, type=Path, help="directory for generated plans")
    parser.add_argument("--config", default=ROOT / "configs" / "scoring.yaml", type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--timeout", default=30.0, type=float, help="timeout in seconds for each case")
    parser.add_argument("--max-plan-bytes", default=1_000_000, type=int, help="maximum accepted plan.json size")
    parser.add_argument("--log-dir", type=Path, help="optional directory for per-case stdout/stderr logs")
    args = parser.parse_args()

    config = load_config(args.config)
    args.work_dir.mkdir(parents=True, exist_ok=True)
    if args.log_dir:
        args.log_dir.mkdir(parents=True, exist_ok=True)

    results: list[dict[str, Any]] = []
    started_at = time.time()
    for case_path in sorted(args.cases.glob("*/*.json")):
        tier = case_path.parent.name
        case = load_json(case_path)
        scenario_path = args.scenarios / tier / f"{case['scenario']}.json"
        plan_path = args.work_dir / tier / f"{case_path.stem}.plan.json"
        plan_path.parent.mkdir(parents=True, exist_ok=True)

        result = _run_and_judge_case(
            solver=args.solver,
            scenario_path=scenario_path,
            case_path=case_path,
            plan_path=plan_path,
            config=config,
            timeout=args.timeout,
            max_plan_bytes=args.max_plan_bytes,
            log_dir=args.log_dir,
        )
        result.setdefault("scenario_id", case.get("id", case_path.stem))
        result["case_file"] = str(case_path)
        result["scenario_file"] = str(scenario_path)
        result["plan_file"] = str(plan_path)
        results.append(result)

    summary = {
        "total": len(results),
        "valid": sum(1 for item in results if item.get("valid")),
        "invalid": sum(1 for item in results if not item.get("valid")),
        "average_score": round(sum(float(item.get("score", 0.0)) for item in results) / len(results), 6)
        if results
        else 0.0,
        "timeout_seconds": args.timeout,
        "max_plan_bytes": args.max_plan_bytes,
        "elapsed_seconds": round(time.time() - started_at, 3),
        "results": results,
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if summary["valid"] == summary["total"] else 2


def _run_and_judge_case(
    *,
    solver: str,
    scenario_path: Path,
    case_path: Path,
    plan_path: Path,
    config: dict[str, Any],
    timeout: float,
    max_plan_bytes: int,
    log_dir: Path | None,
) -> dict[str, Any]:
    if not scenario_path.exists():
        return _failure(case_path, f"missing scenario file: {scenario_path}")

    if plan_path.exists():
        plan_path.unlink()

    command = _solver_command(solver, scenario_path, case_path, plan_path)
    started = time.perf_counter()
    try:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return _failure(case_path, f"solver timeout after {timeout:.1f}s", command=command, runtime=timeout)
    except OSError as exc:
        return _failure(case_path, f"solver launch failed: {exc}", command=command)

    runtime = time.perf_counter() - started
    stdout_log, stderr_log = _write_logs(log_dir, case_path, completed.stdout, completed.stderr)

    if completed.returncode != 0:
        return _failure(
            case_path,
            f"solver exited with code {completed.returncode}",
            stdout=completed.stdout,
            stderr=completed.stderr,
            stdout_log=stdout_log,
            stderr_log=stderr_log,
            command=command,
            runtime=runtime,
        )
    if not plan_path.exists():
        return _failure(
            case_path,
            f"missing plan output: {plan_path}",
            stdout=completed.stdout,
            stderr=completed.stderr,
            stdout_log=stdout_log,
            stderr_log=stderr_log,
            command=command,
            runtime=runtime,
        )

    plan_bytes = plan_path.stat().st_size
    if plan_bytes > max_plan_bytes:
        return _failure(
            case_path,
            f"plan output too large: {plan_bytes} bytes > {max_plan_bytes} bytes",
            stdout=completed.stdout,
            stderr=completed.stderr,
            stdout_log=stdout_log,
            stderr_log=stderr_log,
            command=command,
            runtime=runtime,
            plan_bytes=plan_bytes,
        )

    try:
        scenario = compose_instance(load_json(scenario_path), load_json(case_path))
        plan = load_json(plan_path)
        result = evaluate_plan(scenario, plan, config)
    except Exception as exc:  # noqa: BLE001 - judge reports errors instead of crashing the suite.
        return _failure(
            case_path,
            f"judge failed: {exc}",
            stdout=completed.stdout,
            stderr=completed.stderr,
            stdout_log=stdout_log,
            stderr_log=stderr_log,
            command=command,
            runtime=runtime,
            plan_bytes=plan_path.stat().st_size if plan_path.exists() else 0,
        )

    result["solver_stdout"] = _truncate(completed.stdout)
    result["solver_stderr"] = _truncate(completed.stderr)
    result["solver_stdout_log"] = str(stdout_log) if stdout_log else ""
    result["solver_stderr_log"] = str(stderr_log) if stderr_log else ""
    result["solver_command"] = command
    result["runtime_seconds"] = round(runtime, 3)
    result["plan_bytes"] = plan_path.stat().st_size
    return result


def _solver_command(solver: str, scenario_path: Path, case_path: Path, plan_path: Path) -> list[str]:
    values = {
        "scenario": str(scenario_path),
        "case": str(case_path),
        "output": str(plan_path),
    }
    if "{" in solver:
        return shlex.split(solver.format(**values), posix=(os.name != "nt"))

    solver_path = Path(solver)
    if solver_path.suffix == ".sh":
        return ["bash", str(solver_path), values["scenario"], values["case"], values["output"]]
    return [solver, values["scenario"], values["case"], values["output"]]


def _failure(
    case_path: Path,
    error: str,
    *,
    stdout: str = "",
    stderr: str = "",
    stdout_log: Path | None = None,
    stderr_log: Path | None = None,
    command: list[str] | None = None,
    runtime: float = 0.0,
    plan_bytes: int = 0,
) -> dict[str, Any]:
    return {
        "scenario_id": case_path.stem,
        "valid": False,
        "score": 0.0,
        "completed_tasks": 0,
        "total_tasks": 0,
        "errors": [error],
        "solver_stdout": _truncate(stdout),
        "solver_stderr": _truncate(stderr),
        "solver_stdout_log": str(stdout_log) if stdout_log else "",
        "solver_stderr_log": str(stderr_log) if stderr_log else "",
        "solver_command": command or [],
        "runtime_seconds": round(runtime, 3),
        "plan_bytes": plan_bytes,
    }


def _write_logs(log_dir: Path | None, case_path: Path, stdout: str, stderr: str) -> tuple[Path | None, Path | None]:
    if not log_dir:
        return None, None
    tier = case_path.parent.name
    case_id = case_path.stem
    tier_dir = log_dir / tier
    tier_dir.mkdir(parents=True, exist_ok=True)
    stdout_path = tier_dir / f"{case_id}.stdout.log"
    stderr_path = tier_dir / f"{case_id}.stderr.log"
    stdout_path.write_text(stdout, encoding="utf-8", errors="replace")
    stderr_path.write_text(stderr, encoding="utf-8", errors="replace")
    return stdout_path, stderr_path


def _truncate(value: str, limit: int = 4000) -> str:
    value = value.strip()
    if len(value) <= limit:
        return value
    return value[:limit] + f"\n... truncated {len(value) - limit} characters ..."


if __name__ == "__main__":
    raise SystemExit(main())
