# 091. Find First and Last Position of Element in Sorted Array

LeetCode: https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

In a sorted array that may contain duplicates, return the first and last indices of a target, or [-1, -1] if it never appears.

## Pattern Recognition

Two lower-bound searches. Search space is [0, n]. First predicate: nums[mid] >= target, giving the leftmost occurrence (or the insertion point). Second predicate: nums[mid] >= target + 1, giving the first index after the run; subtract one for the rightmost occurrence. Both predicates are monotonic because the array is sorted. If the first bound is out of range or not the target, the run is empty.

## Brute Force Approach

One left-to-right pass recording the first and last matching index. Linear.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Binary search the lower bound of target. Reject immediately if that index is not a hit. Binary search the lower bound of target+1 and step back one index for the right edge. Integer targets make target+1 safe; you do not need a separate 'upper bound' comparator if you reuse lower_bound this way.

## Why It Works

A contiguous run of equals in a sorted array is a segment. Lower bound finds the left endpoint of {x | x >= target}. The left endpoint of {x | x >= target+1} is one past the run. Two logarithmic probes locate both ends without scanning the run, which can be length n.

## Walkthrough

nums = [1, 2, 2, 2, 4, 6], target = 2. lower_bound(2): mid probes drive lo to 1, nums[1]=2. lower_bound(3): lo lands on 4 (value 4). Right edge 3. Result [1, 3]. For target = 5, lower_bound(5) is index 5 (value 6) which is not 5, so [-1, -1].

## Complexity

Time: O(log n)

Space: O(1)

## Alternative Approaches

A dedicated upper-bound search with predicate nums[mid] > target is equivalent to lower_bound(target+1).

## Edge Cases

- Empty array
- Target appears once
- Entire array equals the target
- Target smaller than nums[0] or larger than nums[-1]

## Common Mistakes

- One binary search that stops at any hit, then expands linearly — that becomes O(n) on a full-array run
- Off-by-one on the upper bound (returning the first index that is already > target without subtracting)
- Using a closed interval for lower bound and returning hi vs lo inconsistently

## Interview Takeaway

First and last positions are two bound searches: leftmost >= target and one before leftmost >= target+1.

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
