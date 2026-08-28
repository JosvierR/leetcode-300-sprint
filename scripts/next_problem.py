"""Print the next problem whose personal status is TODO."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_problems, matches_category, matches_difficulty, personal_status


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Show the next unfinished sprint problem.")
    parser.add_argument("--category", help="Filter by pattern, e.g. graphs or sliding-window")
    parser.add_argument("--difficulty", help="Filter by Easy, Medium, or Hard")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    problems = load_problems()
    selected = []
    for problem in problems:
        if args.category and not matches_category(problem, args.category):
            continue
        if args.difficulty and not matches_difficulty(problem, args.difficulty):
            continue
        if personal_status(problem) == "TODO":
            selected.append(problem)
            break

    if not selected:
        filters = []
        if args.category:
            filters.append(f"category={args.category}")
        if args.difficulty:
            filters.append(f"difficulty={args.difficulty}")
        suffix = f" ({', '.join(filters)})" if filters else ""
        print(f"No TODO problems remain{suffix}.")
        return 0

    problem = selected[0]
    rel = problem["relDir"].replace("\\", "/")
    print("NEXT PROBLEM")
    print()
    print(f"{problem['sprintNumber']:03d} {problem['title']}")
    print()
    print(f"Pattern: {problem['category']}")
    print(f"Difficulty: {problem['difficulty']}")
    print()
    print("LeetCode:")
    print(problem["leetcodeUrl"])
    print()
    print("Reference:")
    print(f"{rel}/reference_solution.py")
    print()
    print("My solution:")
    print(f"{rel}/my_solution.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
