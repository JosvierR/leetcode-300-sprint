# 124. Balanced Binary Tree

LeetCode: https://leetcode.com/problems/balanced-binary-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

A tree is height-balanced when every node has left and right subtree heights differing by at most one. The whole tree fails if any single node is lopsided.

## Pattern Recognition

Post-order DFS with a sentinel. The recursive call normally RETURNS height, exactly like maxDepth. If this subtree (or a descendant) is unbalanced, it RETURNS -1 instead. That sentinel is a second channel packed into the same integer so you do not need a separate global boolean. Seeing -1 from a child means abort and propagate failure.

## Brute Force Approach

At each node, run a full maxDepth on left and right, check the difference, then recurse `isBalanced` on both children. Balanced trees still pay O(n) height work per node, which is O(n^2) in the worst case.

### Complexity

Time: O(n^2)

Space: O(h)

## Optimal Approach

One pass. Null returns 0. If either child returns -1, this node returns -1 immediately. If `|left_h - right_h| > 1`, return -1. Otherwise return the real height `1 + max(left_h, right_h)`. The public method only checks whether the root call returned -1. Height is the useful return; -1 is failure bubbling up, not a global.

## Why It Works

Balance is a local constraint at every node, but it depends on heights. Computing height already visits children, so the same stack frame can enforce the |L-R|<=1 rule. The sentinel lets a deep failure skip remaining work without a second data structure. A global `balanced = False` plus returning height is equivalent; the -1 trick just folds that flag into the return.

## Walkthrough

Unbalanced chain: 1 -> left 2 -> left 3. Call on 3: returns 1. Call on 2: left_h=1, right_h=0, difference 1, returns 2. Call on 1: left_h=2, right_h=0, difference 2, returns -1. Public method sees -1, False. Balanced tree 8 / 5 11: both children return 1, difference 0, root returns 2, not -1, True. Returns are heights or the sentinel; no extra accumulator.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Keep `self.ok = True` and a normal height function that sets `ok = False` when |L-R|>1. Same complexity; the sentinel version avoids extra mutable state.

## Edge Cases

- Empty tree: balanced, height 0
- Single node: balanced
- Complete tree of height 3: balanced
- Root with a left chain of length 2 and a missing right child: not balanced

## Common Mistakes

- Only comparing heights at the root, ignoring a deep unbalanced node
- Using 0 as the failure sentinel (collides with a real empty-tree height)
- Not propagating -1, so a bad left child is ignored after you still compute the right height and return a positive number

## Interview Takeaway

Balanced-tree checks RETURN height on success and -1 on failure; the sentinel is the 'global flag' compressed into the return.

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
