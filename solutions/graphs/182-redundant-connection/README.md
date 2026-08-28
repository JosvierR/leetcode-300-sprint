# 182. Redundant Connection

LeetCode: https://leetcode.com/problems/redundant-connection/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An undirected graph on n nodes (1..n) is built by adding n edges one at a time. After all edges it is a tree plus one extra edge, so it contains a single cycle. Return the extra edge that should be removed to restore a tree, specifically the last edge in the input that closes a cycle.

## Pattern Recognition

Union-Find (DSU) with path compression and union by rank. Process edges in order. If the two endpoints are already in the same component, this edge is redundant. Otherwise union them. The first (and only) failed union is the answer because earlier edges formed a forest and this one created the unique cycle.

## Brute Force Approach

After each added edge, DFS/BFS from one end and see if the other is already reachable. That is O(n) per edge, O(n^2) total. You could also build the whole graph and find any cycle, then pick the latest edge on that cycle; more code for the same answer.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

parent[i]=i, rank 0. find walks to the root while flattening one hop (path compression). union links the lower-rank root under the higher; on a tie, bump rank. Iterate edges; if find(a)==find(b), return [a,b]; else union. Nodes are 1-indexed, so allocate n+1 slots and ignore index 0.

## Why It Works

A tree on k nodes has k-1 edges and one component. Adding an edge inside a component creates a cycle; adding an edge between components does not. DSU's same-root test is exactly 'already connected'. Because we scan in input order, the first same-root edge is the latest edge in the prefix that is cyclic — the one the problem wants when several edges sit on the cycle.

## Walkthrough

edges [1,2],[1,3],[2,3]. Union 1-2: roots 1 and 2, link 2 under 1. Union 1-3: 3 under 1. Edge [2,3]: find(2)=1, find(3)=1, same component, return [2,3]. The triangle's last listed edge is the redundant one even though any of the three would leave a tree.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Build adjacency, DFS to recover the cycle, then pick the rightmost input edge whose both ends lie on that cycle. Same answer, more code.

## Edge Cases

- Triangle of three nodes: last edge of the triangle
- A long path plus a closing chord listed last
- Redundant edge is the last of n edges, connecting two leaves of an almost-tree
- n=3 minimum star vs triangle

## Common Mistakes

- 1-index vs 0-index off-by-one in parent size
- Returning the first edge of the graph instead of the cycle-closing one
- Union without find, which links the wrong nodes once ranks grow
- Treating the graph as directed

## Interview Takeaway

Redundant connection: Union-Find in edge order; the first union that fails is the extra edge.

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
