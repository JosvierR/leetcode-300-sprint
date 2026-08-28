# 090. Search in Rotated Sorted Array II

LeetCode: https://leetcode.com/problems/search-in-rotated-sorted-array-ii/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Same rotated-array search as sprint 085, except duplicates are allowed and you only need a boolean. Duplicates can make nums[lo], nums[mid], and nums[hi] equal, which hides which half is sorted.

## Pattern Recognition

Start from the unique-value rotated search. Search space is still indices. When you cannot tell which half is sorted — specifically nums[lo] == nums[mid] == nums[hi] — shrink both ends by one and continue. Otherwise the same 'identify the sorted half, then test the target range' predicate applies. The triple-equal case is not monotonic in a useful way, so you pay linear time in the worst case; every other step still halves.

## Brute Force Approach

Linear scan for the target. Worst case matches the duplicate-heavy binary search, with simpler code.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Closed-interval loop. After checking mid, if the three corners are equal, drop lo and hi because those two values cannot be the only remaining copies you need (mid already missed, and they equal mid). Else if the left half is nondecreasing, search inside it when the target fits, otherwise go right. Symmetric for a sorted right half.

## Why It Works

Uniqueness was what made nums[lo] <= nums[mid] mean 'no wrap on the left'. With copies, the dangerous picture is a run of the same value wrapping around both ends, so both halves look 'sorted'. Eating one duplicate from each end restores a situation where the comparison is again meaningful, at the cost of only constant progress.

## Walkthrough

nums = [2, 2, 2, 3, 4, 2], target = 3. lo=0, hi=5, mid=2, nums[2]=2, corners 2,2,2, shrink to lo=1, hi=4. mid=2, nums[2]=2, nums[1]=2, nums[4]=4, left half sorted. 2 <= 3 < 2 is false, lo=3. mid=3, nums[3]=3, hit. For target = 5 the same shrink happens, then the sorted-half checks never contain 5 and the interval empties.

## Complexity

Time: O(n) worst case, O(log n) when duplicates are sparse

Space: O(1)

## Edge Cases

- All values identical and the target is that value or not
- Duplicates only on one side, so the triple-equal shrink never fires
- Array of length 1

## Common Mistakes

- Using the unique-value code unchanged; [1,0,1,1,1] fools the 'left is sorted' test
- Shrinking only lo, which can leave a symmetric duplicate on hi and still confuse the next test
- Returning the index instead of a boolean

## Interview Takeaway

Rotated search with duplicates is the unique-value algorithm plus an escape hatch: when lo, mid, and hi are equal, shrink the ends.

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
