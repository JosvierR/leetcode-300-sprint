# 036. Remove Duplicates from Sorted Array

LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

A sorted array may contain repeated values. Compact it in place so each distinct value appears once, in the original relative order, occupying a prefix of the array. Return the length k of that prefix. Callers only inspect the first k slots; whatever is left in the tail is ignored.

## Pattern Recognition

Sorted duplicates form contiguous runs. A read pointer scans every element; a write pointer marks the next slot of the unique prefix. This is the in-place fast/slow partition, not a hash set, because order is already guaranteed and extra memory is typically forbidden.

## Brute Force Approach

Copy unique values into a new list, then write them back. Easy to get right, but it uses O(k) extra memory the problem statement usually rules out.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

write starts at 1: the first element is always kept. For each later read index, compare nums[read] to the last kept value nums[write-1]. If they differ, this is the start of a new run: copy it to nums[write] and increment write. Equal values are skipped. Return write as the unique length.

## Why It Works

Because the array is sorted, the first time a value appears is the only time you need to keep it. write-1 is always the rightmost unique so far, so a comparison against that single cell decides whether the current run is new. The invariant is: nums[0:write] is the unique prefix of nums[0:read].

## Walkthrough

nums = [1, 1, 2, 2, 3]. write=1. read=1 sees 1 == nums[0], skip. read=2 sees 2 != 1, write 2 at index 1, write=2. read=3 sees 2 == nums[1], skip. read=4 sees 3 != 2, write 3 at index 2, write=3. Return 3; prefix is [1, 2, 3].

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Empty array: return 0
- All values unique already: k == n, array unchanged
- All values identical: k == 1
- Two-element array that is either equal or not

## Common Mistakes

- Comparing nums[read] to nums[read-1] but then writing at read, which does not compact
- Starting write at 0 and duplicating the first value, or dropping it
- Deleting from a Python list in the loop, which is O(n^2) and shifts indices
- Returning the whole array instead of the unique length k

## Interview Takeaway

On a sorted array, unique compaction is a single write pointer that only advances when the read value differs from the last kept value.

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
