# 144. Convert Sorted Array to Binary Search Tree

LeetCode: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

The input is a strictly increasing array, which is the inorder sequence of some BST. Build a height-balanced BST from it: for every node, the left and right subtree heights differ by at most one.

## Pattern Recognition

Divide and conquer on an inorder range. The middle element of a slice becomes the root of that subtree so each side gets about half the remaining keys.

## Brute Force Approach

Insert values one by one into an empty BST in array order. That produces a right spine, height n, which is a valid BST but not balanced.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

On range [lo, hi], pick mid = (lo + hi) // 2 as the root, recurse on [lo, mid-1] for the left child and [mid+1, hi] for the right. Empty ranges (lo > hi) are null. Using the closed interval keeps indices honest without extra slices.

## Why It Works

Inorder of a BST is sorted, so any element can be the root of a slice as long as left keys are smaller and right keys are larger. Choosing the midpoint equalizes the two sides, which is exactly the balanced-height condition. The recursion tree has log n depth because each call halves the range.

## Walkthrough

nums = [-8, -2, 0, 5, 9]. Full range mid is 0, root=0. Left [-8, -2] mid=-2, with left child -8. Right [5, 9] mid=5, with right child 9. Heights of 0's children are both 2, so the tree is balanced.

## Complexity

Time: O(n)

Space: O(log n)

## Alternative Approaches

Pick mid = (lo + hi + 1) // 2 to bias the extra node to the left when the length is even. Still balanced. Either convention is accepted.

## Edge Cases

- Empty array returns None
- Single element
- Even length: left and right sizes differ by one, still balanced
- Already-sorted input must not become a linked list

## Common Mistakes

- Inserting left-to-right and expecting balance
- Using lo + (hi - lo + 1) // 2 inconsistently without matching the empty-range test
- Slicing the array each call, which makes time O(n log n) extra copies

## Interview Takeaway

A sorted array is an inorder dump: put the midpoint at the root of each slice to get a balanced BST in linear time.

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
