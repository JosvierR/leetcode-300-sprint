# 128. Binary Tree Level Order Traversal

LeetCode: https://leetcode.com/problems/binary-tree-level-order-traversal/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Group the nodes of a binary tree by depth, left to right, and return a list of those groups. Depth 0 is the root alone.

## Pattern Recognition

BFS with a level-size snapshot. The queue holds exactly one frontier at a time. There is no recursive return: the answer list is built by appending each finished level. `len(queue)` at the start of a round is the count of nodes that belong to this depth.

## Brute Force Approach

DFS while passing depth, appending `node.val` into `levels[depth]`. That also works and uses the call stack instead of a queue. The BFS version makes the 'one list per level' structure obvious and matches how interviewers usually want this written.

### Complexity

Time: O(n)

Space: O(h)

## Optimal Approach

If the tree is empty, return []. Seed a deque with the root. While the deque is not empty, n = current length. Pop n nodes, record their values, and push their children. Those children will be processed in the next round, which is the next depth. The outer list is the accumulated answer; each inner list is one level.

## Why It Works

BFS visits nodes in order of distance from the root. Freezing the queue length isolates one distance class even though you are already enqueueing the next class. Left-then-right children preserve left-to-right order inside a level.

## Walkthrough

Tree: 4, left 2 (left 1, right 3), right 7. Queue starts [4]. Size 1: pop 4, level [4], push 2 then 7. Size 2: pop 2, then 7, level [2, 7], push 1, 3 (7 has no children). Size 2: pop 1, then 3, level [1, 3]. Queue empty. Result [[4], [2, 7], [1, 3]]. No recursive returns; the queue and `levels` are the only state.

## Complexity

Time: O(n)

Space: O(w)

## Alternative Approaches

DFS with depth index: grow `levels` when `depth == len(levels)`, then append. Same O(n) time.

## Edge Cases

- Empty tree: []
- Single node: [[val]]
- Left-only chain: one node per level
- Wide complete last level: queue holds about n/2 nodes

## Common Mistakes

- Using a list and `pop(0)`, which makes the whole walk quadratic
- Forgetting to snapshot `len(queue)`, so inner and outer levels mix
- Pushing children before finishing the current level's pops without using a size counter

## Interview Takeaway

Level order is BFS with a frozen queue size per depth; the answer is accumulated in a list, not returned from recursion.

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
