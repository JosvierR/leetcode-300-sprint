# Contributing

This repository is a personal study tracker and an independently written answer key. The two roles must stay separate.

## The two solution files

- `reference_solution.py` is a prepared study implementation. It already exists for every problem.
- `my_solution.py` is reserved for the code I write after I solve the problem on LeetCode.

Do not paste reference code into `my_solution.py`. Do not mark a problem `SOLVED` just because the reference file exists.

## Personal status

Update `Personal Status` in the problem README after you work on it:

| Status | Use it when |
| ------ | ----------- |
| `TODO` | Not attempted. |
| `ATTEMPTED` | Tried, not finished. |
| `REVIEW` | Needed a hint or opened the reference. |
| `SOLVED` | Produced an Accepted solution and understand it. |
| `MASTERED` | Solved it again later without this repo. |

Then run:

```bash
python scripts/update_progress.py
```

Only `SOLVED` and `MASTERED` count toward the totals in the root README.

## What belongs in a problem README

Follow [PROBLEM_TEMPLATE.md](PROBLEM_TEMPLATE.md). Explanations must be original. Do not paste LeetCode statements, editorials, or premium content.

## Changing reference code

If a reference implementation is wrong, fix it, and keep the interview-quality bar:

- Correct
- Readable
- Standard Python
- Type hints where they help
- Complexity that would pass a technical interview

Run:

```bash
python scripts/validate_repo.py
```

## Adding notes

Personal review checkboxes at the bottom of each problem README are for my own use. Leave them as checkboxes; `update_progress.py` does not read them.
