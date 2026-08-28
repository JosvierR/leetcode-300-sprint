# 172. Clone Graph

LeetCode: https://leetcode.com/problems/clone-graph/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

You are given one node of an undirected connected graph. Each node has a value and a list of neighbor nodes. Build a deep copy: new Node objects, same values, same adjacency, no shared references with the original.

## Pattern Recognition

Graph clone with a hashmap original -> copy. DFS or BFS both work. The map is the visited set and the wiring table: the first time you see a node you allocate its clone and store it; every later edge to that node reuses the same clone, which is what keeps cycles from looping forever and what keeps the copy connected correctly.

## Brute Force Approach

There is no honest brute that skips the map. Serializing to an adjacency list of values and rebuilding can work only when values are unique (they usually are 1..n). That still hides the real issue: identity, not values, is what you must copy. Without a map, a cycle or a diamond (two paths to the same node) produces duplicate clones or infinite recursion.

### Complexity

Time: O(V + E)

Space: O(V)

## Optimal Approach

If the start is None, return None. Otherwise DFS: if curr is already in `clones`, return that clone. Else construct `Node(curr.val)` with an empty neighbor list, immediately put it in the map (before walking neighbors — that is the cycle break), then for each original neighbor append `dfs(neighbor)` onto the copy's list. Return the clone of the start node. BFS is the same map with a queue: create the clone when first discovered, enqueue the original, and wire neighbors as they are processed.

## Why It Works

Registering the clone before traversing neighbors is the invariant that makes undirected cycles safe: a back-edge finds the in-progress clone instead of allocating a second one. The map guarantees a 1-1 correspondence of objects. Neighbor lists are rebuilt by following original edges once per directed appearance; because the input is undirected, both directions get copied.

## Walkthrough

Triangle: A(1) connected to B(2) and C(3); B-C also linked. DFS(A) makes A', map {A:A'}. First neighbor B: DFS(B) makes B', map {A:A', B:B'}. B's neighbors are A and C. DFS(A) hits the map, returns A' (no extra node). DFS(C) makes C', then C's neighbors A and B both resolve from the map. Unwinding, B'.neighbors = [A', C'], C'.neighbors = [A', B'], A'.neighbors = [B', C']. Three new objects, same triangle, no aliasing.

## Complexity

Time: O(V + E)

Space: O(V)

## Alternative Approaches

BFS: queue originals, create clones on discovery, append clone-neighbors while dequeuing. Same complexity. Either traversal is accepted.

## Edge Cases

- None input: return None
- Single node with empty neighbors: clone with []
- Single node with a self-loop: clone.neighbors lists the clone itself
- Complete graph on a few nodes: every clone list has length V-1

## Common Mistakes

- Using `neighbors=[]` as a default argument, so every Node shares one list
- Walking neighbors before inserting into the map, which infinite-loops on a cycle
- Copying values but pointing the new node's neighbors at original nodes
- Keying the map on `val` instead of object identity if the prompt ever allowed duplicate values

## Interview Takeaway

Clone a graph with original-to-copy hashmap; insert the new node before you recurse, or cycles never terminate.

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
