# 188. All Paths From Source to Target

LeetCode: https://leetcode.com/problems/all-paths-from-source-to-target/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A directed acyclic graph is given as an adjacency list: graph[i] lists the nodes you can step to from i. Nodes are 0 through n-1. Collect every directed path that starts at 0 and ends at n-1. Because the graph is a DAG, a path cannot loop, so you never need a global visited set; you only need the current path.

## Pattern Recognition

DAG DFS with backtracking. The live path list is the spine from the source. Hitting the sink copies that spine into the answer; popping restores the prefix for the next outgoing edge. Sharing nodes across different paths is allowed, so do not mark a node as globally spent.

## Brute Force Approach

BFS of partial paths: enqueue every prefix starting from [0], and whenever the last node is the sink, record a copy. Same exponential output, but every prefix is a new list, so memory is worse than a single backtracking buffer.

### Complexity

Time: O(2^n * n)

Space: O(2^n * n)

## Optimal Approach

Start path as [0] and DFS from 0. If the current node is n-1, append path.copy() to the result and return. Otherwise try each neighbor: push it, recurse, pop. The DAG guarantee means you cannot spin forever, and every source-to-sink walk is generated exactly once in the order of the adjacency lists.

## Why It Works

Every source-to-sink route is a unique sequence of DAG edges. Extending the path by one neighbor enumerates those sequences without missing a branch. Copying at the sink freezes a complete route; popping is the invariant that the list always equals the nodes on the current recursion stack.

## Walkthrough

graph = [[1, 2], [3], [3], []] so n-1 is 3. Path starts [0]. From 0 take 1: [0,1], then 3: [0,1,3] is a sink, copy it, pop 3 then 1. From 0 take 2: [0,2], then 3: [0,2,3], copy. Result [[0,1,3],[0,2,3]]. If 1 also pointed at 2, a third path [0,1,2,3] would appear because 1 is not globally marked visited.

## Complexity

Time: O(2^n * n)

Space: O(n)

## Alternative Approaches

Iterative BFS of path lists works and naturally produces paths in increasing length, but allocates a new list per prefix. Recursion with a shared buffer is the usual interview write-up.

## Edge Cases

- n = 1: the only path is [0]
- A node with no outgoing edges that is not the sink simply dies; it contributes no path
- Many overlapping routes that share prefixes
- A complete DAG from 0 to n-1 produces exponentially many paths

## Common Mistakes

- Using a global visited set, which drops valid paths that reuse a node on a different route
- Appending the path object itself instead of path.copy(), so later pops corrupt stored answers
- Forgetting to pop after the recursive call

## Interview Takeaway

On a DAG, path enumeration is backtracking: copy at the sink, pop on the way up, and never globally consume a node.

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
