# 096. Kth Missing Positive Number

LeetCode: https://leetcode.com/problems/kth-missing-positive-number/

Difficulty: Easy

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

You are given a strictly increasing sequence of positive integers, possibly with gaps. Return the k-th positive integer that does not appear in the sequence.

## Pattern Recognition

Binary search on the index. Search space is [0, n]. At index mid, the count of missing positives before arr[mid] is arr[mid] - (mid + 1). Predicate: missing(mid) >= k means the k-th missing is at or before this index (or before the end if we go to n). The missing count is nondecreasing in mid, so the predicate is monotonic. The first index where missing >= k is lo; the k-th missing value is lo + k.

## Brute Force Approach

Walk from 1 upward, skipping numbers that appear in arr (or walk arr and subtract how many integers you have consumed). Stop at the k-th miss. Linear in arr[-1] or in n+k.

### Complexity

Time: O(n + k)

Space: O(1)

## Optimal Approach

Half-open binary search for the smallest index whose missing-before count is at least k. If even arr[-1] is missing fewer than k numbers, lo becomes n. In all cases the answer is k plus the number of present values that sit before that missing number, which is exactly lo.

## Why It Works

Between 1 and arr[i] there are arr[i] positives and i+1 present values, so arr[i]-i-1 numbers were skipped. That count only grows as i grows. Once you know how many array elements are still to the left of the k-th hole, you shift k by that many present numbers: hole = k + lo.

## Walkthrough

arr = [2, 3, 6, 10], k = 4. Missing before each: index0: 2-1=1; index1: 3-2=1; index2: 6-3=3; index3: 10-4=6. First missing >= 4 is index 3, lo=3, answer 3+4=7. The missing list is 1,4,5,7,8,9,... so the 4th is 7. If k = 1, lo=0, answer 1. If k = 8, missing at the last index is only 6, lo=4, answer 12 (8 holes after using all 4 present numbers: 1,4,5,7,8,9,11,12).

## Complexity

Time: O(log n)

Space: O(1)

## Edge Cases

- arr starts at 1, so the first hole is after some prefix
- k-th missing is smaller than arr[0] (lo stays 0, answer k)
- k-th missing is larger than arr[-1] (lo becomes n)

## Common Mistakes

- Using arr[mid] - mid without the extra -1
- Returning arr[lo] - 1 or similar shortcuts that fail when lo == n
- Binary searching the value domain 1..arr[-1]+k with a linear scan inside, which is slower than indexing missing counts

## Interview Takeaway

How many positives are missing before index i is arr[i]-i-1; binary search that count, then the k-th hole is k plus the index you land on.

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
