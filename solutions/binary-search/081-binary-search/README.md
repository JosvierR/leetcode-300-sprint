# 081. Binary Search

LeetCode: https://leetcode.com/problems/binary-search/

Difficulty: Easy

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

You are given a strictly increasing array of integers and a target value. Return the index where the target lives, or -1 if it is not present. The array is already sorted, so you never need to scan every element.

## Pattern Recognition

Classic closed-interval binary search on array indices. The search space is the inclusive range [lo, hi]. The predicate at mid is a three-way comparison against the target: equal (done), too small (discard the left half including mid), or too large (discard the right half including mid). Because the array is sorted, every discarded half is guaranteed not to contain the target.

## Brute Force Approach

Walk the array from left to right and compare each value to the target. The first match is the answer. This is correct but ignores the ordering.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Keep two inclusive bounds lo and hi that always contain the target if it exists. At each step take mid = (lo + hi) // 2. If nums[mid] equals the target, return mid. If nums[mid] is smaller, every index at or left of mid is also smaller, so set lo = mid + 1. Otherwise every index at or right of mid is larger, so set hi = mid - 1. When lo passes hi, the target is absent.

## Why It Works

The invariant is: if the target exists, it lies in nums[lo..hi]. Sorting makes the predicate monotonic: all values left of mid are <= nums[mid], all values right are >= nums[mid]. Discarding the half that cannot contain the target preserves the invariant and strictly shrinks the interval, so the loop terminates.

## Walkthrough

nums = [-4, -1, 2, 5, 8, 13], target = 8. Start lo=0, hi=5. mid=2, nums[2]=2 < 8, so lo=3. mid=4, nums[4]=8, return 4. If the target had been 7, the next step would be hi=3, then lo=hi=3 with nums[3]=5 < 7 so lo=4, then lo>hi and the search reports -1.

## Complexity

Time: O(log n)

Space: O(1)

## Alternative Approaches

An open-interval version uses hi = n and the loop `while lo < hi`, then checks nums[lo] after exit. Same complexity; the closed form above is the usual interview default.

## Edge Cases

- Single-element array that matches or misses
- Target smaller than nums[0] or larger than nums[-1]
- Target sits at either endpoint

## Common Mistakes

- Using lo < hi without adjusting the update rules, which can skip the last index
- Computing mid as lo + (hi - lo) / 2 with float division
- Forgetting to return -1 when the interval empties

## Interview Takeaway

Closed-interval binary search keeps lo and hi inclusive and moves the bound that just failed, so the live window always shrinks and never skips the last candidate.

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
