# 143. Lowest Common Ancestor of a Binary Tree

LeetCode: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

In a plain binary tree (not a BST), find the deepest node that has both p and q as descendants. A node is a descendant of itself, so if one target sits on the path to the other, that upper target is the answer. Identity is by node object, not by value.

## Pattern Recognition

Post-order search that returns a found node (or null). If both left and right searches return something, this root is the split point. If only one side returns a node, bubble that node up — it is either the LCA already or a target still looking for its partner.

## Brute Force Approach

Record the parent of every node, then walk from p to the root marking ancestors, then walk from q until you hit a marked node. Extra maps and two passes.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

If the current node is null or is p or q, return it. Recurse left and right. If both calls are non-null, p and q live in different subtrees, so the current node is the LCA. Otherwise return the non-null side (or null if both missed).

## Why It Works

The first node whose left and right searches are both hits is the lowest split: any ancestor would also see both hits, but we return at the split, so callers above see only one non-null value and keep bubbling. If one target is ancestor of the other, the ancestor returns itself before exploring below, and the other side of that node is null, so the ancestor bubbles up as the answer.

## Walkthrough

Tree 8 / 3 10, with 3 having 1 and 6, and 6 having 4 and 7. Query p=4, q=7. 8's left search: at 6 both children return 4 and 7, so 6 is returned. 8's right search returns null. 8 therefore returns 6. Query p=1, q=7: at 3, left returns 1 and right returns 7 (via 6), so 3 is the LCA. Query p=1, q=10: 8 sees both sides non-null and is the LCA.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Parent pointers plus two walks to the root, or storing one path as a set. Same O(n) time, extra memory, and you must first parent-link the tree.

## Edge Cases

- p is the ancestor of q (answer is p)
- p and q are the two children of the root
- p or q is the root
- Compare nodes with `is`, not val, if duplicates exist

## Common Mistakes

- Using the BST-value walk (go left if both smaller) on a non-BST
- Comparing .val instead of node identity
- Returning root whenever one child is non-null, which reports an ancestor that is too high

## Interview Takeaway

In a binary tree, the LCA is the node where the searches for p and q first both succeed; bubble a single hit until that split.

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
