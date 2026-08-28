# 140. Flatten Binary Tree to Linked List

LeetCode: https://leetcode.com/problems/flatten-binary-tree-to-linked-list/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Rewrite the tree in place into a right-skewed linked list whose order is the original preorder (node, left, right). Every left pointer becomes null; each right pointer is the next node in that preorder.

## Pattern Recognition

Reverse preorder with a trailing pointer. Visit right, then left, then the node, and splice the already-flattened suffix onto this node's right. The global prev is the head of that suffix.

## Brute Force Approach

Dump preorder nodes into an array, then walk the array wiring right pointers and clearing lefts. Easy, but O(n) extra memory and two passes.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Recurse on the right subtree first, then the left. After both return, prev already points at the first node of the flattened remainder of the preorder. Set node.right = prev, node.left = None, then move prev to this node. Processing right before left is what makes the list grow backward from the preorder tail toward the root.

## Why It Works

Preorder is node-left-right, so the reverse visit order is right-left-node. Building the list from the tail means when you reach a node, everything that should follow it in preorder is already a linked list headed by prev. Wiring right to prev and clearing left is the only mutation needed.

## Walkthrough

Tree 8 with left 3 (children 1 and 6) and right 9. Reverse visits: 9, then 6, 1, 3, then 8. prev starts None. After 9: 9.right=None, prev=9. After 6: 6.right=9, prev=6. After 1: 1.right=6, prev=1. After 3: 3.right=1, prev=3. After 8: 8.right=3, lefts all None. List 8-3-1-6-9, which is preorder.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Forward recursion: flatten left and right, then find the tail of the flattened left and hang the flattened right off that tail. Same O(n) time but the tail walk can make it O(n^2) unless you return the tail from each call. Morris-style predecessor threading can do it in O(1) extra space.

## Edge Cases

- Empty tree and single node are already flat
- Left-only spine, which must become a right spine
- Right-only spine, which should stay a right spine with lefts still None

## Common Mistakes

- Flattening left before right, which reverses the preorder pieces
- Forgetting to null out left, leaving a cyclic or two-child node
- Saving left/right children after mutating right, so the original left is lost

## Interview Takeaway

To flatten into preorder in place, walk reverse preorder and always attach the already-built tail with a prev pointer.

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
