import json
from pathlib import Path

problems = json.loads(Path(__file__).with_name("sprint_catalog.json").read_text(encoding="utf-8"))
out_dir = Path(__file__).with_name("category_lists")
out_dir.mkdir(exist_ok=True)

from itertools import groupby

for category, group in groupby(problems, key=lambda p: p["categorySlug"]):
    items = list(group)
    lines = [f"# {items[0]['category']} ({len(items)} problems)", ""]
    for p in items:
        lines.append(
            f"{p['sprintNumber']:03d} | LC {p['leetcodeNumber']} | {p['title']} | {p['difficulty']} | {p['leetcodeUrl']} | {p['relDir']}"
        )
    path = out_dir / f"{category}.txt"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", path.name, len(items))
