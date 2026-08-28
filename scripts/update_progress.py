"""Refresh personal progress from problem READMEs.

Reference solutions never count as personal completion.
Only SOLVED and MASTERED increment the totals.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    COUNTED,
    PROBLEMS_PATH,
    PROGRESS_PATH,
    README_PATH,
    ROOT,
    load_problems,
    personal_status,
)


def replace_marker_block(text: str, name: str, body: str) -> str:
    pattern = rf"<!-- {name}_START -->.*?<!-- {name}_END -->"
    replacement = f"<!-- {name}_START -->\n{body}\n<!-- {name}_END -->"
    updated, count = re.subn(pattern, replacement, text, count=1, flags=re.DOTALL)
    if count != 1:
        raise SystemExit(f"Expected exactly one {name} marker block in README.md")
    return updated


def render_progress_table(problems: list[dict], solved_by_category: dict[str, int]) -> str:
    lines = [
        "| Category                           | Personal Progress | Total |",
        "| ---------------------------------- | ----------------: | ----: |",
    ]
    totals: dict[str, int] = {}
    order: list[str] = []
    for problem in problems:
        category = problem["category"]
        if category not in totals:
            order.append(category)
            totals[category] = 0
        totals[category] += 1
    total_solved = 0
    total = 0
    for category in order:
        count = totals[category]
        solved = solved_by_category.get(category, 0)
        total_solved += solved
        total += count
        lines.append(f"| {category:<34} | {solved:>17} | {count:>4} |")
    lines.append(f"| {'TOTAL':<34} | {total_solved:>17} | {total:>4} |")
    return "\n".join(lines)


def render_problem_list(problems: list[dict], statuses: dict[int, str]) -> str:
    sections: list[str] = []
    current = None
    lines: list[str] = []
    for problem in problems:
        if problem["category"] != current:
            if lines:
                sections.append("\n".join(lines))
            current = problem["category"]
            lines = [f"### {current}", ""]
        status = statuses[problem["sprintNumber"]]
        mark = "x" if status in COUNTED else " "
        rel = problem["relDir"].replace("\\", "/")
        lines.append(f"- [{mark}] [{problem['sprintNumber']:03d}. {problem['title']}]({rel}/)")
    if lines:
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def main() -> int:
    problems = load_problems()
    statuses: dict[int, str] = {}
    solved_by_category: dict[str, int] = {}
    counts: Counter[str] = Counter()

    for problem in problems:
        status = personal_status(problem)
        statuses[problem["sprintNumber"]] = status
        problem["personalStatus"] = status
        counts[status] += 1
        if status in COUNTED:
            solved_by_category[problem["category"]] = solved_by_category.get(problem["category"], 0) + 1

    PROBLEMS_PATH.write_text(json.dumps(problems, indent=2) + "\n", encoding="utf-8")

    csv_path = ROOT / "problems.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "sprint_number",
                "leetcode_number",
                "title",
                "category",
                "difficulty",
                "leetcode_url",
                "status",
            ]
        )
        for problem in problems:
            writer.writerow(
                [
                    f"{problem['sprintNumber']:03d}",
                    problem["leetcodeNumber"],
                    problem["title"],
                    problem["category"],
                    problem["difficulty"],
                    problem["leetcodeUrl"],
                    statuses[problem["sprintNumber"]],
                ]
            )

    categories: dict[str, dict] = {}
    for problem in problems:
        bucket = categories.setdefault(problem["category"], {"solved": 0, "total": 0})
        bucket["total"] += 1
        if statuses[problem["sprintNumber"]] in COUNTED:
            bucket["solved"] += 1

    personal_completion = counts["SOLVED"] + counts["MASTERED"]
    progress = {
        "todo": counts["TODO"],
        "attempted": counts["ATTEMPTED"],
        "review": counts["REVIEW"],
        "solved": counts["SOLVED"],
        "mastered": counts["MASTERED"],
        "personalCompletion": personal_completion,
        "total": len(problems),
        "note": "Personal completion counts only SOLVED and MASTERED. Reference solutions do not count.",
        "categories": categories,
    }
    PROGRESS_PATH.write_text(json.dumps(progress, indent=2) + "\n", encoding="utf-8")

    readme = README_PATH.read_text(encoding="utf-8")
    readme = replace_marker_block(readme, "PROGRESS_TABLE", render_progress_table(problems, solved_by_category))
    readme = replace_marker_block(readme, "PROBLEM_LIST", render_problem_list(problems, statuses))
    README_PATH.write_text(readme, encoding="utf-8")

    print("Updated personal progress")
    print(f"TODO: {counts['TODO']}")
    print(f"ATTEMPTED: {counts['ATTEMPTED']}")
    print(f"REVIEW: {counts['REVIEW']}")
    print(f"SOLVED: {counts['SOLVED']}")
    print(f"MASTERED: {counts['MASTERED']}")
    print(f"Personal completion: {personal_completion}/{len(problems)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
