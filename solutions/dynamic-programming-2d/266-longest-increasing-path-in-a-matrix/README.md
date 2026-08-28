# 266. Longest Increasing Path in a Matrix

LeetCode: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

From any cell you may step to a 4-neighbor that is strictly greater. Paths never need to be contiguous in value, only increasing. Return the longest such path length in cells.

## Pattern Recognition

DAG DP on the matrix graph. Edges point from smaller to larger, so the graph is acyclic. Memoized DFS computes the longest chain from each cell once.

## Brute Force Approach

DFS from every cell without memo, exploring all increasing walks. Exponential on grids with many increasing chains.

### Complexity

Time: O(4^{m*n})

Space: O(m*n)

## Optimal Approach

State: memo[r][c] = longest increasing path starting at (r, c). Transition: 1 + max(dfs of neighbors with strictly larger value), or 1 if none. Base: a local maximum has length 1. Order: recursion follows increasing values, so it bottoms out at peaks; memo fills on the way back. Start DFS from every cell, take the global max. Space O(mn) memo plus recursion depth O(mn) worst.

## Why It Works

Strict increase forbids cycles, so each cell's longest path is a well-defined maximum over a finite DAG. Memoization means each cell's adjacency list is processed once. You cannot iterate cells in arbitrary row-major order unless you sort by value first; DFS lets the data order itself.

## Walkthrough

matrix=[[1, 2], [4, 3]]. From 3 you can still step left into 4 because 4 > 3, so 1-2-3-4 is a 4-cell increasing path. From 1 the other branch 1-4 has length 2. memo[0][0] becomes 4. Answer 4.

## Complexity

Time: O(m*n)

Space: O(m*n)

## Alternative Approaches

Kahn-style: process cells in increasing-value order, relax dp[neighbor] = max(dp[neighbor], dp[cell]+1). Same O(mn) after sorting or a bucket by value.

## Edge Cases

- All equal values: no edges, answer 1.
- Strictly increasing rows: the longest row (or a snake if columns also increase).
- 1x1: 1.

## Common Mistakes

- Allowing >= instead of > (creates cycles / infinite recursion).
- Skipping memo, which times out on large increasing regions.
- 4-direction vs 8-direction; only orthogonal neighbors count.

## Interview Takeaway

Longest increasing path is DAG longest-path: DFS + memo on strictly greater neighbors.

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
