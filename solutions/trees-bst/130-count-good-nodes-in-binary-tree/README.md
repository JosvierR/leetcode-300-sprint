# 130. Count Good Nodes in Binary Tree

LeetCode: https://leetcode.com/problems/count-good-nodes-in-binary-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

A node is 'good' when no value on the path from the root down to that node is strictly larger than it. Count how many nodes satisfy that. The root is always good.

## Pattern Recognition

DFS with a running max passed DOWN as a parameter, and a count returned UP. The recursive call RETURNS the number of good nodes in that subtree (under the path max it received). The running max is not a global; each path has its own. You could instead increment a nonlocal counter; the return-sum version makes the split explicit.

## Brute Force Approach

For every node, walk back toward the root (or store parent pointers) and scan the path for a larger value. That repeats path prefixes and can be O(n^2). Passing the max downward reuses the prefix in O(1).

### Complexity

Time: O(n^2)

Space: O(h)

## Optimal Approach

dfs(node, path_max): if node is None, return 0. If `node.val >= path_max`, this node contributes 1, else 0. Recurse left and right with `next_max = max(path_max, node.val)`. Return the local 0/1 plus both child returns. Start with `dfs(root, root.val)` so the root always counts. Child calls return subtree counts; they do not write a shared total unless you choose a global instead.

## Why It Works

Goodness depends only on the maximum above you, not on siblings. That maximum is a prefix property, so it can be threaded down the call stack. Subtree counts add because every node belongs to exactly one subtree of the current node. Equality counts as good (`>=`), so a plateau along the path still qualifies.

## Walkthrough

Tree: 3, left 1 (left 4), right 5 (left 0, right 2). Start dfs(3, 3): 3>=3, good=1, next_max=3. Left dfs(1, 3): 1>=3 is false, good=0, next_max still 3. dfs(4, 3): 4>=3, good=1, children 0. Left subtree returns 0+1+0=1. Right dfs(5, 3): 5>=3, next_max=5. dfs(0,5) and dfs(2,5) both 0. Right subtree returns 1. Root returns 1+1+1=3 (nodes 3, 4, 5). Returns are counts; the running max only travels downward as an argument.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Same DFS with `nonlocal total` incremented when the node is good, helper returns None. Identical complexity.

## Edge Cases

- Single node: 1
- Strictly decreasing path: only the root is good
- Strictly increasing path: every node is good
- Negatives: compare with the actual max, do not assume 0
- Duplicates on the path: still good because of >=

## Common Mistakes

- Using > instead of >= and dropping nodes equal to the prefix max
- Passing a global max instead of a per-path max, so a large left value poisons the right branch
- Forgetting to update path_max when the current node is larger
- Returning only the local 0/1 and dropping child counts

## Interview Takeaway

Good nodes: running max goes down as a parameter; the good-count comes up as the return (or a separate global increment). Do not share one max across sibling paths.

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
