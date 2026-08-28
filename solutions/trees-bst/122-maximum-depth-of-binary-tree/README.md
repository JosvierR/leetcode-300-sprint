# 122. Maximum Depth of Binary Tree

LeetCode: https://leetcode.com/problems/maximum-depth-of-binary-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

The depth of a tree is the longest root-to-leaf path, counting nodes. An empty tree has depth 0; a leaf has depth 1.

## Pattern Recognition

Bottom-up DFS. The recursive call returns a single number: the height of that subtree. There is no global variable. Combine the two child heights with `1 + max(...)`.

## Brute Force Approach

Walk every root-to-leaf path while tracking the current length, and keep a running maximum. That still visits each node once if you DFS, but you mix path state with a global answer. The height-return version is the same work with a cleaner contract: children report heights, the parent only adds one.

### Complexity

Time: O(n)

Space: O(h)

## Optimal Approach

Null returns 0. A node returns one more than the taller child. That returned integer is the answer for the subtree rooted here; the original call on the real root is the tree's max depth. Nothing is written to a nonlocal accumulator.

## Why It Works

Height is defined recursively: height(node) = 1 + max(height(left), height(right)). The invariant is that each call's return is exactly that definition for its argument. Because the function is a pure fold over the tree, a global max would be redundant unless you were answering a different question (like diameter).

## Walkthrough

Tree: 7, left 4 (left 2), right 9. Call on 2: both children None, returns 1. Call on 4: max(1, 0)+1 = 2. Call on 9: returns 1. Call on 7: max(2, 1)+1 = 3. Each stack frame only consumed the integers its children returned.

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Level-order BFS: increment a counter once per level until the queue is empty. Time O(n), space O(width).

## Edge Cases

- Empty tree: 0
- Single node: 1
- Skewed chain of n nodes: depth n, recursion depth n
- Perfect tree: depth is floor(log2(n))+1

## Common Mistakes

- Returning 1 for None (off-by-one that inflates every path)
- Using + instead of max, which sums both branches instead of taking the longer one
- Confusing depth-in-edges with depth-in-nodes; this problem counts nodes

## Interview Takeaway

Max depth is the textbook 'return height' recursion: the call's return is the answer for that subtree, and there is no global.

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
