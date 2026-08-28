# 196. Shortest Path in Binary Matrix

LeetCode: https://leetcode.com/problems/shortest-path-in-binary-matrix/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An n by n grid of 0 (open) and 1 (blocked). Move to any of the eight adjacent cells, including diagonals, staying in bounds and on 0s. Return the length of the shortest path from (0,0) to (n-1,n-1), counting cells, not edges. If the start or end is blocked, or no path exists, return -1.

## Pattern Recognition

Grid BFS with 8-direction neighbors. Length is the number of cells, so the start already has length 1. Mark visited when enqueueing; you may overwrite 0 with 1 in the grid to save a separate seen matrix.

## Brute Force Approach

DFS all open paths and keep the shortest. Exponential, and you must still track visited on the current path so you do not loop.

### Complexity

Time: O(8^(n^2))

Space: O(n^2)

## Optimal Approach

If either corner is 1, return -1. If n is 1 and the only cell is 0, return 1. BFS from (0,0) with distance 1, marking the cell blocked. For each of 8 neighbors that are in bounds and still 0, if it is the finish return dist+1, else mark and enqueue with dist+1. Exhausting the queue is -1.

## Why It Works

Unit-cost steps on an unweighted grid: first time you reach the finish is the fewest cells. Eight directions include diagonals, so a straight diagonal on an all-zero grid has length n, not 2n-1. Marking on enqueue prevents the same cell from sitting in the queue many times with worse distances.

## Walkthrough

3x3 all zeros. Start (0,0) dist 1. Diagonal neighbor (1,1) enqueued at 2, then (2,2) returns 3. If (1,1) is 1, you go around: (0,0)->(0,1)->(1,2)->(2,2) length 4, or (0,0)->(1,0)->(2,1)->(2,2) length 4. If (0,0) is 1, return -1 immediately without searching.

## Complexity

Time: O(n^2)

Space: O(n^2)

## Edge Cases

- n = 1, grid [[0]] -> 1; grid [[1]] -> -1
- Start or end blocked
- A wall that forces a long detour vs a diagonal shortcut
- Entire grid open: answer n via the main diagonal

## Common Mistakes

- Using only 4 directions
- Returning the number of steps (n-1) instead of the number of cells (n) on the diagonal
- Forgetting to reject a blocked start
- Not marking visited and blowing the queue

## Interview Takeaway

Eight-direction grid shortest path is BFS; count cells, and treat 1 as already visited.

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
