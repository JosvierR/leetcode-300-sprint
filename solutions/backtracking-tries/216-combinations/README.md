# 216. Combinations

LeetCode: https://leetcode.com/problems/combinations/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

List every way to choose k distinct integers from 1..n. Order inside a combination does not matter.

## Pattern Recognition

n-choose-k backtracking. Choice: next integer >= start. Constraint: remaining numbers must still be enough to finish k slots (prune the loop end). Recurse with value+1. Undo. Record only at length k, unlike Subsets which records every node.

## Brute Force Approach

Generate all subsets of 1..n and keep those of size k. That is 2^n instead of C(n,k).

### Complexity

Time: O(n * 2^n)

Space: O(k)

## Optimal Approach

DFS from start. When path has k numbers, copy it. Otherwise loop value from start to n-need+1, append, recurse value+1, pop. Numbers are 1-indexed; start begins at 1.

## Why It Works

Forward-only values make combinations unique. The last-index prune is valid because if you pick a number so large that fewer than `need` integers remain through n, that branch cannot reach size k.

## Walkthrough

n = 4, k = 2. need starts at 2, last = 3, so the first pick is 1..3.

- 1, then 2,3,4 -> [1,2] [1,3] [1,4]
- 2, then 3,4 -> [2,3] [2,4]
- 3, then 4 -> [3,4]
- 4 is not a legal first pick because last=3.

Six combinations, C(4,2).

## Complexity

Time: O(k * C(n,k))

Space: O(k)

## Edge Cases

- k = 1 returns [[1],[2],...,[n]].
- k = n returns [[1,2,...,n]].
- k = 0 is usually not asked; it would be [[]].

## Common Mistakes

- Starting the range at 0.
- Recording every prefix like Subsets.
- Looping through n without the need prune (still correct, just slower).

## Interview Takeaway

Combinations are subsets of a fixed size: loop from start, stop at k, prune when too few numbers remain.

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
