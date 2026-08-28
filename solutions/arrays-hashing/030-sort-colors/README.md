# 030. Sort Colors

LeetCode: https://leetcode.com/problems/sort-colors/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

The array contains only 0, 1, and 2. Sort it in place so all 0s come first, then 1s, then 2s. A full comparison sort works but ignores the tiny alphabet. One linear pass with a constant number of pointers is the expected answer.

## Pattern Recognition

Dutch national flag, three pointers. The array is partitioned into 0s | 1s | unexplored | 2s. low is the first slot that is not yet known to be a 0, mid walks the unexplored region, high is the last slot that is not yet known to be a 2.

## Brute Force Approach

Count zeros, ones, and twos in one pass, then overwrite the array in a second pass. That is counting sort, linear and simple, but two passes. Python's sort is n log n and hides the ternary structure.

### Complexity

Time: O(n log n)

Space: O(1)

## Optimal Approach

low = 0, mid = 0, high = n-1. While mid <= high: if nums[mid] is 0, swap with nums[low] and increment both low and mid; if it is 1, just increment mid; if it is 2, swap with nums[high] and decrement high without incrementing mid, because the value that arrived from the right is still unexplored.

## Why It Works

Invariant: nums[0:low] are 0s, nums[low:mid] are 1s, nums[high+1:] are 2s, and nums[mid:high+1] is unknown. A 0 at mid belongs at low; swapping with low grows the 0-block, and the value that was at low was a 1 (or still mid itself at the start), so mid may advance. A 1 already sits in the middle block, so mid advances. A 2 belongs at high; after the swap, nums[mid] is a stranger from the 2-side, so mid stays. The unknown window shrinks every iteration, so the loop ends with a complete partition.

## Walkthrough

nums = [1, 2, 0, 1, 2, 0, 1], low=0, mid=0, high=6. mid sees 1 -> mid=1. Sees 2, swap with high: [1, 1, 0, 1, 2, 0, 2], high=5. mid still 1, now a 1 -> mid=2. Sees 0, swap with low: [0, 1, 1, 1, 2, 0, 2], low=1, mid=3. Sees 1 -> mid=4. Sees 2, swap with high: [0, 1, 1, 1, 0, 2, 2], high=4. mid sees 0, swap with low: [0, 0, 1, 1, 1, 2, 2], low=2, mid=5. mid > high, stop.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Two-pass counting sort is acceptable if one-pass is not required. Two separate partitions (gather 0s, then gather 1s) is also linear but touches the array more.

## Edge Cases

- Already sorted, including all zeros or all twos
- No 1s, only 0s and 2s
- No 0s, or no 2s
- Single element
- Alternating 0 and 2, which exercises the 'do not advance mid on a 2-swap' rule

## Common Mistakes

- Incrementing mid after swapping a 2, which skips the value that just arrived from high
- Using mid < high instead of mid <= high and leaving the last unknown cell
- Swapping 0 with low but forgetting to increment low, so the 0-block does not grow
- Three nested loops or two counting passes after the interviewer asked for one pass

## Interview Takeaway

Sort colors is the Dutch flag: three pointers, and a 2-swap does not advance mid.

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
