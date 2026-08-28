# 263. Minimum Path Sum

LeetCode: https://leetcode.com/problems/minimum-path-sum/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Move only right or down through a grid of non-negative numbers. Return the minimum sum of cells along a path from the top-left to the bottom-right, including both ends.

## Pattern Recognition

Grid path DP, same skeleton as unique paths, but take min of the two incoming sums instead of adding way-counts.

## Brute Force Approach

DFS right/down, accumulate sums, keep the min at the finish. Exponential.

### Complexity

Time: O(2^{m+n})

Space: O(m+n)

## Optimal Approach

State: best[c] at row r is the min path sum to (r, c). Transition: best[c] = grid[r][c] + min(best[c] from above, best[c-1] from left). Base: first row is a prefix sum of the first grid row; first column accumulates downward. Order: top to bottom, left to right. Space: one row.

## Why It Works

Every path into a cell ends with a step from the left or from above. The cheaper of those two prefixes plus the cell itself is optimal because grid values are included exactly once and there are no negative-cycle concerns on a DAG.

## Walkthrough

grid=[[1, 3, 1], [2, 4, 2]]. First row best=[1, 4, 5]. Row 1: col0=1+2=3; col1=4+min(3,4)=7; col2=2+min(7,5)=7. Answer 7 via 1-3-1-2.

## Complexity

Time: O(m*n)

Space: O(n)

## Edge Cases

- 1x1 grid: the single cell.
- A single row or column: forced prefix/column sum.

## Common Mistakes

- Forgetting to include the starting cell.
- Allowing left/up moves, which the problem forbids and which would need extra care.

## Interview Takeaway

Min path sum is unique-paths DP with min of incoming prefixes instead of a sum of counts.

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
