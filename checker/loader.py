from __future__ import annotations

import json
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - exercised only in minimal envs
    yaml = None


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        if yaml is not None:
            return yaml.safe_load(fh)
        return _load_simple_yaml(fh.read())


def _load_simple_yaml(text: str) -> dict:
    """Tiny YAML subset parser for this prototype's scoring config."""
    root: dict = {}
    current: dict | None = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if not raw.startswith(" ") and line.endswith(":"):
            key = line[:-1]
            root[key] = {}
            current = root[key]
            continue
        if current is None or ":" not in line:
            continue
        key, value = [part.strip() for part in line.split(":", 1)]
        if value.lower() == "true":
            parsed: object = True
        elif value.lower() == "false":
            parsed = False
        else:
            try:
                parsed = float(value) if "." in value else int(value)
            except ValueError:
                parsed = value
        current[key] = parsed
    return root
