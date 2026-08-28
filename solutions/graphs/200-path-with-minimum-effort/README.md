# 200. Path With Minimum Effort

LeetCode: https://leetcode.com/problems/path-with-minimum-effort/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A height map. You walk 4-directionally from the top-left cell to the bottom-right. The effort of a path is the largest absolute height gap between two consecutive cells on that path. Choose the path whose effort is as small as possible. A flat path has effort 0.

## Pattern Recognition

Minimax path: minimize the maximum edge cost. Dijkstra with cost(neighbor) = max(effort_so_far, abs(height difference)), or binary search on the effort threshold plus a BFS/DFS that only uses edges whose gap is <= mid.

## Brute Force Approach

DFS every path, track the max gap along it, take the min over paths. Exponential.

### Complexity

Time: O(4^(mn))

Space: O(mn)

## Optimal Approach

Dijkstra: effort[r][c] is the best (smallest) max-gap found to that cell. Heap of (effort, r, c), start 0 at (0,0). Pop the smallest effort; first time you pop the destination that effort is optimal. For each 4-neighbor, candidate = max(current effort, abs height diff); if it improves effort[nr][nc], push. Skip stale heap entries whose effort is worse than the recorded best.

## Why It Works

The 'length' of a path is not a sum, it is a running max, but the same greedy argument as Dijkstra holds because max(a, x) is monotone: extending a path never decreases effort, so the first time you pop a cell you have already found its globally best effort. Binary search works because 'there exists a path with max gap <= X' is monotonic in X.

## Walkthrough

heights = [[1,8],[2,3]]. Two routes. Right then down: gaps |8-1|=7 and |3-8|=5, effort 7. Down then right: |2-1|=1 and |3-2|=1, effort 1. Dijkstra: (0,0,0) pops, neighbor (0,1) with 7 and (1,0) with 1. Pop (1,0) effort 1, push (1,1) with max(1,1)=1. Pop (1,1) with 1, return 1. The stale 7-path never beats it.

## Complexity

Time: O(mn log(mn))

Space: O(mn)

## Alternative Approaches

Binary search X in [0, max-min]. For a fixed X, BFS/DFS from (0,0) using only edges with abs diff <= X. If the finish is reachable, try a smaller X. O(mn log H) with H the height range. Same idea, no heap.

## Edge Cases

- 1x1 grid: effort 0, you do not move
- Strictly increasing staircase: effort is the max consecutive step
- A huge wall with a long flat detour: Dijkstra takes the detour's small max gap
- All heights equal: 0

## Common Mistakes

- Using the sum of gaps (ordinary shortest path) instead of the max
- BFS without a threshold, which minimizes steps not effort
- Binary search off-by-one on the high bound (use max(height)-min(height))
- 4 vs 8 directions; this problem is 4-neighbor

## Interview Takeaway

Minimum effort is minimax shortest path: Dijkstra where the new cost is max(old, abs height diff), or binary search plus a connectivity check.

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
