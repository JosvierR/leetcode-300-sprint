# Scripts

Run these from the repository root.

## Next problem

```bash
python scripts/next_problem.py
python scripts/next_problem.py --category graphs
python scripts/next_problem.py --difficulty medium
```

Prints the first problem whose personal status is `TODO`. Category names can be slugs (`sliding-window`) or display names (`Sliding Window`).

## Look up a problem

```bash
python scripts/problem.py 47
```

Prints paths and metadata for sprint number 47.

## Update progress

```bash
python scripts/update_progress.py
```

Reads `Personal Status` from each problem README, then updates:

- `progress.json`
- `problems.json`
- `problems.csv`
- the progress table and checkboxes in the root `README.md`

Only `SOLVED` and `MASTERED` count as personal completion. A present `reference_solution.py` is ignored.

## Validate the repository

```bash
python scripts/validate_repo.py
```

Checks that there are exactly 300 problem directories, READMEs, reference solutions, and personal placeholders; that metadata is complete; that reference files parse as Python; and that root README links match the folders.
