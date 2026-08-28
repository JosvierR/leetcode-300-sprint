# 041. Reverse String

LeetCode: https://leetcode.com/problems/reverse-string/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

You are given a list of single-character strings. Reverse that list in place. Do not allocate a second list. The signature returns None; mutation is the whole problem.

## Pattern Recognition

The textbook opposite-ends swap. Each pair (i, n-1-i) is exchanged once, then the pointers step inward. It is the same skeleton as the palindrome scan, except you write instead of compare.

## Brute Force Approach

s[:] = s[::-1] or building a reversed copy and writing back. Extra O(n) memory, which the in-place constraint forbids if taken strictly.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

left = 0, right = n-1. While left < right, swap s[left] and s[right], then left += 1, right -= 1. Stop when the pointers meet (odd length, middle stays) or cross (even length, every pair swapped).

## Why It Works

Reversal is the permutation that sends i to n-1-i. Those pairs are disjoint except for a possible middle index, so swapping each pair once implements the permutation with O(1) extra cells. Stopping at left >= right avoids swapping a pair twice, which would undo the reversal.

## Walkthrough

s = ['c', 'o', 'd', 'e']. Swap indices 0 and 3: ['e', 'o', 'd', 'c']. Swap indices 1 and 2: ['e', 'd', 'o', 'c']. left=2, right=1, stop.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Empty list
- One character: the loop never runs
- Even versus odd length (middle character stays put)
- Already a palindrome: still swap, and the array looks unchanged

## Common Mistakes

- Using s.reverse() in a setting where you were asked to demonstrate two pointers
- Looping while left <= right and swapping the middle element with itself (harmless) or going past it (not harmless if you keep going)
- Returning a new reversed list instead of mutating
- Off-by-one that leaves the last pair unswapped

## Interview Takeaway

In-place reverse is swap from both ends until the pointers meet; the middle of an odd-length list is already in the right place.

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
