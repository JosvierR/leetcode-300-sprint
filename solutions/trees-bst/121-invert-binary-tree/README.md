# 121. Invert Binary Tree

LeetCode: https://leetcode.com/problems/invert-binary-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Swap every node's left and right children so the whole tree is mirrored. The shape is the same, just flipped left-to-right at every level.

## Pattern Recognition

Post-order or pre-order DFS on a binary tree. Each call handles one node: exchange its two child pointers, then ask the same question of whatever now sits on the left and right. Nothing is accumulated globally; the recursive calls exist only to visit every node. The return value is the (same) root so the public API can hand back the inverted tree.

## Brute Force Approach

Build a brand-new tree. For each original node, allocate a copy whose left child is a clone of the original right subtree and whose right child is a clone of the original left. That also works, but it uses extra node allocations and is unnecessary when the problem allows mutating the input.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

If the node is missing, return None. Otherwise swap `left` and `right`, recurse on both children (already swapped), and return this node. Swapping before the recursive calls is equivalent to swapping after them; either order mirrors the whole subtree. Each recursive call returns the root of the inverted subtree so a caller that wanted to re-link children could use the return; with in-place swaps we mainly return `root` for the top-level signature.

## Why It Works

A mirror is defined independently at every node: the left subtree of the result must be the mirror of the original right, and vice versa. After exchanging the two pointers, the problem on each child is identical and smaller. There is no global best-so-far: the answer is fully determined by returning (and mutating) each subtree.

## Walkthrough

Tree: 5, left 3 (left child 1), right 8. Call on 5 swaps 3 and 8, then recurses. Call on 8 finds two empty children and returns 8. Call on 3 swaps 1 with None, so 1 hangs off the right of 3, then both child calls hit None. Returning up, the tree is 5, left 8, right 3 (right child 1). Each call returned the node it inverted; nothing else was stored outside the stack.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

BFS: enqueue the root, swap children of each dequeued node, and enqueue those children. Same O(n) work, O(width) extra memory instead of O(height).

## Edge Cases

- Empty tree: return None
- Single node: swap two Nones, return the node
- Left-only chain: becomes a right-only chain
- Already-symmetric shape still has every child pair swapped

## Common Mistakes

- Swapping children but forgetting to recurse, so only the root is mirrored
- Recursing on the original left after it was already overwritten without saving a pointer
- Returning None at the root instead of the mutated root

## Interview Takeaway

Inverting a tree is a local swap plus two identical recursive calls; the return is the inverted subtree root, not a global score.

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
