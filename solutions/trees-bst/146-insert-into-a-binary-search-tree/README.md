# 146. Insert into a Binary Search Tree

LeetCode: https://leetcode.com/problems/insert-into-a-binary-search-tree/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Insert a new value into a BST as a leaf in the unique place that preserves search order, and return the root. The value is guaranteed not to already exist.

## Pattern Recognition

BST search that bottoms out at null, then hangs a new node there. Recursion returns the (possibly new) child so the parent can attach it.

## Brute Force Approach

Collect all values, add the new one, sort, and rebuild. Wasteful; a single walk already finds the insertion hole.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

If the current node is null, create TreeNode(val). If val is smaller, set left to the result of inserting on the left; otherwise insert on the right. Return the current node so the chain of assignments rewrites only the one null child.

## Why It Works

In a BST the insertion site is unique: keep going left or right until you fall off the tree. That null is the only place the new key can sit without violating order. Returning the node lets the parent splice a newly created leaf without searching for the parent separately.

## Walkthrough

BST 8 / 3 10 / 1 6, insert 7. 7 < 8 go left to 3; 7 > 3 go right to 6; 7 > 6 go right, hit null, create 7. 6.right becomes 7. Root 8 is unchanged and returned all the way up.

## Complexity

Time: O(h)

Space: O(h)

## Alternative Approaches

Iterative: keep a parent pointer while walking; when you would step to null, attach the new node to that parent. O(1) extra space.

## Edge Cases

- Empty tree: the new node is the root
- Insert as the new minimum (always left)
- Insert as the new maximum (always right)
- Right-skewed tree, O(n) height

## Common Mistakes

- Creating the node but not assigning it to parent.left/right
- Treating equal values as a left insert when the problem forbids duplicates
- Rebalancing (AVL/rotations) when the prompt only asks for a valid BST

## Interview Takeaway

Insert walks until null and returns the new leaf so exactly one parent pointer is updated.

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
