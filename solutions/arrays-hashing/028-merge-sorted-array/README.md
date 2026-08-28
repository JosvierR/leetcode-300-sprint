# 028. Merge Sorted Array

LeetCode: https://leetcode.com/problems/merge-sorted-array/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

nums1 has m real sorted values followed by n leftover slots. nums2 has n sorted values. Merge nums2 into nums1 so that nums1 becomes one sorted array of length m+n. Do it in place; the tail of nums1 is the spare buffer.

## Pattern Recognition

Two-pointer merge, but fill from the back. The unused tail is empty space, so writing large values there cannot overwrite a value you still need. Compare the last unconsumed element of each array and place the winner at the current write index.

## Brute Force Approach

Copy nums2 into the tail of nums1 and sort the whole thing. Simple, n log n, wastes the fact that both runs are already sorted. Merging into a new array and copying back uses extra O(m+n) space.

### Complexity

Time: O((m + n) log (m + n))

Space: O(1)

## Optimal Approach

Set write = m+n-1, i = m-1, j = n-1. While nums2 still has items: if nums1 still has items and nums1[i] > nums2[j], write nums1[i] and decrement i; else write nums2[j] and decrement j. Decrement write every time. When j runs out, the remaining prefix of nums1 is already in place. When i runs out first, the loop keeps copying the rest of nums2.

## Why It Works

A standard forward merge would overwrite nums1's unconsumed head. The tail, by contrast, is vacant, and every write occupies a cell that is either vacant or already copied out. The invariant is: indices i and j are the largest not-yet-placed values, and everything after write is the final merged suffix. Picking the larger of nums1[i] and nums2[j] extends that suffix correctly because both inputs are sorted ascending.

## Walkthrough

nums1 = [1, 4, 7, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3. Compare 7 and 6: write 7 at index 5. Compare 4 and 6: write 6 at 4. Compare 4 and 5: write 5 at 3. Compare 4 and 2: write 4 at 2. Compare 1 and 2: write 2 at 1. j is done. nums1 is [1, 2, 4, 5, 6, 7].

## Complexity

Time: O(m + n)

Space: O(1)

## Alternative Approaches

If extra memory is allowed, the textbook two-pointer merge into a new buffer is easier. Here the interviewer wants the backward write.

## Edge Cases

- n = 0, nums1 already finished
- m = 0, copy all of nums2 into nums1
- Every nums2 value larger than every nums1 value
- Every nums2 value smaller, so the original m values shift to the tail
- Duplicates across the two arrays

## Common Mistakes

- Merging from index 0 and clobbering nums1
- Looping while i >= 0 instead of while j >= 0, which may leave nums2 uncopied
- Using >= vs > incorrectly; either is fine for stability, but mixing them with the wrong branch copies the wrong side
- Forgetting that m and n are the logical lengths, not len(nums1) and len(nums2) in the comparison

## Interview Takeaway

Merge two sorted arrays in place by filling nums1 from the back so the spare tail absorbs writes.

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
