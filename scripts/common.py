"""Shared helpers for repository scripts."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_PATH = ROOT / "problems.json"
PROGRESS_PATH = ROOT / "progress.json"
README_PATH = ROOT / "README.md"

STATUSES = ("TODO", "ATTEMPTED", "REVIEW", "SOLVED", "MASTERED")
COUNTED = {"SOLVED", "MASTERED"}

CATEGORY_ALIASES = {
    "arrays": "arrays-hashing",
    "arrays-hashing": "arrays-hashing",
    "arrayshashing": "arrays-hashing",
    "two-pointers": "two-pointers",
    "twopointers": "two-pointers",
    "sliding-window": "sliding-window",
    "slidingwindow": "sliding-window",
    "stack": "stack-monotonic",
    "stack-monotonic": "stack-monotonic",
    "monotonic": "stack-monotonic",
    "binary-search": "binary-search",
    "binarysearch": "binary-search",
    "linked-list": "linked-list",
    "linked-lists": "linked-list",
    "linkedlist": "linked-list",
    "trees": "trees-bst",
    "trees-bst": "trees-bst",
    "bst": "trees-bst",
    "heap": "heap-intervals-greedy",
    "intervals": "heap-intervals-greedy",
    "greedy": "heap-intervals-greedy",
    "heap-intervals-greedy": "heap-intervals-greedy",
    "graphs": "graphs",
    "graph": "graphs",
    "backtracking": "backtracking-tries",
    "tries": "backtracking-tries",
    "backtracking-tries": "backtracking-tries",
    "dp": "dynamic-programming-1d",
    "1d-dp": "dynamic-programming-1d",
    "dp-1d": "dynamic-programming-1d",
    "dynamic-programming-1d": "dynamic-programming-1d",
    "2d-dp": "dynamic-programming-2d",
    "dp-2d": "dynamic-programming-2d",
    "dynamic-programming-2d": "dynamic-programming-2d",
    "bit": "bit-math-geometry",
    "math": "bit-math-geometry",
    "geometry": "bit-math-geometry",
    "bit-math-geometry": "bit-math-geometry",
}


def load_problems() -> list[dict]:
    return json.loads(PROBLEMS_PATH.read_text(encoding="utf-8"))


def problem_dir(problem: dict) -> Path:
    return ROOT / problem["relDir"]


def normalize_status(value: str) -> str:
    status = value.strip().upper()
    if status not in STATUSES:
        raise ValueError(f"Unknown status: {value!r}")
    return status


def read_status_from_readme(path: Path) -> str | None:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^Personal Status:\s*([A-Za-z]+)\s*$", text, re.MULTILINE)
    if not match:
        return None
    return normalize_status(match.group(1))


def read_status_from_my_solution(path: Path) -> str | None:
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^Status:\s*([A-Za-z]+)\s*$", text, re.MULTILINE)
    if not match:
        return None
    return normalize_status(match.group(1))


def personal_status(problem: dict) -> str:
    readme = problem_dir(problem) / "README.md"
    mine = problem_dir(problem) / "my_solution.py"
    status = read_status_from_readme(readme)
    if status is None:
        status = read_status_from_my_solution(mine)
    if status is None:
        status = normalize_status(problem.get("personalStatus", "TODO"))
    return status


def normalize_category(value: str) -> str:
    key = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    if key in CATEGORY_ALIASES:
        return CATEGORY_ALIASES[key]
    return key


def matches_category(problem: dict, value: str) -> bool:
    wanted = normalize_category(value)
    return wanted in {
        normalize_category(problem["category"]),
        normalize_category(problem["categorySlug"]),
    }


def matches_difficulty(problem: dict, value: str) -> bool:
    return problem["difficulty"].lower() == value.strip().lower()
