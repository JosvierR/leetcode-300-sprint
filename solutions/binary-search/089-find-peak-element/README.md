# 089. Find Peak Element

LeetCode: https://leetcode.com/problems/find-peak-element/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

An array of distinct neighbors (nums[i] != nums[i+1]) is given. A peak is an index strictly greater than its immediate neighbors; positions outside the array act as negative infinity. Return any peak index.

## Pattern Recognition

Binary search on slope, not on value. Search space is indices [0, n-1]. Predicate: nums[mid] < nums[mid+1] means we are on a rising edge, so a peak exists to the right (at least the run continues up, and the implicit -inf on the far right eventually falls). Otherwise we are on a falling edge or at a peak, so a peak exists at mid or to the left. Neighbor uniqueness makes the slope never flat, so the predicate is a clean binary choice and the window still contains a peak.

## Brute Force Approach

Check each index against its neighbors, treating the ends as bordered by -inf. Return the first peak. Linear.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

While the window has at least two indices, look at the step from mid to mid+1. Climb uphill (lo = mid + 1) or walk downhill / stand on a peak (hi = mid). When lo == hi you have isolated a peak.

## Why It Works

The imaginary -inf sentinels guarantee at least one peak. From any index, following an ascent cannot continue forever, so it ends at a peak; following a descent, the current index or something to its left is a peak. Each comparison therefore preserves 'this interval still contains a peak' and halves the interval.

## Walkthrough

nums = [3, 1, 4, 2, 6, 5]. lo=0, hi=5. mid=2, nums[2]=4 > nums[3]=2, downhill, hi=2. mid=1, nums[1]=1 < nums[2]=4, uphill, lo=2. lo==hi==2, index 2 is a peak (4 > 1 and 4 > 2). The algorithm could also have gone right on another array: [1, 3, 5, 4] climbs until index 2.

## Complexity

Time: O(log n)

Space: O(1)

## Edge Cases

- Single element (it is a peak)
- Strictly increasing array (peak is the last index)
- Strictly decreasing array (peak is index 0)
- Multiple peaks; any one is acceptable

## Common Mistakes

- Comparing nums[mid] with nums[mid-1] without guarding mid == 0
- Requiring a global maximum; the problem only needs a local peak
- Using lo <= hi and then accessing mid+1 when mid == hi

## Interview Takeaway

When you only need a local maximum and neighbors are unequal, binary search the slope: move uphill, shrink downhill.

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
