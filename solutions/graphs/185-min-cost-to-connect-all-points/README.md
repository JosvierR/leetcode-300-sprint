# 185. Min Cost to Connect All Points

LeetCode: https://leetcode.com/problems/min-cost-to-connect-all-points/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

n points on the plane. Cost to connect i and j is Manhattan |xi-xj|+|yi-yj|. Build a spanning tree of the complete graph and return its minimum total cost (connect all points, no cycles, cheapest).

## Pattern Recognition

Minimum spanning tree on a dense graph. Prim with a binary heap: grow a tree from an arbitrary point, always add the cheapest edge that touches a new vertex. Kruskal with Union-Find on all n^2 edges is the other MST. Implement Prim here because the heap version is natural when you generate Manhattan weights on the fly.

## Brute Force Approach

Enumerate spanning trees or run Prim without a heap (repeatedly scan all unvisited points for the min edge). The scan version is O(n^2) time, which is fine and sometimes faster; the naive 'all subsets of edges' is exponential.

### Complexity

Time: O(n^2 2^n)

Space: O(n)

## Optimal Approach

visited array, heap of (cost, index) seeded with (0, 0) — zero-cost start at point 0. Repeat: pop the cheapest candidate; skip if that index is already in the tree (stale heap entry). Otherwise add it, pay `cost`, and push Manhattan distances from here to every unvisited point. Stop after n successful adds. The sum of paid costs is the MST weight.

## Why It Works

Prim's cut property: the cheapest edge leaving the current tree is in some MST. Stale heap entries appear because we push a new distance every time we add a vertex, without decrease-key; skipping visited pops restores the invariant. Manhattan is just the edge-weight oracle; the MST algorithm does not care that the points are geometric beyond that formula. Starting cost 0 does not add a fake edge.

## Walkthrough

Points (0,0), (2,0), (0,2). Heap (0,0). Pop cost 0, add point 0, push (2,1) and (2,2). Pop (2,1), add point 1, pay 2, push (4,2) for (2,0) to (0,2). Pop (2,2) — leftover from point 0 — add point 2, pay 2. connected=3, total=4. The stale (4,2) is never needed. MST is the two axis edges, not the diagonal of length 4.

## Complexity

Time: O(n^2 log n)

Space: O(n^2)

## Alternative Approaches

Kruskal: generate all pairs, sort by Manhattan, union until n-1 edges. O(n^2 log n) as well. Dense Prim with an O(n) min-scan and no heap is O(n^2) time, O(n) space, and is often the fastest in practice.

## Edge Cases

- One point: 0
- Two points: their Manhattan distance
- Colinear points: MST is the adjacent-segment path, not long jumps
- Duplicate coordinates: 0-cost edges, still skip visited

## Common Mistakes

- Using Euclidean distance
- Paying the heap's stale larger entries instead of skipping visited
- Stopping at n-1 pops instead of n successful adds (the first add has cost 0)
- Kruskal without sorting edges, or forgetting Union-Find cycle checks

## Interview Takeaway

Connect points with Prim: heap of Manhattan edges, skip visited, sum the n accepted costs.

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
