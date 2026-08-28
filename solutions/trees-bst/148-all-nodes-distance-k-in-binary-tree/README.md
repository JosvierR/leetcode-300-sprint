# 148. All Nodes Distance K in Binary Tree

LeetCode: https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Given a binary tree, a target node object, and an integer k, return the values of every node whose path distance from the target is exactly k. Distance may walk through a parent, not only downward.

## Pattern Recognition

Convert the tree into an undirected graph by recording parents, then BFS from the target. Each BFS layer is distance +1; stop when the layer index equals k.

## Brute Force Approach

For every node, compute its path to the target (via LCA or parent walks) and keep those at length k. Repeats a lot of ancestor work.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

DFS once to fill parent[node]. Then BFS from target, treating left, right, and parent as neighbors, with a seen set so you do not step back. After exactly k layer expansions, the queue is the answer (values). If the queue empties first, there are no such nodes.

## Why It Works

Without parent links you can only go down, so nodes 'above' or in a sibling subtree are invisible. After parents exist, the tree is a graph of degree at most 3 and ordinary BFS distances are path lengths. The seen set is required because parent and child would otherwise bounce forever.

## Walkthrough

Tree 8 / 4 12 / 2 6 10 null, and 6 has left child 5. Target is 4, k=2. Parents: 4->8, 6->4, 5->6, 12->8, 10->12, 2->4. BFS from 4: dist 0 [4]; dist 1 [2, 6, 8]; dist 2 from 2 (none new), from 6 (5), from 8 (12). Queue at dist 2 is [5, 12]. 10 is distance 3.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- k is 0: answer is just the target value
- Target is the root, so the parent neighbor is null
- No node at distance k: empty list
- Target is a leaf and k walks only upward

## Common Mistakes

- Only walking children, missing nodes that sit across the parent
- Matching the target by value instead of node identity when values repeat
- Forgetting seen, which cycles between a node and its parent
- Collecting nodes at distance <= k instead of exactly k

## Interview Takeaway

Distance-k in a tree is BFS on the undirected version: stash parents, then expand left, right, and parent.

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
