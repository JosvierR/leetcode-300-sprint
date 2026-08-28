# 181. Find Eventual Safe States

LeetCode: https://leetcode.com/problems/find-eventual-safe-states/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Directed graph as an adjacency list. A node is eventually safe if every path starting there ends at a terminal (a node with no outgoing edges) — equivalently, it cannot reach a cycle. Return all safe node indices in increasing order.

## Pattern Recognition

Safe nodes are the complement of 'nodes that can reach a cycle'. Reverse the edges and run Kahn from terminals: a node becomes safe once every original successor is already known safe (its remaining outdegree hits 0). DFS with colors also works: a node is unsafe if a GRAY back-edge is seen from it; memoize the safe/unsafe outcome.

## Brute Force Approach

From every node, DFS and ask whether any path loops. Without memoization this is exponential. Even with a per-source visited set you re-explore overlapping DAG regions.

### Complexity

Time: O(n(n + e))

Space: O(n)

## Optimal Approach

Build the reverse graph and copy outdegrees. Queue every outdegree-0 node (terminals). While popping: mark safe, and for each predecessor in the reverse graph decrement that predecessor's remaining outdegree; when it hits 0, every original outgoing edge went to a safe node, so enqueue it. Finally list indices where safe is True — already sorted if you scan 0..n-1.

## Why It Works

Terminals are safe by definition. If all edges out of u go to safe nodes, every path from u hits a terminal after a finite walk, so u is safe. Anything on a cycle keeps a positive leftover outdegree forever, and anything that can walk to a cycle has a successor that never becomes safe, so it never peels. Kahn on the reverse graph is this inductive peel.

## Walkthrough

graph = [[1,2],[2,3],[5],[0],[5],[],[]]. Terminals 5 and 6, outdegree 0. Reverse edges include 2->5 so 2 is a pred of 5, 4->5, 0->1, 0->2, 1->2, 1->3, 3->0. Peel 5: outdegree[2] 1->0, outdegree[4] 1->0; enqueue 2 and 4. Peel 6: nothing. Peel 2: outdegree[0] 2->1, outdegree[1] 2->1. Peel 4: marked safe, no further. Nodes 0,1,3 still have leftover because of the cycle 0-1-3-0. Safe list [2,4,5,6].

## Complexity

Time: O(n + e)

Space: O(n + e)

## Alternative Approaches

DFS colors with a `is_safe[node]` cache: GRAY means unsafe (cycle), BLACK after all children safe means safe. Return the True indices.

## Edge Cases

- All terminals (empty neighbor lists): every node is safe
- A single cycle covering all nodes: []
- Self-loop: that node is unsafe
- Node pointing only at a cycle: unsafe even if it is not on the cycle

## Common Mistakes

- Returning nodes that are not on a cycle but can still reach one
- Forgetting to sort (Kahn pop order is not sorted); scanning indices avoids an extra sort
- Running Kahn on the original graph from indegree 0, which is a different question (sources, not sinks)
- Mutating the input adjacency lists while iterating them

## Interview Takeaway

Eventual safe nodes peel from sinks: reverse the graph and Kahn, or DFS-memoize 'this subtree never hits a cycle'.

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
