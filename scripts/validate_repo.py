"""Validate repository completeness, metadata, links, and Python syntax."""

from __future__ import annotations

import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, load_problems, personal_status, problem_dir

EXPECTED_PLACEHOLDER = '''"""
My personal implementation.

Paste my LeetCode Accepted solution here after solving the problem independently.

Status: TODO
"""
'''

ALLOWED_STATUSES = {"TODO", "ATTEMPTED", "REVIEW", "SOLVED", "MASTERED"}


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def validate() -> list[str]:
    errors: list[str] = []
    problems_path = ROOT / "problems.json"
    csv_path = ROOT / "problems.csv"
    progress_path = ROOT / "progress.json"
    readme_path = ROOT / "README.md"

    for path in (problems_path, csv_path, progress_path, readme_path):
        if not path.exists():
            fail(errors, f"Missing {path.relative_to(ROOT)}")
            return errors

    problems = load_problems()
    if len(problems) != 300:
        fail(errors, f"problems.json has {len(problems)} records, expected 300")

    sprint_numbers = [p["sprintNumber"] for p in problems]
    urls = [p["leetcodeUrl"] for p in problems]
    if len(set(sprint_numbers)) != len(sprint_numbers):
        fail(errors, "Duplicate sprint numbers in problems.json")
    if sorted(sprint_numbers) != list(range(1, 301)):
        fail(errors, "Sprint numbers are not 1 through 300")
    if len(set(urls)) != len(urls):
        fail(errors, "Duplicate LeetCode URLs in problems.json")

    solutions_root = ROOT / "solutions"
    problem_dirs = [path for path in solutions_root.glob("*/*") if path.is_dir()]
    if len(problem_dirs) != 300:
        fail(errors, f"Found {len(problem_dirs)} problem directories, expected 300")

    readme_text = readme_path.read_text(encoding="utf-8")
    placeholder_ok_count = 0
    reference_count = 0
    readme_count = 0
    personal_count = 0

    for problem in problems:
        dest = problem_dir(problem)
        rel = dest.relative_to(ROOT).as_posix()
        if not dest.is_dir():
            fail(errors, f"Missing directory {rel}")
            continue

        readme = dest / "README.md"
        reference = dest / "reference_solution.py"
        mine = dest / "my_solution.py"

        if not readme.exists():
            fail(errors, f"Missing {rel}/README.md")
        else:
            readme_count += 1
            text = readme.read_text(encoding="utf-8")
            if problem["leetcodeUrl"] not in text:
                fail(errors, f"{rel}/README.md is missing the canonical LeetCode URL")
            if f"# {problem['sprintNumber']:03d}." not in text:
                fail(errors, f"{rel}/README.md has the wrong heading")
            for heading in (
                "## Problem in Plain English",
                "## Pattern Recognition",
                "## Optimal Approach",
                "## Why It Works",
                "## Walkthrough",
                "## Complexity",
                "## Edge Cases",
                "## Interview Takeaway",
            ):
                if heading not in text:
                    fail(errors, f"{rel}/README.md missing {heading}")
            if "use dynamic programming to solve the problem efficiently" in text.lower():
                fail(errors, f"{rel}/README.md contains generic filler text")

        if not reference.exists():
            fail(errors, f"Missing {rel}/reference_solution.py")
        else:
            reference_count += 1
            source = reference.read_text(encoding="utf-8")
            try:
                ast.parse(source)
            except SyntaxError as exc:
                fail(errors, f"{rel}/reference_solution.py syntax error: {exc}")
            else:
                if "class " not in source and "def " not in source:
                    fail(errors, f"{rel}/reference_solution.py has no implementation")
                if "Personal implementation belongs in my_solution.py." not in source:
                    fail(errors, f"{rel}/reference_solution.py is missing the reference header")

        if not mine.exists():
            fail(errors, f"Missing {rel}/my_solution.py")
        else:
            personal_count += 1
            body = mine.read_text(encoding="utf-8")
            if body.strip() == EXPECTED_PLACEHOLDER.strip():
                placeholder_ok_count += 1
            else:
                # After the user starts solving, a non-placeholder is allowed,
                # but the initial repository must keep the placeholder.
                if "Status: TODO" in body and "class " not in body and "def " not in body:
                    placeholder_ok_count += 1
                else:
                    fail(errors, f"{rel}/my_solution.py is not the required placeholder")

        try:
            status = personal_status(problem)
        except ValueError as exc:
            fail(errors, f"{rel}: {exc}")
            status = "TODO"
        if status not in ALLOWED_STATUSES:
            fail(errors, f"{rel} has invalid personal status {status}")

        expected_link = f"]({problem['relDir']}/)"
        if expected_link not in readme_text:
            fail(errors, f"Root README is missing a working link to {rel}/")

        for field in (
            "sprintNumber",
            "leetcodeNumber",
            "title",
            "slug",
            "category",
            "difficulty",
            "leetcodeUrl",
            "personalStatus",
        ):
            if field not in problem or problem[field] in (None, ""):
                fail(errors, f"problems.json record {problem.get('sprintNumber')} missing {field}")

        if not str(problem["leetcodeUrl"]).startswith("https://leetcode.com/problems/"):
            fail(errors, f"Bad LeetCode URL for sprint {problem['sprintNumber']}")

    if readme_count != 300:
        fail(errors, f"Found {readme_count} problem READMEs, expected 300")
    if reference_count != 300:
        fail(errors, f"Found {reference_count} reference solutions, expected 300")
    if personal_count != 300:
        fail(errors, f"Found {personal_count} my_solution.py files, expected 300")

    progress = json.loads(progress_path.read_text(encoding="utf-8"))
    if progress.get("personalCompletion") != progress.get("solved", 0) + progress.get("mastered", 0):
        fail(errors, "progress.json personalCompletion is inconsistent")
    if progress.get("total") != 300:
        fail(errors, "progress.json total is not 300")

    counted = Counter(personal_status(p) for p in problems)
    solved_like = counted["SOLVED"] + counted["MASTERED"]
    if solved_like != progress.get("personalCompletion"):
        fail(errors, "progress.json does not match personal statuses scanned from problem files")

    # Reference files must never be treated as personal solves.
    if progress.get("personalCompletion") not in range(0, 301):
        fail(errors, "progress.json personalCompletion is out of range")

    csv_lines = csv_path.read_text(encoding="utf-8").splitlines()
    if len(csv_lines) != 301:
        fail(errors, f"problems.csv has {len(csv_lines)} lines, expected 301 including header")
    header = csv_lines[0].strip()
    if header != "sprint_number,leetcode_number,title,category,difficulty,leetcode_url,status":
        fail(errors, "problems.csv header does not match the required schema")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issues)")
        for message in errors[:80]:
            print(f"- {message}")
        if len(errors) > 80:
            print(f"- ... {len(errors) - 80} more")
        return 1
    print("VALIDATION PASSED")
    print("300 directories")
    print("300 READMEs")
    print("300 reference solutions")
    print("300 personal solution placeholders")
    print("No duplicate sprint numbers or URLs")
    print("All reference solutions parse as Python")
    print("Root README links match the directory structure")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
