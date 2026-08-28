# 201. Find if Path Exists in Graph

LeetCode: https://leetcode.com/problems/find-if-path-exists-in-graph/

Difficulty: Easy

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An undirected graph with n nodes labeled 0..n-1 and a list of edges. Return whether a path exists from source to destination. The graph may be disconnected and may have extra unused components.

## Pattern Recognition

Connectivity query. Union-Find all edges, then compare find(source) and find(destination). BFS or DFS from source with a seen set is equally fine and easier if you already have adjacency lists in mind.

## Brute Force Approach

DFS/BFS from source; that is already linear and optimal. A truly worse brute is enumerating all simple paths.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

parent[i] = i. Union both ends of every edge. Path exists iff the two endpoints share a root. If source == destination, find returns the same node even with no edges. Building adjacency lists and BFS from source until you hit destination (or empty the queue) is the same O(n+E) story.

## Why It Works

Undirected edges generate an equivalence relation 'in the same connected component'. Union-Find is that relation. A path exists exactly when the two nodes were merged, possibly through a chain of other vertices.

## Walkthrough

n=6, edges 0-1, 0-2, 3-5, source 0 destination 2. Unions put 0,1,2 together and 3,5 together; 4 is alone. find(0)==find(2), true. Same graph, destination 5: different roots, false. source=4 destination=4: true with no edges touching 4.

## Complexity

Time: O(n + E)

Space: O(n)

## Alternative Approaches

BFS/DFS from source. Prefer this if you only have one query; Union-Find is nicer if you imagine many queries after the graph is built.

## Edge Cases

- source == destination: true even if n=1 and edges is empty
- No edges and source != destination: false
- A path that weaves through many intermediate nodes
- Multiple edges and unused nodes

## Common Mistakes

- Building directed adjacency (only a->b) on an undirected input
- Forgetting source == destination
- BFS without a seen set on a graph with cycles

## Interview Takeaway

Path existence in an undirected graph is a component check: Union-Find the edges or BFS from the source.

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
