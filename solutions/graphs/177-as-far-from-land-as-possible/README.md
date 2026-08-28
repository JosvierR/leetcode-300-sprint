# 177. As Far from Land as Possible

LeetCode: https://leetcode.com/problems/as-far-from-land-as-possible/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An n x n grid of land (1) and water (0). For each water cell, the distance to land is the Manhattan steps to the nearest 1. Return the maximum of those distances. If the map is all land or all water, return -1.

## Pattern Recognition

Multi-source BFS from every land cell at once. The BFS layer index is the distance to the closest land. The last layer that paints a water cell is the answer. Same shape as rotting oranges; land plays the role of initially rotten fruit.

## Brute Force Approach

For every water cell, BFS until you hit land. That is one search per water cell, O(n^2) searches of size O(n^2). You can also compute min Manhattan against every land cell explicitly, O(n^4) if you are careless.

### Complexity

Time: O(n^4)

Space: O(n^2)

## Optimal Approach

Enqueue all land. If the queue is empty or already holds every cell, return -1. Then standard level BFS: each round increments `dist` and paints neighboring water as land (visited) while enqueueing it. When the queue finally dries up, `dist` is the last water layer's distance — the farthest water from any land.

## Why It Works

Starting from all land simultaneously makes the first visit to a water cell happen along a shortest path to some land. Layers are equidistant fronts, so the maximum layer index among water cells is max-over-water of min-distance-to-land. All-land has no water to score; all-water has no source, so both are defined as -1.

## Walkthrough

Grid: row0 = 1 0 0, row1 = 0 0 0, row2 = 0 0 0. Queue = [(0,0)]. Level loop: dist becomes 0 while processing the land and painting (0,1) and (1,0). dist=1 paints (0,2),(1,1),(2,0). dist=2 paints (1,2) and (2,1). dist=3 paints (2,2). dist=4 processes (2,2) with nothing left to paint; the queue empties and we return 4 — Manhattan from the corner land to the opposite-corner water.

## Complexity

Time: O(n^2)

Space: O(n^2)

## Alternative Approaches

Store (r,c,d) on the queue instead of level-size loops. Same bound. DP in four sweeps can also compute nearest-land distances without an explicit queue.

## Edge Cases

- Single land in a corner: answer is 2*(n-1) to the opposite corner
- All 1s or all 0s: -1
- Land on every border, water in the middle: answer is the radius to the center hole
- n = 1: either [0] or [1], both -1

## Common Mistakes

- Returning 0 for all-land instead of -1
- Single-source BFS from one land cell, which measures distance to that land, not the nearest
- Off-by-one on the level counter (counting land as distance 1)
- Using Euclidean distance; the grid metric is 4-directional Manhattan

## Interview Takeaway

Farthest water from land is multi-source BFS from every 1; the last layer is the answer.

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
