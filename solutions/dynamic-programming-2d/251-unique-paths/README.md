# 251. Unique Paths

LeetCode: https://leetcode.com/problems/unique-paths/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A robot starts at the top-left of an m by n grid and may only step right or down. Count how many paths reach the bottom-right cell.

## Pattern Recognition

Grid DP. State ways[r][c] is the number of ways to reach cell (r, c). Every path is a sequence of (m-1) downs and (n-1) rights, so the count also equals C(m+n-2, m-1).

## Brute Force Approach

Recurse from (0, 0): branch right and down, add the two sub-results, memoize cells. Without memo the tree is exponential; with memo it is already the 2-D DP.

### Complexity

Time: O(2^{m+n})

Space: O(m+n)

## Optimal Approach

State: ways[c] = number of paths that reach the current row at column c. Transition: ways[c] += ways[c-1], because the cell is entered from above (old ways[c]) or from the left (already-updated ways[c-1]). Base: first row is all 1s (only rights) and ways[0] stays 1 down the first column (only downs). Order: rows top to bottom, columns left to right. Space: one row of n integers; the previous row is overwritten in place.

## Why It Works

Every path into (r, c) ends with either a down into that cell or a right into that cell. Those two incoming streams are disjoint and cover every legal path, so adding them is exact. The first row and column have only one incoming direction, which seeds the recurrence.

## Walkthrough

m=3, n=3. Start ways = [1, 1, 1]. Row 1: col1 becomes 1+1=2, col2 becomes 1+2=3, ways=[1, 2, 3]. Row 2: col1 becomes 2+1=3, col2 becomes 3+3=6. Answer 6, matching C(4, 2).

## Complexity

Time: O(m*n)

Space: O(n)

## Alternative Approaches

Combinatorics: return math.comb(m + n - 2, m - 1). Same answer in O(min(m, n)) arithmetic. Full m by n table is the interview-friendly picture before compressing to one row.

## Edge Cases

- 1x1 grid: one empty path, answer 1.
- A single row or single column: exactly one path.

## Common Mistakes

- Off-by-one on the number of moves: it is (m-1)+(n-1), not m+n.
- Filling the DP right-to-left so the left neighbor is already the new row.

## Interview Takeaway

Unique-path counts add the two incoming directions; one rolling row is enough.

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
