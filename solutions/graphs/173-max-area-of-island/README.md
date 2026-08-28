# 173. Max Area of Island

LeetCode: https://leetcode.com/problems/max-area-of-island/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Same 4-connected land/water grid as number-of-islands, but land is integer 1 and water is 0. Return the size of the largest island (cell count). If there is no land, return 0.

## Pattern Recognition

Flood fill that RETURNS a size instead of only painting. Each DFS/BFS from a seed computes the component's area; a global `best` keeps the max. Marking land as water (or visited) still prevents double-counting. This is number-of-islands with an extra accumulator per component.

## Brute Force Approach

For every land cell, run a full flood fill to measure its island, without marking globally, so the same island is remeasured from every cell. That is O(mn) fills and quadratic time. Caching component ids first is just flood fill with extra bookkeeping.

### Complexity

Time: O((mn)^2)

Space: O(mn)

## Optimal Approach

Scan for a 1. DFS: if out of bounds or not land, return 0. Otherwise sink the cell to 0 and return 1 plus the four recursive calls. The seed's return value is that island's area; update `best`. Islands never overlap after sinking, so each cell contributes to exactly one area. BFS counting dequeued land cells is equivalent.

## Why It Works

Area is the count of vertices in a component. A post-order sum `1 + sum(neighbors)` is well-defined once the current cell is marked, so each vertex is added once even though the grid graph has cycles. The global max is independent of visit order.

## Walkthrough

Grid: row0 = 0 1 1 0, row1 = 1 1 0 0, row2 = 0 0 0 1. Seed (0,1): DFS sinks (0,1),(0,2),(1,1),(1,0) and returns 4; best=4. Seed (2,3): returns 1; best stays 4. Remaining cells are 0. Answer 4. Each recursive return was a subtree of the flood, not a second scan.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

BFS: increment a counter for each dequeued land cell. Iterative DFS if recursion depth is a worry.

## Edge Cases

- All water: 0
- Single land cell: 1
- Two islands of equal size: either size
- One island filling the grid: mn

## Common Mistakes

- Returning the number of islands instead of the max area
- Forgetting to sink/mark, so overlapping DFS double-counts cells
- Using character '1' on an int grid
- Initializing best to 1, which fails the all-water case

## Interview Takeaway

Max-area island is flood fill that returns component size; keep a global max.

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
