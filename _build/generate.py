"""Generate every repository file from the verified catalog and per-problem content."""

from __future__ import annotations

import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD = Path(__file__).resolve().parent
CONTENT_DIR = BUILD / "content"
CATALOG_PATH = BUILD / "sprint_catalog.json"

MY_SOLUTION = '''"""
My personal implementation.

Paste my LeetCode Accepted solution here after solving the problem independently.

Status: TODO
"""
'''

HEADER_TEMPLATE = '''"""
Sprint Problem: {sprint:03d}
Problem: {title}
Pattern: {category}
Difficulty: {difficulty}
LeetCode: {url}

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""
'''


def load_catalog() -> list[dict]:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def load_content() -> dict[int, dict]:
    content: dict[int, dict] = {}
    if not CONTENT_DIR.exists():
        raise SystemExit(f"Missing content directory: {CONTENT_DIR}")
    for path in sorted(CONTENT_DIR.glob("*.py")):
        if path.name.startswith("_"):
            continue
        spec = importlib.util.spec_from_file_location(path.stem, path)
        if spec is None or spec.loader is None:
            raise SystemExit(f"Cannot load {path}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        problems = getattr(module, "PROBLEMS", None)
        if not isinstance(problems, dict):
            raise SystemExit(f"{path} must define PROBLEMS: dict")
        for sprint, payload in problems.items():
            if sprint in content:
                raise SystemExit(f"Duplicate content for sprint {sprint}")
            content[int(sprint)] = payload
    return content


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def render_readme(meta: dict, payload: dict) -> str:
    sprint = meta["sprintNumber"]
    alternatives = payload.get("alternatives", "").strip()
    alt_block = f"\n## Alternative Approaches\n\n{alternatives}\n" if alternatives else ""
    brute_time, brute_space = tuple(payload["brute_complexity"])
    opt_time, opt_space = tuple(payload["complexity"])
    return f"""# {sprint:03d}. {meta['title']}

LeetCode: {meta['leetcodeUrl']}

Difficulty: {meta['difficulty']}

Pattern: {meta['category']}

Personal Status: TODO

## Problem in Plain English

{payload['plain'].strip()}

## Pattern Recognition

{payload['pattern'].strip()}

## Brute Force Approach

{payload['brute'].strip()}

### Complexity

Time: {brute_time}

Space: {brute_space}

## Optimal Approach

{payload['optimal'].strip()}

## Why It Works

{payload['why'].strip()}

## Walkthrough

{payload['walkthrough'].strip()}

## Complexity

Time: {opt_time}

Space: {opt_space}
{alt_block}
## Edge Cases

{bullets(payload['edges'])}

## Common Mistakes

{bullets(payload['mistakes'])}

## Interview Takeaway

{payload['takeaway'].strip()}

## Reference Solution

See `reference_solution.py`.

## My Solution

See `my_solution.py`.

## Personal Review

[ ] Attempted on LeetCode

[ ] Solved without help

[ ] Needed a hint

[ ] Reviewed reference solution

[ ] Re solved independently

[ ] Interview ready
"""


def render_reference(meta: dict, payload: dict) -> str:
    header = HEADER_TEMPLATE.format(
        sprint=meta["sprintNumber"],
        title=meta["title"],
        category=meta["category"],
        difficulty=meta["difficulty"],
        url=meta["leetcodeUrl"],
    ).rstrip()
    imports = payload.get("imports", "").strip()
    helpers = payload.get("helpers", "").strip()
    code = payload["code"].strip()
    parts = [header, ""]
    if imports:
        parts.extend([imports, ""])
    if helpers:
        parts.extend([helpers, ""])
    parts.extend([code, ""])
    return "\n".join(parts)


def public_record(meta: dict) -> dict:
    return {
        "sprintNumber": meta["sprintNumber"],
        "leetcodeNumber": meta["leetcodeNumber"],
        "title": meta["title"],
        "slug": meta["slug"],
        "folder": meta["folder"],
        "category": meta["category"],
        "categorySlug": meta["categorySlug"],
        "difficulty": meta["difficulty"],
        "leetcodeUrl": meta["leetcodeUrl"],
        "relDir": meta["relDir"],
        "personalStatus": "TODO",
    }


def write_problems_json(problems: list[dict]) -> None:
    records = [public_record(p) for p in problems]
    (ROOT / "problems.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")


def write_problems_csv(problems: list[dict]) -> None:
    path = ROOT / "problems.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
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
        for meta in problems:
            writer.writerow(
                [
                    f"{meta['sprintNumber']:03d}",
                    meta["leetcodeNumber"],
                    meta["title"],
                    meta["category"],
                    meta["difficulty"],
                    meta["leetcodeUrl"],
                    "TODO",
                ]
            )


def write_progress_json(problems: list[dict]) -> None:
    categories: dict[str, dict] = {}
    for meta in problems:
        bucket = categories.setdefault(
            meta["category"],
            {"solved": 0, "total": 0},
        )
        bucket["total"] += 1
    payload = {
        "todo": 300,
        "attempted": 0,
        "review": 0,
        "solved": 0,
        "mastered": 0,
        "personalCompletion": 0,
        "total": 300,
        "note": "Personal completion counts only SOLVED and MASTERED. Reference solutions do not count.",
        "categories": categories,
    }
    (ROOT / "progress.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def category_rows(problems: list[dict]) -> list[tuple[str, int]]:
    rows: list[tuple[str, int]] = []
    seen: dict[str, int] = {}
    for meta in problems:
        seen[meta["category"]] = seen.get(meta["category"], 0) + 1
    order = []
    for meta in problems:
        if meta["category"] not in order:
            order.append(meta["category"])
    for name in order:
        rows.append((name, seen[name]))
    return rows


def render_progress_table(problems: list[dict], solved_by_category: dict[str, int] | None = None) -> str:
    solved_by_category = solved_by_category or {}
    lines = [
        "| Category                           |        Completed | Total |",
        "| ---------------------------------- | ----------------: | ----: |",
    ]
    total_solved = 0
    total = 0
    for name, count in category_rows(problems):
        solved = solved_by_category.get(name, 0)
        total_solved += solved
        total += count
        lines.append(f"| {name:<34} | {solved:>17} | {count:>4} |")
    lines.append(f"| {'TOTAL':<34} | {total_solved:>17} | {total:>4} |")
    return "\n".join(lines)


def render_problem_list(problems: list[dict], statuses: dict[int, str] | None = None) -> str:
    statuses = statuses or {}
    sections: list[str] = []
    current = None
    lines: list[str] = []
    for meta in problems:
        if meta["category"] != current:
            if lines:
                sections.append("\n".join(lines))
            current = meta["category"]
            lines = [f"### {current}", ""]
        status = statuses.get(meta["sprintNumber"], "TODO")
        mark = "x" if status in {"SOLVED", "MASTERED"} else " "
        rel = meta["relDir"].replace("\\", "/")
        lines.append(f"- [{mark}] [{meta['sprintNumber']:03d}. {meta['title']}]({rel}/)")
    if lines:
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def render_root_readme(problems: list[dict]) -> str:
    easy = sum(1 for p in problems if p["difficulty"] == "Easy")
    medium = sum(1 for p in problems if p["difficulty"] == "Medium")
    hard = sum(1 for p in problems if p["difficulty"] == "Hard")
    return f"""# answerscode

300 interview-style algorithm problems with original explanations, Python solutions, and a local viewer. Use it as a study companion while you solve the same problems on LeetCode.

The set is grouped by the patterns that show up most often in software engineering interviews: hashing, two pointers, sliding window, stacks, binary search, linked lists, trees, graphs, backtracking, tries, dynamic programming, and more.

## Quick start

```bash
git clone https://github.com/JosvierR/leetcode-300-sprint.git
cd leetcode-300-sprint
python scripts/serve_viewer.py
```

Open the URL printed in the terminal (usually http://127.0.0.1:8765/). If that port is taken, the server chooses the next free one.

The viewer lists every problem. Search or filter, then read the explanation on the left and the syntax-highlighted Python on the right.

No extra packages are required. Python 3.10+ is enough.

## What you get

Each of the 300 problems has its own folder with:

- **`README.md`** — original notes: pattern, brute force, interview solution, why it works, walkthrough, complexity, edge cases, common mistakes
- **`reference_solution.py`** — interview-quality Python 3 reference
- **`my_solution.py`** — a study copy of that solution so the viewer can show working code immediately; replace it with your own Accepted submission when you solve the problem on LeetCode

Titles, difficulties, and canonical URLs are included. LeetCode problem statements and official editorials are not copied.

## How to learn from this repo

1. Start the viewer with `python scripts/serve_viewer.py`.
2. Pick a category from [STUDY_GUIDE.md](STUDY_GUIDE.md) or go in order from 001.
3. Open the LeetCode link and attempt the problem yourself first.
4. Come back here to compare approaches, not to skip the struggle.
5. Optionally paste your Accepted code into `my_solution.py` and set `Personal Status` in that problem's README.
6. Run `python scripts/update_progress.py` to refresh your local checklist.

Looking at a reference before trying the problem will make the pattern stick less. Use this repo as the answer key after an honest attempt.

## Progress statuses

Fork the repo and track your own work. Statuses live in each problem README:

| Status | Meaning |
| ------ | ------- |
| `TODO` | Not attempted yet |
| `ATTEMPTED` | Tried, not finished |
| `REVIEW` | Needed a hint or read the reference |
| `SOLVED` | Produced an Accepted solution and understands it |
| `MASTERED` | Solved it again later without this repo |

Only `SOLVED` and `MASTERED` count as completed in the table below.

## Difficulty mix

Verified against public LeetCode metadata:

- Easy: {easy}
- Medium: {medium}
- Hard: {hard}

LeetCode sometimes changes difficulty labels. Trust the problem page if a label looks stale.

## Progress

<!-- PROGRESS_TABLE_START -->
{render_progress_table(problems)}
<!-- PROGRESS_TABLE_END -->

## Problem list

<!-- PROBLEM_LIST_START -->
{render_problem_list(problems)}
<!-- PROBLEM_LIST_END -->

## Repository layout

```text
leetcode-300-sprint/
├── README.md
├── STUDY_GUIDE.md
├── CONTRIBUTING.md
├── PROBLEM_TEMPLATE.md
├── problems.json
├── problems.csv
├── progress.json
├── scripts/
└── solutions/
```

Each problem lives in `solutions/<pattern>/<sprint>-<slug>/` and always contains:

- `README.md` — original study notes
- `reference_solution.py` — interview-quality reference implementation
- `my_solution.py` — study copy of the solution (replace with your own code as you go)

## Scripts

```bash
python scripts/serve_viewer.py
python scripts/next_problem.py
python scripts/next_problem.py --category graphs
python scripts/next_problem.py --difficulty medium
python scripts/problem.py 47
python scripts/update_progress.py
python scripts/validate_repo.py
```

`python scripts/serve_viewer.py` starts **answerscode**: explanation on the left, terminal-style Python on the right.

See [scripts/README.md](scripts/README.md) for details.

## Study order

Problems are ordered by pattern. Stay in a category until the idea feels automatic, then move on. [STUDY_GUIDE.md](STUDY_GUIDE.md) explains how to recognize each pattern in an interview.

## Contributing

Fixes to explanations or reference code are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Keep solutions readable and interview-quality. Do not paste LeetCode statements, editorials, or premium content.

## License and sources

Problem titles, numbers, difficulties, and canonical URLs are used for identification only. Problem statements, official editorials, and premium content are not copied. Explanations and reference implementations in this repository are independently written.
"""


def validate_payload(sprint: int, payload: dict) -> None:
    required = [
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
    ]
    missing = [key for key in required if key not in payload]
    if missing:
        raise SystemExit(f"Sprint {sprint:03d} missing fields: {missing}")
    generic_needles = [
        "use dynamic programming to solve the problem efficiently",
        "this is a classic problem",
        "apply the standard algorithm",
    ]
    blob = " ".join(
        str(payload[key]) for key in ("plain", "pattern", "optimal", "why", "takeaway")
    ).lower()
    for needle in generic_needles:
        if needle in blob:
            raise SystemExit(f"Sprint {sprint:03d} has generic explanation text")
    if "class " not in payload["code"] and "def " not in payload["code"]:
        raise SystemExit(f"Sprint {sprint:03d} code does not look like an implementation")


def write_problem_files(problems: list[dict], content: dict[int, dict]) -> None:
    missing = [p["sprintNumber"] for p in problems if p["sprintNumber"] not in content]
    extra = sorted(set(content) - {p["sprintNumber"] for p in problems})
    if missing:
        preview = ", ".join(f"{n:03d}" for n in missing[:20])
        raise SystemExit(f"Missing content for {len(missing)} problems, first: {preview}")
    if extra:
        raise SystemExit(f"Content for unknown sprints: {extra}")

    for meta in problems:
        payload = content[meta["sprintNumber"]]
        validate_payload(meta["sprintNumber"], payload)
        dest = ROOT / meta["relDir"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "README.md").write_text(render_readme(meta, payload), encoding="utf-8")
        (dest / "reference_solution.py").write_text(render_reference(meta, payload), encoding="utf-8")
        (dest / "my_solution.py").write_text(MY_SOLUTION, encoding="utf-8")


def main() -> None:
    sys.path.insert(0, str(BUILD))
    problems = load_catalog()
    if len(problems) != 300:
        raise SystemExit(f"Catalog has {len(problems)} problems, expected 300")
    content = load_content()
    write_problem_files(problems, content)
    write_problems_json(problems)
    write_problems_csv(problems)
    write_progress_json(problems)
    (ROOT / "README.md").write_text(render_root_readme(problems), encoding="utf-8")
    print(f"generated {len(problems)} problem directories")


if __name__ == "__main__":
    main()
