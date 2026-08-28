# 123. Diameter of Binary Tree

LeetCode: https://leetcode.com/problems/diameter-of-binary-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

The diameter is the number of edges on the longest path between any two nodes. That path does not have to pass through the root; it bends at whatever node has the tallest left plus tallest right.

## Pattern Recognition

Single post-order DFS with two different jobs. The recursive call RETURNS the height of this subtree (same contract as maxDepth). A NONLOCAL/global tracks the best `left_h + right_h` seen at any node. You cannot return the diameter from the helper, because the parent needs height, not diameter.

## Brute Force Approach

For every node, compute left height and right height with separate recursive scans, add them, and take the max over all nodes. Each height scan can walk O(n) nodes, so this is O(n^2) on a skewed tree.

### Complexity

Time: O(n^2)

Space: O(h)

## Optimal Approach

One DFS. At node u, first get `left_h` and `right_h` from the two child calls (those returns are heights). The longest path that bends at u has `left_h + right_h` edges; update `diameter`. Then return `1 + max(left_h, right_h)` so the parent can treat u as one edge plus the taller side. After the walk, `diameter` is the answer; the height returned at the root is discarded.

## Why It Works

Any path has a unique highest node (the bend). For that node the path length in edges is exactly left height plus right height, using the 'null height = 0, leaf height = 1' convention. Computing height bottom-up already has both numbers in hand, so the extra global is a constant-time max. Returning both height and diameter as a pair also works; the global is just a lighter way to stash the second value.

## Walkthrough

Tree: 4, left 2 (left 1, right 3), right 6. height(1)=1, height(3)=1. At 2: left_h+right_h = 2, diameter becomes 2, return 2. height(6)=1. At 4: left_h+right_h = 2+1 = 3, diameter becomes 3, return 3. The helper's return at 4 is the tree height; the answer is the global 3 (path 1-2-4-6 or 3-2-4-6).

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Return a `(height, diameter)` pair from each call and drop the nonlocal. Same linear pass, slightly more packing.

## Edge Cases

- Single node: diameter 0
- Two nodes: diameter 1
- Straight line: diameter is n-1, equal to height-1
- Longest path entirely in a left subtree, not through the root

## Common Mistakes

- Returning the height from the public method instead of the global diameter
- Updating diameter with 1+left+right (that counts nodes, this problem wants edges)
- Recomputing child heights with extra recursive calls, sliding back to O(n^2)
- Forgetting nonlocal so the inner function writes a local name and the outer diameter stays 0

## Interview Takeaway

Diameter helper RETURNS height; the path length left_h + right_h is GLOBAL. Mixing those two numbers is the classic tree-DP split.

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
