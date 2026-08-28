# 085. Search in Rotated Sorted Array

LeetCode: https://leetcode.com/problems/search-in-rotated-sorted-array/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Search for a target in an array that was sorted in increasing order and then rotated. Values are unique. Return the index, or -1 if the target is missing.

## Pattern Recognition

At every mid, exactly one of the two halves [lo, mid] or [mid, hi] is contiguous and sorted. Identify that sorted half by comparing nums[lo] and nums[mid]. Then ask whether the target lies inside that sorted range; if yes, discard the other half, otherwise discard the sorted half. Search space is indices. The 'which half is sorted' test plus a range check restores a monotonic discard.

## Brute Force Approach

Linear scan. Fine for tiny inputs, not for the log-time requirement.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Closed-interval search. After the equality check, if nums[lo] <= nums[mid] the left half is sorted. Target belongs there when it is between nums[lo] and nums[mid] (left inclusive, mid exclusive because mid already missed). Otherwise search the right. The symmetric argument applies when the right half is the sorted one. Empty interval means not found.

## Why It Works

Rotation splits the array into two increasing runs. A midpoint always sits in one run, so one side of mid has no wrap. Once you know a wrap-free interval, ordinary range membership tells you whether to keep it. Uniqueness makes nums[lo] <= nums[mid] a reliable 'left is sorted' test.

## Walkthrough

nums = [7, 8, 1, 3, 5], target = 3. lo=0, hi=4, mid=2, nums[2]=1. nums[0]=7 > 1, so the right half [1, 3, 5] is sorted. Target 3 sits in (1, 5], so lo=3. Next mid=3, nums[3]=3, return 3. For target = 8: same first mid, 8 is not in (1, 5], so hi=1. Now the window is [7, 8]. mid=0, left half is sorted, but 8 is not in [7, 7), so lo=1. nums[1]=8, return 1.

## Complexity

Time: O(log n)

Space: O(1)

## Alternative Approaches

Find the minimum index with sprint 084's method, then binary search the appropriate run. Two log passes instead of one.

## Edge Cases

- Array not rotated
- Target is the rotation pivot (the minimum)
- Two elements

## Common Mistakes

- Forgetting the equality nums[lo] == nums[mid] still means the left half is sorted when values are unique
- Using <= on both ends of the target range and double-counting mid
- Treating the problem like an unrotated search and comparing only to nums[mid]

## Interview Takeaway

In a rotated unique array, always identify the sorted half first, then decide whether the target belongs in that half.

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
