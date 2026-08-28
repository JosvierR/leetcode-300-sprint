# 088. Search Insert Position

LeetCode: https://leetcode.com/problems/search-insert-position/

Difficulty: Easy

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

The array is sorted and unique. Return the index of the target if it is present; otherwise return the index where it would be inserted to keep the array sorted. That is exactly the lower bound of the target.

## Pattern Recognition

Lower-bound binary search. Search space is insertion indices [0, n] (n means append). Predicate: nums[mid] >= target, i.e. mid is a valid insertion point. That predicate is false for a prefix and true after, so it is monotonic. The first true index is the answer whether or not the target already exists.

## Brute Force Approach

Scan until you see a value >= target and return that index, or n if you fall off the end.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Use a half-open interval [lo, hi) with hi starting at n. When nums[mid] is already at least the target, the insertion point is at mid or left, so hi = mid. Otherwise lo = mid + 1. On exit lo == hi is the lower bound.

## Why It Works

Every index whose value is < target is an invalid insertion slot (inserting there would put the target after a larger-or-equal later hole, or equivalently those slots must stay to the left of the target). The remaining indices are all valid, and the leftmost one is the unique place an in-order insert belongs.

## Walkthrough

nums = [2, 4, 7, 9], target = 7. lo=0, hi=4. mid=2, nums[2]=7 >= 7, hi=2. mid=1, nums[1]=4 < 7, lo=2. lo==hi==2, found. For target = 5: same first step hi=2, then mid=1, 4 < 5, lo=2. Index 2 is where 5 would sit between 4 and 7. For target = 10, every mid is too small and lo walks to 4.

## Complexity

Time: O(log n)

Space: O(1)

## Edge Cases

- Empty array (return 0)
- Target smaller than every element (return 0)
- Target larger than every element (return n)

## Common Mistakes

- Using hi = n - 1 and then being unable to return n for a target past the end
- Returning mid on equality instead of continuing left — here equality is already the insert index, so either policy works if you stop, but mixing it with a closed interval is a common off-by-one
- Assuming the target always exists

## Interview Takeaway

Search-insert is lower bound: binary search the first index whose value is >= target, allowing the answer to be n.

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
