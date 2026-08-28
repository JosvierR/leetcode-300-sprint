# 097. Peak Index in a Mountain Array

LeetCode: https://leetcode.com/problems/peak-index-in-a-mountain-array/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

The array strictly increases up to a single peak and then strictly decreases (a mountain). Return the peak's index. The peak is never the first or last element.

## Pattern Recognition

Same slope binary search as find-peak, with a stronger guarantee: exactly one peak. Search space [0, n-1]. Predicate arr[mid] < arr[mid+1] means you are still on the ascent, so the peak is strictly right of mid. Otherwise you are on the descent or at the peak, so the peak is at mid or left. Unimodal shape makes the predicate flip from true to false exactly once.

## Brute Force Approach

Linear scan for the first index where arr[i] > arr[i+1], or argmax. Fine, but not the intended log solution.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

While lo < hi, climb when the next element is larger, otherwise pull hi down to mid. The collapsed index is the unique summit.

## Why It Works

A mountain has one ascent and one descent. The comparison arr[mid] vs arr[mid+1] tells you which side of the summit you are on. You never need sentinels because the problem promises the peak is interior, so mid+1 is in range while lo < hi.

## Walkthrough

arr = [1, 3, 7, 8, 4, 2]. lo=0, hi=5. mid=2, 7 < 8, lo=3. mid=4, 4 > 2, hi=4. mid=3, 8 > 4, hi=3. Return 3. For a short mountain [0, 5, 1], first mid=1, 5 > 1, hi=1, already the peak.

## Complexity

Time: O(log n)

Space: O(1)

## Alternative Approaches

Ternary search on a unimodal array also works; binary search on adjacent slope is simpler and has tighter constants.

## Edge Cases

- Peak just after the first element [1, 4, 3, 2]
- Peak just before the last element [1, 2, 3, 0]
- Length 3, the minimum mountain

## Common Mistakes

- Searching for a value instead of a slope
- Using lo <= hi and then reading arr[mid+1] when mid is the last index
- Returning arr[lo] instead of the index

## Interview Takeaway

A mountain array is unimodal: binary search the unique place the slope changes from up to down.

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
