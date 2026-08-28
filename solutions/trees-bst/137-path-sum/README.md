# 137. Path Sum

LeetCode: https://leetcode.com/problems/path-sum/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Ask whether any root-to-leaf path adds up to a given target. A leaf is a node with no children; stopping at an internal node whose running sum already matches is not enough.

## Pattern Recognition

DFS with a shrinking remainder. Each call subtracts the current value and asks the children for the rest. The leaf is the only place the remainder is tested for zero.

## Brute Force Approach

Enumerate every root-to-leaf path into a list, sum each path, and look for the target. Correct but copies full paths you do not need if the answer is only yes or no.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

If the node is missing, there is no path. Otherwise subtract its value. If it is a leaf, succeed only when the remainder is zero. Otherwise succeed if either child subtree has a completing path. Negative values are allowed, so you cannot prune when the remainder goes below zero.

## Why It Works

The remainder is the unique amount still needed on the current path. At a leaf the path is complete, so the remainder must be exactly zero. Internal nodes pass the same remainder question to children; OR combines the independent branches.

## Walkthrough

Tree 7 with left 4 (children 2 and 5) and right 9 (right child 1). Target 16. At 7 remainder 9. Left: 4 leaves remainder 5; leaf 2 fails (3 left); leaf 5 hits 0 and returns true. The right branch 7-9-1 is 17 and is never required once the left leaf succeeds.

## Complexity

Time: O(n)

Space: O(h)

## Edge Cases

- Empty tree is false even if target is 0
- Single node equal or not equal to the target
- Negative node values so the sum can move away from the target then come back
- Internal node whose path sum already equals the target but is not a leaf

## Common Mistakes

- Returning true at an internal node when remaining hits 0
- Treating a node with one child as a leaf
- Pruning when remaining is negative even though values can be negative

## Interview Takeaway

Only a leaf may accept a remainder of zero; one child still means the path continues.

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
