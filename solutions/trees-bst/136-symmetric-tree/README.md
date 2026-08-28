# 136. Symmetric Tree

LeetCode: https://leetcode.com/problems/symmetric-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Decide whether a binary tree is a mirror of itself: the left subtree should look like the right subtree reflected across the root. Values must match in that mirrored pairing, not merely by level-order.

## Pattern Recognition

Two-pointer tree recursion. Instead of walking one subtree, walk two nodes at once: the candidate left twin and right twin. Each recursive call asks whether those two positions are mirrors of each other.

## Brute Force Approach

Serialize the left subtree in a mirrored order (swap left/right when collecting) and the right subtree in normal order, then compare the two lists. That works but allocates extra arrays and still visits every node.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Compare the two children of the root as a pair. Two nodes mirror each other when both are missing, or both exist with the same value and (left.left mirrors right.right) and (left.right mirrors right.left). Recurse on those crossed pairs. An empty root is symmetric.

## Why It Works

Symmetry is a local pairing invariant: if every opposite pair matches, the whole tree matches. Crossing the children is what encodes reflection. Short-circuiting when a value differs or when one side is null avoids extra work without missing a mismatch deeper down.

## Walkthrough

Tree 8, left child 3 (children 1 and 6), right child 3 (children 6 and 1). Start with pair (3, 3): values equal. Next pairs are (1, 1) from 3.left vs 3.right, and (6, 6) from 3.right vs 3.left. All four leaves are null-vs-null. Return true. If the right inner 6 were 9, the pair (6, 9) fails immediately.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Iterative: push the root's two children onto a queue as a pair and keep dequeuing pairs, enqueueing (left.left, right.right) and (left.right, right.left). Same O(n) time, O(n) space for a wide level.

## Edge Cases

- Empty tree is symmetric
- Single node is symmetric
- Same values but crossed vs uncrossed children (1,2,2,null,3,null,3 is not symmetric)
- Left subtree deeper than the right

## Common Mistakes

- Comparing left.left with right.left instead of crossing
- Treating equal level-order lists as proof of symmetry
- Returning true when one node is null and the other is not

## Interview Takeaway

Mirror checks walk two nodes with crossed children, not one node with swapped pointers in place.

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
