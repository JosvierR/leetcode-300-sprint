# Contributing

This repository is a public study resource. Keep it useful for people who are learning interview patterns.

## Solutions

- `reference_solution.py` is the shared interview-quality answer. Fix it if you find a bug.
- `my_solution.py` is a study copy of that answer so the viewer can show working code. Learners may replace it with their own LeetCode Accepted solutions.

Do not mark a problem `SOLVED` only because a reference implementation exists.

## Progress (optional, local forks)

If you fork the repo to track your own work, update `Personal Status` in the problem README:

| Status | Use it when |
| ------ | ----------- |
| `TODO` | Not attempted |
| `ATTEMPTED` | Tried, not finished |
| `REVIEW` | Needed a hint or opened the reference |
| `SOLVED` | Produced an Accepted solution and understands it |
| `MASTERED` | Solved it again later without this repo |

Then run:

```bash
python scripts/update_progress.py
```

Only `SOLVED` and `MASTERED` count toward the totals in the root README.

## Problem READMEs

Follow [PROBLEM_TEMPLATE.md](PROBLEM_TEMPLATE.md). Explanations must be original. Do not paste LeetCode statements, editorials, or premium content.

## Changing reference code

Keep the interview-quality bar:

- Correct
- Readable
- Standard Python
- Type hints where they help
- Complexity that would pass a technical interview

Run:

```bash
python scripts/validate_repo.py
```
