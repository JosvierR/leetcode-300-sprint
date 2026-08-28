# 127. Lowest Common Ancestor of a Binary Search Tree

LeetCode: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

In a BST, the lowest common ancestor of p and q is the deepest node that still sits on both search paths. It is the first node where p and q are not both strictly left or both strictly right.

## Pattern Recognition

BST search-path walk from the root, using values only. No parent pointers, no extra recursion stack beyond a loop. There is no 'return from a recursive call' here: you move `current` down until the split (or until you land on p or q). The node you stop on is the answer.

## Brute Force Approach

Ignore the BST and solve general-tree LCA: DFS to record the path to p and the path to q, then take the last shared node. Correct on any binary tree, but extra memory and extra work. The BST order lets you decide the next step from three numbers.

### Complexity

Time: O(n)

Space: O(h)

## Optimal Approach

Start at the root. If both targets are smaller, the LCA is in the left subtree. If both are larger, go right. Otherwise the paths split here, or one target equals `current`: this node is the LCA (a node is allowed to be an ancestor of itself). Walk, do not recurse, unless you prefer a recursive one-liner with the same branches.

## Why It Works

BST inorder is sorted. All values in the left subtree are < current, all in the right are > current. If p and q lie on different sides (or one equals current), no deeper node can sit on both paths. If they lie on the same side, current is a common ancestor but not the lowest, so you must descend.

## Walkthrough

BST: 6, left 2 (left 0, right 4), right 9. p=0, q=4. Both < 6, walk left to 2. 0 < 2 < 4, neither both-left nor both-right, stop at 2. p=2, q=9: 2 < 6 < 9, stop immediately at 6. Each step only compared values; nothing was returned from a child call because the walk is iterative.

## Complexity

Time: O(h)

Space: O(1)

## Alternative Approaches

Recursive: `return self.lowestCommonAncestor(root.left, p, q)` when both are smaller, similarly for right, else `return root`. Same O(h) time, O(h) stack.

## Edge Cases

- p is an ancestor of q: answer is p
- p and q are the two children of the root: answer is the root
- p and q are the min and max in the tree: answer is the root
- Skewed BST: walk can be O(n)

## Common Mistakes

- Using the general-tree LCA that looks at left/right presence instead of values
- Stopping only when current equals p or q, missing the split-at-internal-node case (actually the else branch covers split too; the bug is requiring current in {p,q})
- Assuming p.val < q.val and writing a one-sided comparison without covering both orders
- Recursing into both children as if it were an unsorted tree

## Interview Takeaway

BST LCA is a walk from the root: descend while both values sit on one side; the split node is the answer. No subtree return value, no global.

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
