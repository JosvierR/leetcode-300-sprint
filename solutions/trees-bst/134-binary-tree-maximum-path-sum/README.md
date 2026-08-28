# 134. Binary Tree Maximum Path Sum

LeetCode: https://leetcode.com/problems/binary-tree-maximum-path-sum/

Difficulty: Hard

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

A path in this problem is any non-empty chain of connected nodes (no branching). Values may be negative. Find the path whose values sum to the largest possible number. It can start and end anywhere; it does not have to include the root.

## Pattern Recognition

Hard tree DP, same split as diameter. The recursive call RETURNS the best gain you can still offer a parent: this node's value plus at most one child (the better one), and only if that child gain is positive (`max(0, child)`). A GLOBAL `best` tracks the best path that BENDS here, using both children plus the node. Returning both children to the parent would create a fork, which is not a path.

## Brute Force Approach

Enumerate every pair of nodes, find the unique path between them, and sum it. That is exponential or at best quadratic with extra LCA work. Negatives make 'skip a subtree' decisions that brute pairs still have to recompute.

### Complexity

Time: O(n^2)

Space: O(h)

## Optimal Approach

Post-order `max_gain(node)`. Null contributes 0. Recurse first. Clamp each child return with `max(0, ...)` so a negative child is treated as 'do not extend that way'. Candidate path through this node as the high point: `left_gain + right_gain + node.val` (either gain may be 0). Update `best`. Return to the parent only `node.val + max(left_gain, right_gain)` — one side, never both. The public answer is `best`, not the height-style return at the root. If every number is negative, `best` still sees each node alone because both gains can be 0.

## Why It Works

Any path has a unique highest node. At that node you may take left extension, right extension, both, or neither, but from the parent's perspective you are only allowed to continue one chain. That is why the return (upward gain) drops a child and why the global (bend) may keep both. Clamping at 0 is 'optional edge': including a negative child cannot help a simple path sum.

## Walkthrough

Tree: 9, left -2 (left 3), right 4 (left 1, right -3). max_gain(3): both children 0, best=3, return 3. max_gain(-2): left_gain=max(0,3)=3, right=0, best=max(3, 3-2+0)=3, return -2+3=1. max_gain(1): best stays at least 1, return 1. max_gain(-3): best at least -3, return -3. max_gain(4): left_gain=1, right_gain=max(0,-3)=0, bend=1+0+4=5, return 4+1=5. max_gain(9): left_gain=max(0,1)=1, right_gain=5, bend=1+5+9=15, return 9+5=14. Answer is the global 15, not the returned 14. The return dropped the weaker side so a parent could continue a single path; the global kept both sides at 9.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Return a pair `(upward_gain, best_in_subtree)` and drop `nonlocal`. Same recurrence, slightly heavier unpacking.

## Edge Cases

- Single node, possibly negative: that value
- All negative: the largest (least negative) node, not 0
- Linear chain: same as maximum subarray on the chain
- High-gain left and right of the root: the bend at the root uses both
- Child with huge negative: clamp to 0 so it is not taken upward

## Common Mistakes

- Returning left_gain + right_gain + node.val to the parent (forks the path; this is the main bug)
- Forgetting max(0, child) and being forced to take a harmful child
- Initializing best to 0, which is wrong when all nodes are negative
- Using the root's returned gain as the answer instead of the global bend tracker
- Allowing a path to skip the current node but still use both subtrees

## Interview Takeaway

Hard: max path sum RETURNS a one-sided upward gain; GLOBAL is left+right+val at the bend. Never put both children in the returned gain.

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
