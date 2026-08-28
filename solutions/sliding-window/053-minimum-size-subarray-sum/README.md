# 053. Minimum Size Subarray Sum

LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

All numbers are positive. Find the shortest contiguous slice whose sum is at least target. Return 0 if even the whole array cannot reach it.

## Pattern Recognition

Variable window on a positive array. nums[right] enters and is added to total. The window is valid while total >= target. Whenever it is valid, that width is a candidate, then nums[left] leaves (subtract and advance) to try a shorter slice. As soon as total drops below target the window is invalid, so you stop shrinking and wait for the next enter.

## Brute Force Approach

For every start, extend end until the running sum hits target (or the array ends) and record the length.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Expand right, adding each value. While the sum is still at least target, update best with the current width and peel the left value off. Because every value is positive, peeling left always decreases the sum, so the inner loop terminates and left never retreats. If best never changed, return 0.

## Why It Works

Positivity makes the sum monotone in the window size: growing right can only help, shrinking left can only hurt. Therefore the shortest slice ending at a given right is found by shrinking left until the sum just falls short. Every later right can resume from that left; going further left would only add extra positive mass you already know you do not need.

## Walkthrough

target = 8, nums = [1, 4, 4, 2, 5]. 1 enters, total=1. 4 enters, total=5. 4 enters, total=9 >= 8: width 3 is a candidate. Left 1 leaves, total=8, still valid, width 2. Left 4 leaves, total=4 < 8, stop. best=2. 2 enters, total=6. 5 enters, total=11 >= 8: width 3. Left 4 leaves, total=7 < 8, stop. best stays 2. Answer 2 (the slice [4, 4]).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Binary search on length plus a prefix-sum check is O(n log n) and does not require positivity of the two-pointer kind, but for strictly positive nums the sliding window is linear and simpler.

## Edge Cases

- No subarray reaches target: return 0, not a sentinel length.
- A single element already >= target: answer 1.
- The only covering slice is the entire array.
- target equals a prefix sum exactly: that prefix length is a candidate.

## Common Mistakes

- Using this shrink-while-valid loop on arrays that contain zeros or negatives; monotonicity dies.
- Updating best after shrinking one too far, so the recorded window no longer sums to target.
- Returning inf or n+1 instead of 0 when nothing works.

## Interview Takeaway

Positive-sum shortest window: grow right until valid, shrink left while the sum still holds.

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
