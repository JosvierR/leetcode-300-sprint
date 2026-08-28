# 052. Maximum Average Subarray I

LeetCode: https://leetcode.com/problems/maximum-average-subarray-i/

Difficulty: Easy

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Among every contiguous block of exactly k numbers, return the one with the largest average. The average is the block sum divided by k, so maximizing the sum is enough.

## Pattern Recognition

Fixed window of length k. Valid is simply 'the window currently covers k elements' — there is no extra predicate. nums[index] enters and nums[index - k] leaves; the running sum is updated by that pair. Track the maximum sum, then divide once at the end.

## Brute Force Approach

For each start, add the next k values from scratch and divide by k.

### Complexity

Time: O(n k)

Space: O(1)

## Optimal Approach

Sum the first k entries. Then for each later index, add the incoming value and subtract the value that just slid out of the left edge. Keep the largest sum seen. Return that sum divided by k as a float.

## Why It Works

Every k-length average is proportional to its sum, so comparisons on sums never rank two windows differently than comparisons on averages. The sliding update reuses k-1 shared terms instead of rescoring the overlap.

## Walkthrough

nums = [3, -1, 8, 2, -4], k = 3. First window [3, -1, 8] enters as a block, sum = 10, best = 10. 2 enters and 3 leaves: sum = 10 + 2 - 3 = 9. -4 enters and -1 leaves: sum = 9 + (-4) - (-1) = 6. best stays 10. Average = 10 / 3.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- k equals n: one window, the average of the whole array.
- Negative numbers: a smaller-magnitude negative sum can still be the best.
- k = 1: the answer is the maximum element as a float.

## Common Mistakes

- Dividing on every step with integer division.
- Comparing averages with a running float and accumulating rounding error; compare sums instead.
- Off-by-one when subtracting nums[index - k], especially if the first window was not seeded with sum(nums[:k]).

## Interview Takeaway

Fixed-length average is a running sum: enter right, leave left, maximize the sum, divide once.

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
