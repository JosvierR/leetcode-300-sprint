# 242. Number of Longest Increasing Subsequence

LeetCode: https://leetcode.com/problems/number-of-longest-increasing-subsequence/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Count how many longest strictly increasing subsequences exist. Two subsequences are different if they use different index sequences, even when the values look the same.

## Pattern Recognition

O(n^2) LIS DP with a second array that piggybacks counts. tails binary search can give the length but not the number of ways, so this problem stays with the quadratic pair of arrays.

## Brute Force Approach

Enumerate all increasing subsequences and count those of maximum length. Exponential.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: lengths[i] = LIS length ending at i; counts[i] = how many subsequences of that length end at i. Transition: for each j < i with nums[j] < nums[i], let candidate = lengths[j]+1. If candidate > lengths[i], i has a new longer ending, so lengths[i]=candidate and counts[i]=counts[j]. If candidate == lengths[i], those extra ways also end at i, so counts[i] += counts[j]. Base: both arrays start at 1 (the singleton at i). Traversal: i left to right, j over the prefix. Answer: sum of counts[i] where lengths[i] equals max(lengths). Space: two O(n) arrays; no useful rolling compression because every earlier j is a potential parent.

## Why It Works

The LIS ending at i is formed by appending nums[i] to an LIS ending at a smaller previous value. If several previous endings share the best predecessor length, their way-counts add because they are disjoint families of index sequences. Taking max length separately from summing counts is what stops shorter subsequences from polluting the answer.

## Walkthrough

nums = [1, 2, 4, 3, 5]. i=0: L=1 C=1. i=1 (2): from 1, L=2 C=1. i=2 (4): from 2, L=3 C=1. i=3 (3): from 2, L=3 C=1. i=4 (5): from 4, candidate 4 with C=1; from 3, candidate 4 with C=1; counts[4]=2, lengths[4]=4. Longest is 4, total ways 2 (1,2,4,5 and 1,2,3,5).

## Complexity

Time: O(n^2)

Space: O(n)

## Alternative Approaches

Fenwick tree of (max length, count) on compressed values in O(n log n). Do not use the tails array from length-only LIS; replacements destroy the way-count.

## Edge Cases

- All equal: each index is an LIS of length 1, answer n
- Strictly increasing: exactly one LIS, the whole array
- Several disjoint increasing runs of the same length: add their counts

## Common Mistakes

- Resetting counts[i] on an equal candidate instead of adding
- Returning max(counts) instead of summing counts at the maximum length
- Allowing non-strict increases

## Interview Takeaway

Number of LIS needs two arrays: lengths for the best ending length, counts for how many ways to reach it.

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
