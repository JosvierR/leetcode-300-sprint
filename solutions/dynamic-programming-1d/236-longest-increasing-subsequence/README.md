# 236. Longest Increasing Subsequence

LeetCode: https://leetcode.com/problems/longest-increasing-subsequence/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A subsequence keeps relative order but may drop elements. Return the length of the longest subsequence whose values are strictly increasing. The subsequence need not be contiguous.

## Pattern Recognition

Two stacked answers live here. The textbook DP is O(n^2): longest increasing subsequence ending at i. The interview-impress version maintains tails, where tails[len] is the smallest tail of all increasing subsequences of that length, and binary-searches each new value into that nondecreasing array in O(n log n).

## Brute Force Approach

Standard DP, which you should still be able to write on a whiteboard. State: dp[i] = length of the LIS that ends at index i. Transition: dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i]), or 1 if no such j. Base: every dp[i] starts at 1 (the element alone). Traversal: i from 0 to n-1, inner j from 0 to i-1. Answer: max(dp). Time O(n^2), space O(n). Recursing over all 2^n subsequences is the true brute and is useless.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Maintain tails as an increasing array where tails[k] is the smallest tail value among all increasing subsequences of length k+1 seen so far. For each value, binary-search the first position lo where tails[lo] >= value (strict LIS, so equal values replace rather than extend). If lo == len(tails), the value is larger than every tail and extends the longest subsequence by one. Otherwise replace tails[lo] with value, which shortens that length's tail and makes future extensions easier. Base: tails starts empty. Traversal: left to right through nums; the search is on tails, which stays sorted. Space: O(n) for tails in the worst case (already strictly increasing input). The length of tails is the LIS length; tails is not itself one LIS (replacements scramble the actual sequence).

## Why It Works

Among all increasing subsequences of a given length, the one with the smallest tail is the most extensible: any later value that could follow a larger tail can also follow this smaller one. Replacing tails[lo] never decreases any length we have already achieved, and it can only help later values attach. Appending when value is a new maximum length is the only way the answer grows. The search uses tails[mid] < value so an equal value lands on that slot and we do not claim a strict increase.

## Walkthrough

nums = [3, 1, 5, 2, 6, 4, 7]. 3 -> tails=[3]. 1 replaces 3 -> [1]. 5 appends -> [1, 5]. 2 replaces 5 -> [1, 2]. 6 appends -> [1, 2, 6]. 4 replaces 6 -> [1, 2, 4]. 7 appends -> [1, 2, 4, 7]. Length 4. One realizing LIS is 1,2,4,7; another is 1,2,6,7. The O(n^2) table would set dp=[1,1,2,2,3,3,4] with the same max.

## Complexity

Time: O(n log n)

Space: O(n)

## Alternative Approaches

O(n^2) DP is the version to write if the follow-up has not been asked, and it generalizes to counting LIS (next problem) which tails cannot do. Fenwick/segment tree on compressed values also gets O(n log n) and can carry counts.

## Edge Cases

- Strictly decreasing array: LIS length 1, tails keeps replacing index 0
- Strictly increasing array: tails is a copy of nums
- Duplicates: they do not extend a strict LIS
- A single element

## Common Mistakes

- Using <= in the binary search, which builds a non-decreasing subsequence instead of a strict one
- Returning tails itself as the subsequence; only its length is guaranteed
- Writing the O(n^2) DP with nums[j] <= nums[i] when the problem is strict
- Binary-searching the original array instead of tails

## Interview Takeaway

LIS: know O(n^2) dp[i]=1+max(dp[j] for j<i if nums[j]<nums[i]), then tails + binary search for O(n log n).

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
