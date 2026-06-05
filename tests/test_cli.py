from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_run_suite_generates_report_for_all_cases(tmp_path: Path) -> None:
    plans = tmp_path / "baseline_plans"
    report = tmp_path / "report.json"
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "generate_baselines.py"),
            "--suite",
            str(ROOT / "scenarios"),
            "--cases",
            str(ROOT / "cases"),
            "--out",
            str(plans),
        ],
        cwd=ROOT,
        check=True,
    )
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "run_suite.py"),
            "--suite",
            str(ROOT / "scenarios"),
            "--cases",
            str(ROOT / "cases"),
            "--plans",
            str(plans),
            "--report",
            str(report),
        ],
        cwd=ROOT,
        check=True,
    )
    data = json.loads(report.read_text(encoding="utf-8"))
    assert data["total"] == 21
    assert data["valid"] == 21


def test_judge_suite_runs_all_public_cases(tmp_path: Path) -> None:
    report = tmp_path / "judge_report.json"
    work_dir = tmp_path / "plans"
    log_dir = tmp_path / "logs"
    solver = f"{sys.executable} -m baseline.solve --scenario {{scenario}} --case {{case}} --out {{output}}"
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "judge" / "judge_suite.py"),
            "--solver",
            solver,
            "--scenarios",
            str(ROOT / "scenarios"),
            "--cases",
            str(ROOT / "cases"),
            "--work-dir",
            str(work_dir),
            "--report",
            str(report),
            "--timeout",
            "30",
            "--max-plan-bytes",
            "1000000",
            "--log-dir",
            str(log_dir),
        ],
        cwd=ROOT,
        check=True,
    )
    data = json.loads(report.read_text(encoding="utf-8"))
    assert data["total"] == 21
    assert data["valid"] == 21
    assert data["invalid"] == 0
    assert data["max_plan_bytes"] == 1000000
