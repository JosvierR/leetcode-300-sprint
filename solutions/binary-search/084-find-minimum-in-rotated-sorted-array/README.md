# 084. Find Minimum in Rotated Sorted Array

LeetCode: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

A strictly increasing array was rotated at an unknown pivot, so it looks like two increasing runs glued together. There are no duplicates. Return the smallest value — the original start of the unrotated array.

## Pattern Recognition

Binary search for the rotation boundary. Search space is indices [lo, hi]. Predicate: nums[mid] > nums[hi] means the minimum still sits to the right of mid (the left run is the larger, unrotated tail). Otherwise the right side including mid is nondecreasing toward hi, so the minimum is at mid or left of it. The predicate 'minimum is in the right half' is monotonic along a rotated unique array because there is a single drop.

## Brute Force Approach

Scan once and track the minimum. Linear, and you ignore that only one descent exists.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Compare nums[mid] with nums[hi], not with nums[lo]. If mid is in the left (larger) run, nums[mid] > nums[hi] and you drop indices up through mid. If mid is in the right (smaller) run, nums[mid] <= nums[hi] and you drop everything after mid. Stop when lo == hi; that index holds the unique minimum.

## Why It Works

In a rotated unique sorted array there is exactly one place where a value exceeds the next. Everything after that drop is the original prefix, which starts at the global min. Comparing against the right endpoint tells you which side of mid the drop is on, so one half can be discarded.

## Walkthrough

nums = [6, 8, 9, 1, 3, 4]. lo=0, hi=5. mid=2, nums[2]=9 > nums[5]=4, so the min is right of 9: lo=3. mid=4, nums[4]=3 <= 4, so hi=4. mid=3, nums[3]=1 <= 3, hi=3. lo==hi, return 1. If the array was never rotated, nums[mid] is never greater than nums[hi], so hi keeps sliding to 0 and you return nums[0].

## Complexity

Time: O(log n)

Space: O(1)

## Edge Cases

- No rotation (already sorted)
- Rotation by one (minimum at the end or at index 1)
- Two-element array

## Common Mistakes

- Comparing nums[mid] with nums[lo] when the array is not rotated — the left half looks sorted and you can discard the minimum
- Using lo <= hi and returning nums[mid] without a clear exit, which loops or skips
- Assuming duplicates are allowed; that variant needs a different shrink (see sprint 090)

## Interview Takeaway

On a rotated unique array, compare mid with the right endpoint to learn which half still contains the single descent — that descent is the minimum.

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
