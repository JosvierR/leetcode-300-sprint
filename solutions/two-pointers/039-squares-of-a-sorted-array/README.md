# 039. Squares of a Sorted Array

LeetCode: https://leetcode.com/problems/squares-of-a-sorted-array/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

You are given a nondecreasing array that may contain negatives. Return a new array of the squares of those values, also sorted nondecreasing. Squaring folds the negative half onto the positive half, so a naive square-then-sort works but wastes the existing order.

## Pattern Recognition

After squaring, the largest values come from the ends: the most negative number or the most positive. Two pointers on the original ends, filling the result from the back, always write the larger square next. This is merging two sorted streams (the squared descending negatives and the squared ascending positives) without splitting the array.

## Brute Force Approach

Square every element into a new list and call sort. Simple, O(n log n), and fine if n is tiny. The point of the problem is to beat the sort.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Allocate result of length n. left = 0, right = n-1, write = n-1. Compare nums[left]^2 and nums[right]^2. Place the larger at result[write], then move the pointer that produced it inward and decrement write. Continue until left passes right. The leftover middle element, if any, is the smallest square and lands at result[0].

## Why It Works

For a sorted input, |nums[i]| decreases as i moves from 0 toward the first nonnegative, then increases toward n-1. Therefore the unprocessed remaining maximum absolute value is always at one of the two ends. Writing maxima from the back produces a sorted result in one pass.

## Walkthrough

nums = [-7, -3, 1, 2, 8]. left=-7, right=8, squares 49 vs 64, write 64 at index 4, right moves to 2. 49 vs 4, write 49 at index 3, left moves to -3. 9 vs 4, write 9 at index 2, left moves to 1. 1 vs 4, write 4 at index 1, right moves to 1. left == right, write 1 at index 0. Result [1, 4, 9, 49, 64].

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- All nonnegative: the result is just the squares in the same order, filled from the right end still works
- All negative: squares come out reversed relative to the input
- A single zero, or zeros in the middle
- One element

## Common Mistakes

- Filling the result from the front, which would need the smallest square first and is harder to pick
- Using left < right and forgetting the last middle element
- Comparing the raw values instead of the squares, which treats -7 as smaller than 2 in the wrong direction
- Mutating nums in place when the signature asks for a new list

## Interview Takeaway

Squares of a sorted array are largest at the ends; merge from the outside in and write the result backward.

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
