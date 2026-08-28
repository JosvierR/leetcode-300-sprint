# 131. Validate Binary Search Tree

LeetCode: https://leetcode.com/problems/validate-binary-search-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

A binary search tree requires every node to be strictly greater than the entire left subtree and strictly less than the entire right subtree, not merely greater than its left child and less than its right child.

## Pattern Recognition

DFS with a legal open interval (low, high) passed DOWN. The recursive call RETURNS whether that subtree respects the interval. Bounds tighten at each step: left child inherits (low, node.val), right child inherits (node.val, high). There is no global except the constant infinities at the root. Comparing only to the parent is the trap this pattern exists to avoid.

## Brute Force Approach

Inorder traversal into an array, then check that the array is strictly increasing. Correct because BST inorder is sorted. Uses O(n) extra memory (or O(h) if you only keep the previous value). The bounds method certifies as you go and can fail early.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

valid(node, low, high): empty is True. If `node.val` is not strictly inside (low, high), False. Both children must be valid with the narrowed windows. Start from (-inf, inf), or use `None` sentinels and skip a side of the comparison when that bound is missing. The return is a boolean for the whole subtree; the bounds are arguments, not return values.

## Why It Works

A value deep on the right of a left child can still be larger than some ancestor. Parent-only checks miss that. The interval is exactly the constraint inherited from all ancestors: everything left of an ancestor A must be < A.val, everything right must be > A.val. Tightening high on the left and low on the right maintains that invariant.

## Walkthrough

Invalid tree: 5, left 3, right 7 (left 4). valid(5, -inf, inf) ok. Left valid(3, -inf, 5) ok. Right valid(7, 5, inf) ok. Then valid(4, 5, 7): 4 is not > 5, return False. A parent-only check would have accepted 4 < 7 and wrongly said True. Valid tree 5 / 3 / 7 with 7's left 6: valid(6, 5, 7) succeeds. Each call returned a boolean; bounds only moved downward.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Inorder with `prev` held in a nonlocal: visit left, require node.val > prev, set prev, visit right. Returns boolean via a flag or via the recursion. O(n) time, O(h) space.

## Edge Cases

- Single node: True
- Duplicates: False (strict BST)
- Node that is fine vs parent but violates a grandparent bound
- Integer extremes: use inf or None so you do not collide with INT_MIN/MAX as node values
- Right child equal to root: invalid

## Common Mistakes

- Only checking left.val < node.val < right.val
- Using <= in the bound test when the tree must be strict
- Reusing a mutable bound object incorrectly across sibling calls
- Inorder solution that allows equal neighbors

## Interview Takeaway

Validate a BST with min/max bounds passed down; the call RETURNS a boolean. Parent comparison alone is not a BST test.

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
