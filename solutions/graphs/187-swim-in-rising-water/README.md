# 187. Swim in Rising Water

LeetCode: https://leetcode.com/problems/swim-in-rising-water/

Difficulty: Hard

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An n x n grid of distinct heights. You start at (0,0) and may step 4-directionally. You cannot enter a cell until time t is at least that cell's height; you wait as needed. t also has to cover every cell you already stepped on. Return the least t at which you can stand on the bottom-right cell. Equivalently: minimize the maximum height along a path from start to finish.

## Pattern Recognition

Shortest path where the path cost is the MAX edge/vertex height, not the sum. Dijkstra on that cost: popping a cell with t means t = max height seen on the best path so far; a neighbor is offered t' = max(t, grid[nr][nc]). Binary search on t plus BFS 'can I walk only on cells <= mid?' is the other standard solution.

## Brute Force Approach

DFS/BFS every simple path, track the running max, keep the min over paths. Exponential. Binary search without a connectivity check is meaningless; you must still flood cells <= mid.

### Complexity

Time: O(4^{n^2})

Space: O(n^2)

## Optimal Approach

Min-heap of (t, r, c), seed (grid[0][0], 0, 0), mark visited on push. Pop the smallest t; if you are at the sink, that t is the answer. For each unseen neighbor, push max(current t, neighbor height). Visited-on-push is valid because the first time a cell is pushed it is via the globally smallest t that could reach any frontier cell, and the cost only stays the same or rises.

## Why It Works

The bottleneck of a path is its max vertex. Dijkstra with relaxation nd = max(d, height[nei]) computes the minimum bottleneck from the source (modified Dijkstra / prim-like on a grid). Non-decreasing costs along a path mean the first pop of the sink is optimal. Binary-search+BFS works because reachability on the subgraph {cells <= T} is monotonic in T; the smallest feasible T equals that min-bottleneck.

## Walkthrough

Grid [[1,3,2],[4,0,5],[7,6,8]] — original numbers, n=3. Heap starts (1,0,0). Pop t=1, push neighbors: max(1,3)=3 at (0,1), max(1,4)=4 at (1,0). Pop (3,0,1), push max(3,2)=3 at (0,2) and max(3,0)=3 at (1,1). Pop (3,0,2), push max(3,5)=5 at (1,2). Pop (3,1,1), push max(3,6)=6 at (2,1) (4 already visited). Eventually pop (5,1,2) and push max(5,8)=8 at (2,2). A later pop (6,2,1) would push 8 again but visited already. First time we pop (8,2,2) we return 8. A path that waited on 0 in the middle still has to cover 8 at the sink; the bottleneck is 8. On a grid where the sink is small, Dijkstra may finish with t equal to some interior peak you were forced to climb.

## Complexity

Time: O(n^2 log n)

Space: O(n^2)

## Alternative Approaches

Binary search t in [max(start,end), n*n-1] (or [0, max height]) and BFS/DFS on cells with height <= mid. O(n^2 log H). Union-Find: sort cells by height and union neighbors until start and end connect; that height is the answer.

## Edge Cases

- n=1: return grid[0][0]
- Increasing along the top row then down the right column vs a high wall: Dijkstra picks the better bottleneck
- The highest cell in the grid is on every path (the sink or source): answer is at least that height
- Source taller than everything else: answer is grid[0][0]

## Common Mistakes

- Using ordinary summed Dijkstra, which optimizes travel distance not wait time
- Forgetting max(t, grid[nr][nc]) and adding heights instead
- Binary search with an exclusive bound that skips the exact height of a required cell
- Not counting the start cell's height in the initial t

## Interview Takeaway

Swim in rising water is min-bottleneck path: Dijkstra with t = max(current, next height), or binary search plus flood fill.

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
