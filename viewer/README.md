# answerscode viewer

Local UI for browsing all 300 problems, explanations, and Python solutions.

## Run

From the repository root:

```bash
python scripts/serve_viewer.py
```

Then open:

```text
http://127.0.0.1:8765/
```

If 8765 is already taken, the server uses the next free port and prints it.

## Use

- Search by title, sprint number, LeetCode number, or pattern
- Filter Easy / Medium / Hard
- Click a problem
- Left: explanation
- Right: terminal with syntax-colored Python
- Tabs: `reference_solution.py` and `my_solution.py`
- Copy copies the visible file

Keys: `/` focuses search. `j` / `k` or arrow keys move through the list.
