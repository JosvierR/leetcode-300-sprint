# 199. Detonate the Maximum Bombs

LeetCode: https://leetcode.com/problems/detonate-the-maximum-bombs/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Each bomb is [x, y, radius]. Detonating bomb i also detonates every bomb whose center lies inside or on i's circle. Those explosions chain. You may choose only one initial bomb. Return the size of the largest chain you can start. The relation is directed: i may reach j while j's smaller radius misses i.

## Pattern Recognition

Build a directed graph with an edge i->j when distance(i,j) <= radius_i, using squared integers so you never take a sqrt. Then from each start, DFS/BFS the reachable set and keep the max size. n is small enough for n starts times n nodes.

## Brute Force Approach

For each start, repeatedly scan all bombs and detonate any newly covered one until a round adds nothing. O(n^3) and easy to miss a chain that needs several waves. The graph plus DFS is the same idea, precomputed.

### Complexity

Time: O(n^3)

Space: O(n)

## Optimal Approach

O(n^2) edge construction: for every ordered pair (i,j), edge if (xi-xj)^2 + (yi-yj)^2 <= ri^2. Then n DFS/BFS floods; answer is the largest visited count. Do not undirect the edges. Equal centers: distance 0, so any positive radius reaches the other.

## Why It Works

One initial detonation is a single source in a directed graph; the chain is its reachable set. Because 'i covers j' is not symmetric, treating the graph as undirected overcounts (a large bomb fires a small one that cannot fire back, and you would still walk the reverse). Squared comparison keeps the test exact for integer coordinates.

## Walkthrough

bombs A=(0,0,r=2), B=(3,0,r=1), C=(5,0,r=1). A reaches B (dist 3 > 2? 9 <= 4? no). A misses B and C. B reaches nothing else (dist B to A is 3 > 1, B to C is 2 > 1). C misses B. Every flood has size 1, answer 1. If A's radius is 4, A->B (9<=16) and A->C (25<=16? no), B still misses C. Flood(A)=2, others 1, answer 2. If B's radius is 3, B->A and B->C, flood(B)=3.

## Complexity

Time: O(n^2)

Space: O(n^2)

## Edge Cases

- n = 1: answer 1
- Identical positions: each reaches the other if radius >= 0
- One huge bomb covering everyone, others tiny: answer n from the huge one
- A chain A->B->C with no reverse edges: start at A to get 3

## Common Mistakes

- Building an undirected graph because 'they explode together'
- Comparing distance to radius with floats and failing equality on the boundary
- Detonating all bombs that overlap in one undirected component instead of choosing a start
- Using < instead of <= so a bomb sitting exactly on the circle does not chain

## Interview Takeaway

Bomb chains are directed reachability: edge i->j when j sits in i's radius, then DFS from every start.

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
