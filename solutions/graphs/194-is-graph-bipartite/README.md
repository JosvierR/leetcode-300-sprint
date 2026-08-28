# 194. Is Graph Bipartite?

LeetCode: https://leetcode.com/problems/is-graph-bipartite/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An undirected graph is given as an adjacency list. Decide whether its vertices can be split into two groups so that every edge runs between groups, never inside one. Isolated vertices and disconnected pieces are allowed; each piece is colored on its own.

## Pattern Recognition

2-coloring / bipartite check. BFS or DFS from every uncolored node, painting neighbors the opposite color. A neighbor already painted the same color as the current node is an odd cycle.

## Brute Force Approach

Assign each vertex to group A or B (2^n) and verify every edge crosses. Fine for n <= 20, not for interview n.

### Complexity

Time: O(2^n * E)

Space: O(n)

## Optimal Approach

color[i] is 0 (unseen), 1, or -1. For each start still 0, set it to 1 and BFS. When you see a neighbor with color 0, paint the opposite and enqueue. When you see a neighbor with the same color as node, return false. After all components, return true. DFS with the same paint rule is equivalent.

## Why It Works

A graph is bipartite iff it has no odd cycle. Attempting a 2-coloring fails exactly when a vertex would need both colors, which happens when an odd cycle closes. Disconnected graphs are bipartite iff every component is, so you restart at every uncolored vertex.

## Walkthrough

Square: graph = [[1,3],[0,2],[1,3],[0,2]]. Color 0 as 1, paint 1 and 3 as -1, then 2 as 1 from either. No clash, true. Add edge 0-2: from 0 (color 1) you see 2 already 1, false. A single odd triangle 0-1-2-0 fails on the closing edge.

## Complexity

Time: O(n + E)

Space: O(n)

## Alternative Approaches

Recursive DFS coloring is a few lines shorter. Union-Find variant: for each edge, union node with a 'mirror' of its neighbor; a clash if node and neighbor already share a parent.

## Edge Cases

- Empty graph or all isolated nodes: bipartite
- A single edge: bipartite
- Disconnected mix of even and odd cycles: false as soon as one odd cycle is found
- Self-loop would not be bipartite; typical inputs have none

## Common Mistakes

- Coloring only component 0 and ignoring the rest
- Using a boolean visited flag without storing which color was assigned
- Treating the graph as directed and only walking one direction of an undirected edge

## Interview Takeaway

Bipartite means 2-colorable: paint neighbors opposite, fail on a same-color edge, restart on every component.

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
