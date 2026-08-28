"""Copy reference implementations into my_solution.py for the viewer."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = '''"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

'''


def strip_reference_header(source: str) -> str:
    text = source.lstrip("\ufeff")
    if not text.startswith('"""'):
        return text.lstrip("\n")
    end = text.find('"""', 3)
    if end == -1:
        return text
    return text[end + 3 :].lstrip("\n")


def main() -> None:
    count = 0
    for path in sorted((ROOT / "solutions").glob("**/reference_solution.py")):
        dest = path.with_name("my_solution.py")
        body = strip_reference_header(path.read_text(encoding="utf-8"))
        dest.write_text(HEADER + body, encoding="utf-8")
        count += 1
    print(f"autofilled {count} my_solution.py files")


if __name__ == "__main__":
    main()
