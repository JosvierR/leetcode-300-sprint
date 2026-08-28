# 100. Guess Number Higher or Lower

LeetCode: https://leetcode.com/problems/guess-number-higher-or-lower/

Difficulty: Easy

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

A number from 1 through n has been picked. You query a black-box API `guess(mid)` that returns -1 if mid is higher than the pick, 1 if mid is lower, and 0 if mid is the pick. Recover the pick using as few queries as possible. Do not implement `guess`; the platform provides it.

## Pattern Recognition

Closed-interval binary search on the value range [1, n]. Predicate is the API's three-way answer, which is monotonic because the hidden number is a single point on a sorted line: all guesses below it return 1, all guesses above it return -1. Each call discards half of the remaining integers.

## Brute Force Approach

Call guess(1), guess(2), ... until you get 0. Up to n API calls.

### Complexity

Time: O(n) guesses

Space: O(1)

## Optimal Approach

Set lo, hi to the full range. Guess the midpoint. 0: done. Negative: the pick is smaller, hi = mid - 1. Positive: the pick is larger, lo = mid + 1. The API contract matches that sign convention (negative means your guess is too high).

## Why It Works

The hidden value partitions the integers into too-low / equal / too-high. That is the same information as comparing against a sorted array element, so the classic discard argument applies. The search space is the candidate values themselves, not indices into an array.

## Walkthrough

n = 20, hidden pick = 14. lo=1, hi=20, mid=10, guess(10) returns 1 (too low), lo=11. mid=15, guess(15) returns -1 (too high), hi=14. mid=12, guess(12) returns 1, lo=13. mid=13, guess(13) returns 1, lo=14. mid=14, guess(14) returns 0, done. Each step cut the interval roughly in half.

## Complexity

Time: O(log n) guesses

Space: O(1)

## Edge Cases

- Pick is 1 or n
- n == 1
- Pick is exactly the first midpoint

## Common Mistakes

- Flipping the meaning of -1 and 1 (the API says -1 when your guess is higher than the pick)
- Defining a local guess function that shadows the platform API
- Using an open interval and forgetting to test the last remaining value

## Interview Takeaway

Guess-higher-or-lower is binary search on the numeric range, driven by a three-way comparator you do not own.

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
