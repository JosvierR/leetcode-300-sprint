# 234. Arithmetic Slices

LeetCode: https://leetcode.com/problems/arithmetic-slices/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

An arithmetic slice is a contiguous subarray of length at least 3 whose consecutive differences are all equal. Count how many such subarrays the array contains.

## Pattern Recognition

Run-length DP on equal adjacent differences. Once a difference repeats, every new element extends every still-open arithmetic slice ending at i-1 and also opens one new slice of length 3.

## Brute Force Approach

For every pair (i, j) with j-i+1 >= 3, scan the range and test a constant difference. O(n^2) ranges times O(n) scans, or O(n^2) if you grow j from i while the difference holds.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

State: run = number of arithmetic slices that end at the current index (also the extra length of the current equal-diff streak beyond 2). Transition: if nums[i] - nums[i-1] equals nums[i-1] - nums[i-2], then run += 1 and those 'run' slices all end at i; add run to the answer. Else the streak dies and run = 0. Base: run = 0 before index 2; slices need three elements. Traversal: i from 2 to n-1, left to right. Space: two integers (run and total).

## Why It Works

Suppose the last k+1 elements share one difference, with k >= 2. The new element can close slices of length 3, 4, ..., k+1 that all end here: exactly k-1 new slices, which is what incrementing the previous ending-count by 1 produces. A changed difference cannot extend any of those slices, so the ending-count resets rather than carrying over.

## Walkthrough

nums = [4, 6, 8, 10, 11, 12]. i=2 (8): diffs 2==2, run=1, total=1  -> [4,6,8]. i=3 (10): 2==2, run=2, total=3 -> add [6,8,10] and [4,6,8,10]. i=4 (11): 1!=2, run=0. i=5 (12): 1==1, run=1, total=4 -> [10,11,12]. Return 4.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Explicit dp[i] = dp[i-1]+1 on a matching difference, 0 otherwise, then sum(dp). Same O(n) with an array.

## Edge Cases

- Length < 3 returns 0
- Strictly arithmetic whole array: count is (n-1)(n-2)/2
- Negative differences and zeros (a constant array is arithmetic)

## Common Mistakes

- Requiring length > 3, or counting only maximal slices
- Resetting run to 1 instead of 0 on a break (the new pair is only length 2)
- Comparing to a global first difference instead of the local pair (i-1, i-2)

## Interview Takeaway

Arithmetic slices: a matching difference adds one more ending-at-i slice than yesterday, and a break resets the run.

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
