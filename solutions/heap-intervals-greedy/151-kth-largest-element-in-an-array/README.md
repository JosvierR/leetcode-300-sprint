# 151. Kth Largest Element in an Array

LeetCode: https://leetcode.com/problems/kth-largest-element-in-an-array/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Given an unordered array, return the k-th largest value. k = 1 is the maximum; k = n is the minimum. Duplicates count as separate ranks: in [5, 5, 4], the 2nd largest is 5, not 4.

## Pattern Recognition

A min-heap of size k stores the k largest values seen so far. The root is the smallest of those k, which is exactly the current k-th largest. Anything smaller than the root cannot be in the final top k, so it is discarded.

## Brute Force Approach

Sort descending and pick index k-1. Correct, always O(n log n), and fine when n is tiny. You do more ordering work than the problem asks for.

### Complexity

Time: O(n log n)

Space: O(1)

## Optimal Approach

Push every value into a min-heap. Whenever the heap grows past k, pop the root. After one pass the heap holds the k largest elements and the root is the k-th largest. Equivalent one-liner: heapq.nlargest(k, nums)[-1], which is the same size-k heap under the hood.

## Why It Works

The k-th largest is the minimum of the k largest numbers. A min-heap of size k maintains that set: a new value belongs in the set only if it exceeds the current minimum, in which case that minimum is no longer among the k largest. After n insertions the invariant is global.

## Walkthrough

nums = [7, 2, 9, 4, 8], k = 2. Heap starts empty.
7 -> [7]
2 -> [2, 7], size 2
9 -> [2, 7, 9], pop 2 -> [7, 9]
4 -> [4, 7, 9], pop 4 -> [7, 9]
8 -> [7, 8, 9], pop 7 -> [8, 9]
Root 8 is the 2nd largest. The discarded 7, 4, 2 were never able to stay among the top two.

## Complexity

Time: O(n log k)

Space: O(k)

## Alternative Approaches

Quickselect (Hoare/Lomuto partition toward index n-k) is average O(n) and is the preferred interview algorithm if you handle pivot choice and duplicate values carefully; worst case is O(n^2) unless you add randomization or median-of-medians. Full sort is the honest fallback.

## Edge Cases

- k = 1: heap keeps only the running maximum (as a size-1 min-heap).
- k = n: the heap never pops; the root is the global minimum.
- Duplicates: two equal values both occupy heap slots because rank counts multiplicity.
- Negatives mixed with positives; comparison is numeric, not absolute value.

## Common Mistakes

- Using a max-heap of all n elements and popping k times: extra memory and you still pay log n, not log k.
- Returning heap[-1] or max(heap) instead of the root; in a size-k min-heap the answer is heap[0].
- Off-by-one on k: k-th largest is not the k-th smallest unless you convert k to n-k+1.
- Quickselect without a careful partition, then failing on duplicates or already-sorted input.

## Interview Takeaway

The k-th largest is the min of a size-k min-heap; nlargest is the same idea packaged.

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
