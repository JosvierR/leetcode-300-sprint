"""Look up a sprint problem by number."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import load_problems, personal_status


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Show details for one sprint problem.")
    parser.add_argument("sprint_number", type=int, help="Sprint number from 1 to 300")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    problems = {p["sprintNumber"]: p for p in load_problems()}
    problem = problems.get(args.sprint_number)
    if problem is None:
        print(f"No sprint problem numbered {args.sprint_number}.")
        return 1

    rel = problem["relDir"].replace("\\", "/")
    status = personal_status(problem)
    print(f"{problem['sprintNumber']:03d} {problem['title']}")
    print()
    print(f"Category: {problem['category']}")
    print(f"Difficulty: {problem['difficulty']}")
    print(f"Personal Status: {status}")
    print()
    print("LeetCode:")
    print(problem["leetcodeUrl"])
    print()
    print("README:")
    print(f"{rel}/README.md")
    print()
    print("Reference:")
    print(f"{rel}/reference_solution.py")
    print()
    print("My solution:")
    print(f"{rel}/my_solution.py")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
