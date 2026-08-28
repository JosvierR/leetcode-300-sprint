# 055. Max Consecutive Ones III

LeetCode: https://leetcode.com/problems/max-consecutive-ones-iii/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

You are looking at a binary array. You may flip at most k zeros into ones. After those flips, return the longest run of ones you can create.

## Pattern Recognition

Longest window that contains at most k zeros (the flips). nums[right] enters; if it is 0, zeros increases. The window is invalid while zeros > k. Then nums[left] leaves, and if that value was a 0 the zero-count drops. Once zeros <= k again the window is valid and its width is a candidate. Ones enter and leave without changing the invalid test.

## Brute Force Approach

For every start, walk right counting zeros; stop when zeros exceed k and record how far you got.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Expand right. Count zeros in the live window. While that count exceeds k, advance left until a zero exits. The remaining slice can be flipped into all ones, so update best. Each index is visited at most twice.

## Why It Works

Flipping zeros inside a window is exactly spending k on those zeros. Extra zeros make the window illegal, and because we want the longest legal slice, we only move left far enough to drop the surplus. Ones are free: they never force a shrink.

## Walkthrough

nums = [1, 0, 1, 0, 1, 1, 0], k = 2. 1 enters, zeros=0, best=1. 0 enters, zeros=1, best=2. 1 enters, zeros=1, best=3. 0 enters, zeros=2, best=4. 1 enters, zeros=2, best=5. 1 enters, zeros=2, best=6. 0 enters, zeros=3 > 2: the leading 1 leaves (zeros still 3), then the first 0 leaves (zeros=2). Window [1,0,1,1,0] is valid, width 5. best stays 6. Answer 6.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

This is the same shape as 'longest repeating character replacement' with a binary alphabet, or as fruit-into-baskets with a budget on one specific value (zero) rather than on distinct keys.

## Edge Cases

- k = 0: longest already-consecutive ones (do not keep any zero in the window).
- k >= number of zeros: the whole array is valid.
- All zeros: answer is min(k, n).
- All ones: answer n, even if k is 0.

## Common Mistakes

- Counting ones and capping at k instead of counting zeros.
- Shrinking on every step instead of only while zeros > k, which throws away a still-valid window.
- Forgetting to decrement zeros when the leaving value is 0.

## Interview Takeaway

Longest ones with k flips is a window with at most k zeros: extra zeros enter, shrink until one leaves.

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
