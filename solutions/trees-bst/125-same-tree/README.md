# 125. Same Tree

LeetCode: https://leetcode.com/problems/same-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Two trees are the same when they have identical shape and the same value at every corresponding node.

## Pattern Recognition

Lockstep DFS on two roots. Each call RETURNS a boolean for the pair of subtrees it was given. There is no global: the answer is the AND of 'values match' and both child-pair calls. Structure is encoded by the None cases.

## Brute Force Approach

Serialize both trees (for example preorder with null markers) and compare the strings. Correct, but extra memory and a second pass. The lockstep recursion compares in place.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

If either node is None, they match only when both are None (`p is q`). Otherwise values must be equal and the left pair and right pair must each be the same tree. Short-circuiting AND stops as soon as a mismatch appears. Every recursive return is a yes/no for that pair; nothing is stored outside the stack.

## Why It Works

Equality of trees is the conjunction of local value equality and equality of the two child pairs. The None test is the base of the induction: two empty trees match, one empty and one not do not. That is why you must not treat `p.val == q.val` before checking None.

## Walkthrough

p = 6 with left 2 and right 9. q is identical. Root values match; left call on (2,2) has two empty children and returns True; right call on (9,9) returns True; root returns True. If q's right is 8 instead, the right call gets 9 vs 8, returns False, and the AND at the root is False. Each call only returned a boolean.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Iterative two-stack or two-queue BFS comparing nodes in lockstep, including explicit None placeholders so missing children are noticed.

## Edge Cases

- Both empty: True
- One empty: False
- Same values but different shapes (left child vs right child)
- Values equal in-order but positions swapped

## Common Mistakes

- Comparing p.val before None checks and crashing
- Checking only values and ignoring that one tree has an extra child
- Using `p == q` which compares object identity, not structure

## Interview Takeaway

Same-tree is a boolean returned from each paired recursive call; shape lives in the None cases.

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
