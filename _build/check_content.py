"""Sanity-check content modules before generating the repo."""

from __future__ import annotations

import ast
import importlib.util
from pathlib import Path

CONTENT = Path(__file__).resolve().parent / "content"
REQUIRED = {
    "plain",
    "pattern",
    "brute",
    "brute_complexity",
    "optimal",
    "why",
    "walkthrough",
    "complexity",
    "edges",
    "mistakes",
    "takeaway",
    "code",
}


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    keys = []
    errors = []
    for path in sorted(CONTENT.glob("*.py")):
        if path.name.startswith("_"):
            continue
        module = load_module(path)
        problems = getattr(module, "PROBLEMS", None)
        if not isinstance(problems, dict):
            errors.append(f"{path.name}: no PROBLEMS dict")
            continue
        print(f"{path.name}: {len(problems)} {sorted(problems)}")
        for sprint, payload in problems.items():
            keys.append(sprint)
            missing = REQUIRED - set(payload)
            if missing:
                errors.append(f"{sprint}: missing {sorted(missing)}")
            try:
                ast.parse(payload.get("code", ""))
            except SyntaxError as exc:
                errors.append(f"{sprint}: syntax {exc}")
            for pair_name in ("brute_complexity", "complexity"):
                pair = payload.get(pair_name)
                if not (isinstance(pair, tuple) and len(pair) == 2):
                    errors.append(f"{sprint}: {pair_name} must be (time, space)")
    print("total keys", len(keys), "unique", len(set(keys)))
    missing_sprints = [i for i in range(1, 301) if i not in set(keys)]
    extra = sorted(set(keys) - set(range(1, 301)))
    if missing_sprints:
        errors.append(f"missing sprints {missing_sprints}")
    if extra:
        errors.append(f"extra sprints {extra}")
    dupes = sorted({k for k in keys if keys.count(k) > 1})
    if dupes:
        errors.append(f"duplicate sprints {dupes}")
    if errors:
        print("ERRORS")
        for err in errors:
            print("-", err)
        raise SystemExit(1)
    print("CONTENT OK")


if __name__ == "__main__":
    main()
