# 147. Range Sum of BST

LeetCode: https://leetcode.com/problems/range-sum-of-bst/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Sum every node value that sits inside the closed interval [low, high] in a BST. Nodes outside the interval should be skipped, and whole subtrees can be ignored when the BST order proves they cannot contribute.

## Pattern Recognition

BST-pruned DFS. The key comparison tells you which child can still hold in-range values, so you do not walk the other child.

## Brute Force Approach

Visit every node and add val if low <= val <= high. Correct, but you explore subtrees that the BST invariant already rules out.

### Complexity

Time: O(n)

Space: O(h)

## Optimal Approach

Null returns 0. If the node is below low, nothing in its left subtree can be in range, so recurse only right. If it is above high, recurse only left. Otherwise add the node and recurse both sides. Inclusive bounds: a node equal to low or high is counted.

## Why It Works

All left descendants are strictly smaller and all right descendants strictly larger. Once a node is too small, the entire left branch is smaller still; once too large, the entire right branch is larger still. That is the prune. When the node is inside, both branches might still contain in-range keys.

## Walkthrough

BST 12 / 6 18 / 4 8 null 22, low=8, high=18. 12 is in range, add 12. Left 6 is below 8, so skip 4 and only visit 8, add 8. Right 18 is in range, add 18, then 22 is above 18 so stop. Sum 12+8+18=38.

## Complexity

Time: O(n)

Space: O(h)

## Edge Cases

- low and high equal, so at most one node counts
- Entire tree inside the range (must visit all)
- Entire tree below low or above high (walk a spine only)
- Empty tree sums to 0

## Common Mistakes

- Using exclusive bounds and dropping nodes equal to low or high
- Always recursing both children, missing the point of a BST
- Pruning the wrong child (going left when val < low)

## Interview Takeaway

Range sum on a BST prunes: too small means only the right child can help, too large means only the left.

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
