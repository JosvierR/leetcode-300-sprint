# 178. Course Schedule

LeetCode: https://leetcode.com/problems/course-schedule/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

There are `numCourses` labeled 0..n-1. Each prerequisite pair [a, b] means you must take b before a (directed edge b -> a). Return whether you can finish every course, i.e. whether this directed graph is acyclic.

## Pattern Recognition

Directed cycle detection. Three-color DFS: WHITE = unvisited, GRAY = on the current path (back-edge into GRAY is a cycle), BLACK = finished. Alternatively Kahn's algorithm: repeatedly take indegree-0 nodes; leftover nodes with indegree > 0 sit on a cycle.

## Brute Force Approach

Enumerate every permutation of courses and test whether it respects all edges. n! and useless. You could also DFS without colors and use a recursion-stack set rebuilt from scratch; that is the same algorithm with a worse explanation.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

Build adjacency lists: for [course, pre] append course onto pre's list. Color every node WHITE. For each WHITE node, DFS: paint GRAY, recurse on neighbors, then paint BLACK. If you ever recurse onto GRAY, return False. If every node goes BLACK, return True. Isolated nodes are acyclic by themselves.

## Why It Works

In a directed graph a back-edge to an ancestor on the DFS stack is necessary and sufficient for a cycle. GRAY means 'ancestor on this walk'. BLACK means 'this subgraph is already known acyclic', so a forward/cross edge into BLACK is safe. Kahn's leftover set is the same cycle: a node never reaches indegree 0 iff something in a strongly cyclic bunch always points at it.

## Walkthrough

n=4, prereqs [1,0],[2,1],[3,1],[1,3] so edges 0->1, 1->2, 1->3, 3->1. DFS(0): GRAY, go to 1, GRAY, go to 2, GRAY then BLACK. From 1 go to 3, GRAY, 3's neighbor is 1 which is GRAY -> cycle, False. Drop [1,3]: 3 goes BLACK, 1 BLACK, 0 BLACK, 2 already BLACK, True. Order of starting points does not matter because a cycle is reachable from some WHITE node in its component.

## Complexity

Time: O(n + e)

Space: O(n + e)

## Alternative Approaches

Kahn: queue all indegree-0 courses, peel edges, succeed iff you popped n nodes. Same complexity; the follow-up (Course Schedule II) wants the pop order.

## Edge Cases

- No prerequisites: True
- Self-loop [0,0]: False
- Two nodes pointing at each other: False
- A long chain 0->1->...->n-1: True, recursion depth n

## Common Mistakes

- Reversing the edge (treating [a,b] as a -> b)
- Using an undirected visited set that treats cross-edges as cycles
- Painting BLACK too early, before children are finished, which misses back-edges
- Stopping after one component and ignoring a cycle elsewhere

## Interview Takeaway

Course Schedule is 'is this directed graph a DAG?': 3-color DFS or Kahn both answer it.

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
