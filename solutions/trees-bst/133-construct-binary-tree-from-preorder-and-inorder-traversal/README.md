# 133. Construct Binary Tree from Preorder and Inorder Traversal

LeetCode: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Given a tree's preorder and inorder value lists (unique values), rebuild the original binary tree. Preorder tells you the next root; inorder tells you which values belong to its left versus right subtree.

## Pattern Recognition

Divide and conquer on an inorder range. A hashmap maps value -> inorder index so splits are O(1). A shared `pre_index` walks the preorder array once. Each recursive call RETURNS the TreeNode for that inorder slice (or None if the slice is empty). `pre_index` is the only global cursor; it must advance in preorder (root, then whole left, then whole right), which is why you build left before right.

## Brute Force Approach

For each root, linearly scan inorder to find it, slice the two arrays, and recurse. Finding the root is O(n) per node, so O(n^2). Slicing also copies arrays. The hashmap plus index bounds removes both costs.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Build a value-to-index map from inorder. `build(left, right)` consumes `preorder[pre_index]` as this subtree's root, bumps `pre_index`, looks up `mid` in inorder, then `node.left = build(left, mid-1)` and `node.right = build(mid+1, right)`. Empty range (`left > right`) returns None. The returned node is linked by the caller. After the top call, `pre_index` should equal n.

## Why It Works

Preorder's first unused value is always the root of the current subtree. In inorder, that value sits between its left subtree values and its right subtree values. The two child ranges are contiguous, so the same preorder cursor can fill left completely before right. The hashmap is valid because values are unique.

## Walkthrough

preorder = [8, 3, 1, 6, 10], inorder = [1, 3, 6, 8, 10]. index_of[8]=3. build(0,4) makes node 8, pre_index=1. Left build(0,2): takes 3, mid=1, left build(0,0) takes 1 (leaf), right build(2,2) takes 6 (leaf). Right of 8 is build(4,4): takes 10. Recursion returns nodes upward: 1 and 6 hang off 3, 3 and 10 hang off 8. Each call returned a subtree root; pre_index was the shared scan position, not a return value.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Consume preorder with a deque popleft instead of an index. Same algorithm. Postorder+inorder is the symmetric problem: consume roots from the end and build right before left.

## Edge Cases

- Single value: one node
- Left-only tree: inorder is reversed preorder
- Right-only tree: inorder matches preorder
- Empty lists: None (if the judge allows)

## Common Mistakes

- Building the right child before the left, which steals preorder values from the left subtree
- Scanning inorder every time instead of hashing
- Using array slices that desynchronize preorder from inorder lengths
- Assuming values may duplicate (the index map would collide)

## Interview Takeaway

buildTree RETURNS a node for an inorder range; a hashmap plus a preorder cursor is the global scan. Left recursion must run before right.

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
