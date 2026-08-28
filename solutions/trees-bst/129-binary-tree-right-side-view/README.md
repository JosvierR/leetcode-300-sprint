# 129. Binary Tree Right Side View

LeetCode: https://leetcode.com/problems/binary-tree-right-side-view/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Stand to the right of the tree and list the first node you see on each depth, from top to bottom. If a right child is missing, a left child at that depth becomes visible.

## Pattern Recognition

Same BFS-by-level as level order, but keep only the last node processed in each level (left-to-right order makes the last one the rightmost). The view list is a global accumulation; there is no recursive return.

## Brute Force Approach

Compute full level-order lists and take `level[-1]` from each. Correct, extra lists. DFS from the right, recording the first visit at each depth, is another complete solution.

### Complexity

Time: O(n)

Space: O(w)

## Optimal Approach

BFS. For each level, iterate `index` from 0 to size-1. When `index == size-1`, that node is the rightmost on this depth; append it to `view`. Always enqueue left then right so order stays left-to-right. Empty tree yields [].

## Why It Works

The right-side view is exactly the last occupant of each BFS layer when children are queued left-to-right. A missing right child simply means some left descendant is last in that layer. You do not need coordinates or a camera model.

## Walkthrough

Tree: 4, left 2 (left 1, right 3), right 7. Level size 1: index 0 is last, view=[4], enqueue 2, 7. Size 2: index 0 is 2 (not last), index 1 is 7 (last), view=[4, 7], enqueue 1, 3. Size 2: index 1 is 3, view=[4, 7, 3]. If 7 had no children, the last level would still contribute 3 from the left subtree.

## Complexity

Time: O(n)

Space: O(w)

## Alternative Approaches

DFS visit right child first, append when `depth == len(view)` so the first time you reach a depth is the rightmost. Time O(n), stack O(h).

## Edge Cases

- Empty tree: []
- Right spine only: every node is visible
- Left spine only: every node is still visible (each is last on its level)
- A deep left leaf below a short right child: that leaf appears after the right child in the view

## Common Mistakes

- Always taking `node.right` and skipping left-only depths
- Enqueuing right before left and then still treating the last index as rightmost (inconsistent)
- DFS left-first without overwriting, which records the leftmost node per depth

## Interview Takeaway

Right side view is BFS last-in-level. Accumulate those values; do not confuse with 'follow right pointers only'.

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
