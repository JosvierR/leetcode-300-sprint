# 138. Path Sum II

LeetCode: https://leetcode.com/problems/path-sum-ii/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Collect every root-to-leaf path whose values add to the target, not just whether one exists. Each answer is the sequence of node values from the root down to that leaf.

## Pattern Recognition

Backtracking DFS. One shared path list records the current spine. When a leaf hits the target, copy the list into the answer. Pop on the way up so sibling branches see a clean prefix.

## Brute Force Approach

Build all root-to-leaf paths first, then filter by sum. Same asymptotic visits, but you store failing paths you could have discarded at the leaf.

### Complexity

Time: O(n^2)

Space: O(n^2)

## Optimal Approach

DFS with a mutable path and a remaining sum. Append the node, subtract, and if it is a leaf with remaining 0, append path.copy() to the result. Recurse into children otherwise. Always pop after exploring so the list stays aligned with the call stack.

## Why It Works

The live path is the invariant prefix of the current root-to-node walk. Copying at a successful leaf freezes that snapshot; without copy, later pops mutate answers already stored. Pop restores the prefix for the next sibling. Remaining tracks the sum without rescanning the list.

## Walkthrough

Tree 6 with left 4 (children 2 and 5) and right 8 (right child 1). Target 15. Path starts []. Visit 6 then 4 then 2: path [6,4,2] remainder -1, discard, pop 2. Visit 5: [6,4,5] remainder 0 at a leaf, copy [6,4,5], pop 5 then 4. Visit 8 then 1: [6,8,1] remainder 0, copy. Result [[6,4,5],[6,8,1]].

## Complexity

Time: O(n^2)

Space: O(n)

## Alternative Approaches

Pass a new list into each recursive call (path + [node.val]). Simpler but allocates a new list per node, same worst-case cost when many paths succeed.

## Edge Cases

- No completing path yields an empty list, not None
- Multiple leaves can share a prefix
- Single-node tree that matches or misses the target
- Negative values, so a path may overshoot then recover

## Common Mistakes

- Appending the path object itself instead of path.copy(), so later pops corrupt stored answers
- Forgetting to pop, which leaks values into sibling paths
- Recording a matching sum at a non-leaf

## Interview Takeaway

Backtracking needs a copy of the path at the moment of success; the live list is only a scratch buffer.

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
