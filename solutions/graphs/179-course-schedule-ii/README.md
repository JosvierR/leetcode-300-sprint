# 179. Course Schedule II

LeetCode: https://leetcode.com/problems/course-schedule-ii/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Same courses and [a,b] => take b before a as Course Schedule, but now return one valid ordering of all n courses. If a cycle makes that impossible, return an empty list.

## Pattern Recognition

Topological sort via Kahn's algorithm. Nodes with indegree 0 are courses with no unmet prerequisites; they are safe to take next. Repeatedly take one, decrement successors, and enqueue any successor that just hit indegree 0. The dequeue sequence is a topo order. If you cannot dequeue n nodes, a cycle remains.

## Brute Force Approach

DFS 3-color to detect a cycle, and if none, DFS postorder then reverse (the classic DFS topo sort). That is a valid alternative, not really a brute. Generating permutations and checking edges is the actual brute.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

Build graph[pre] -> course and indegree[course]. Seed a queue with every indegree-0 index (including isolated courses). While the queue is live: pop, append to `order`, decrement neighbors, enqueue those that reach 0. At the end, return `order` if its length is n, else []. Any indegree-0 dequeue order is accepted; you do not need the lexicographically smallest unless asked.

## Why It Works

In a DAG, at least one indegree-0 node exists until everything is taken; peeling it cannot violate a constraint because nothing that still needs it has been emitted yet. If a cycle exists, every node on it keeps a leftover indegree and never enters the queue, so the length check fails. The emitted prefix is always a valid start of some linear extension.

## Walkthrough

n=4, edges from prereqs [1,0],[2,0],[3,1],[3,2]: 0->1, 0->2, 1->3, 2->3. Indegrees [0,1,1,2]. Queue starts [0]. Pop 0, order=[0], indegree 1 and 2 become 0, enqueue 1 then 2. Pop 1, order=[0,1], indegree[3]=1. Pop 2, order=[0,1,2], indegree[3]=0, enqueue 3. Pop 3, order=[0,1,2,3]. Length 4, done. If we also had [1,3], indegree[3] would never hit 0 and we would return [].

## Complexity

Time: O(n + e)

Space: O(n + e)

## Alternative Approaches

DFS: on BLACK-paint, push the node; reverse the push list for a topo order. Abort on GRAY. Same O(n+e).

## Edge Cases

- No prereqs: any permutation, commonly 0..n-1
- Single edge [1,0]: [0,1] not [1,0]
- Cycle of two: []
- Disconnected DAGs: concatenate their topo orders in queue-dependent sequence

## Common Mistakes

- Returning a partial order when a cycle exists instead of []
- Forgetting isolated courses in the initial queue
- Decrementing indegree but enqueueing before it hits 0, which duplicates nodes
- Using a stack vs queue is fine for correctness, but mixing it with DFS postorder logic doubles algorithms

## Interview Takeaway

Course Schedule II is Kahn: peel indegree 0, and fail if you cannot peel n nodes.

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
