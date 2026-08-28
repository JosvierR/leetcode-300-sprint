# 265. Maximal Square

LeetCode: https://leetcode.com/problems/maximal-square/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

In a binary matrix of characters '0' and '1', find the largest axis-aligned square of all ones and return its area (side squared), or 0 if there is no 1.

## Pattern Recognition

Grid DP on side length, not area. dp[r][c] is the largest square whose bottom-right corner is (r-1, c-1). A square of side k needs the three neighboring squares of side k-1.

## Brute Force Approach

For every cell as top-left, try increasing side length while the new row and column are all 1s. O((mn)^2) in the worst case.

### Complexity

Time: O(m*n*min(m,n)^2)

Space: O(1)

## Optimal Approach

State: dp[r][c] = side length of the largest all-1s square ending at matrix[r-1][c-1]. Transition: if the cell is '1', dp = 1 + min(up, left, up-left); if '0', dp = 0. Base: extra 0 row and column so the min formula has no bounds checks. Order: top to bottom, left to right. Track max side, return side*side. Space: one rolling row plus a saved diagonal.

## Why It Works

A k by k square of 1s is a 1 at the bottom-right plus three overlapping (k-1) squares occupying the up, left, and up-left blocks. The smallest of those three sides is the bottleneck; adding 1 grows the square by one layer. A 0 anywhere as bottom-right kills it.

## Walkthrough

matrix [['0','1','1'], ['1','1','1'], ['1','1','0']]. First 1s get side 1. At (1,1) (0-index) min(1,1,0)+1=1. At (1,2): min(1,1,1)+1=2. At (2,1): min(1,1,1)+1=2. At (2,2): cell is 0. Best side 2, area 4.

## Complexity

Time: O(m*n)

Space: O(m*n)

## Alternative Approaches

One array: keep prev_diag, overwrite dp[c] as you scan the row. Time O(mn), space O(n).

## Edge Cases

- All zeros: 0.
- A single 1: area 1.
- A whole matrix of 1s: area m*n if square, else min(m,n)^2.

## Common Mistakes

- Storing area in dp instead of side, then taking min of areas (wrong units).
- Returning the side instead of the area.
- Using max of the three neighbors instead of min.

## Interview Takeaway

Maximal square: dp side = 1 + min(up, left, diagonal) on a '1'.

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
