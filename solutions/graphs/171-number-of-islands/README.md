# 171. Number of Islands

LeetCode: https://leetcode.com/problems/number-of-islands/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A grid of characters holds land ('1') and water ('0'). An island is a 4-connected blob of land (up/down/left/right, no diagonals). Count how many separate blobs there are.

## Pattern Recognition

Flood fill / connected components on a grid graph. Each land cell is a vertex; an edge exists between orthogonal land neighbors. The answer is the number of components. DFS or BFS both work: start a search from an unseen '1', paint the whole component so it cannot be counted again, then scan for the next seed.

## Brute Force Approach

For every land cell, scan the entire remaining grid to see whether it already belongs to a counted island (for example by comparing against a list of previously saved coordinate sets). That is quadratic in the number of land cells and hides the graph structure. A Union-Find over all cells also works but is heavier than a single flood fill.

### Complexity

Time: O((mn)^2)

Space: O(mn)

## Optimal Approach

Scan row-major. When you see a '1', increment the island count and DFS from that cell: mark it water (or otherwise visited) and recurse on its four neighbors. Marking is the visit flag; a later scan never restarts a search on that land. BFS with a queue is the same algorithm with an explicit frontier instead of the call stack. Implement DFS in interviews unless the grid is huge enough that recursion depth is a concern.

## Why It Works

Each DFS (or BFS) from a seed visits exactly the cells reachable by land-to-land steps, so it corresponds 1-1 with a connected component. Destroying or marking those cells is an invariant: every remaining '1' is a cell that has not yet been assigned to any counted island. Orthogonal adjacency is the edge relation; skipping diagonals matches the problem's neighborhood.

## Walkthrough

Grid 3x4: row0 = 1 1 0 1, row1 = 1 0 0 1, row2 = 0 0 1 0. Scan (0,0)='1', count=1, DFS paints (0,0),(0,1),(1,0) to '0'. Next unseen '1' is (0,3); count=2, DFS paints (0,3),(1,3). Next unseen '1' is (2,2); count=3, paints itself. Scan finishes. Three islands. The DFS stack at the first seed went (0,0)->(0,1)->(1,0) and all neighbor checks then hit water or bounds.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

BFS: enqueue the seed, mark, and expand four ways. Same O(mn). Iterative DFS with an explicit stack avoids Python recursion limits on a 300x300 all-land grid.

## Edge Cases

- Empty grid or a single water cell: 0
- Entire grid land: 1 island
- Checkerboard of 1s with no orthogonal neighbors: each 1 is its own island
- A thin land snake that snakes through the whole grid: 1 island, deep recursion

## Common Mistakes

- Treating diagonal cells as connected
- Counting every '1' instead of every component (forgetting to flood-fill)
- Using a visited set but forgetting to mark before recursing, which can blow the stack on cycles in the grid graph
- Comparing to integer 1 instead of the character '1'

## Interview Takeaway

Number of islands is component-count: one flood fill per unseen land cell, DFS or BFS, mark as you go.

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
