# 232. Decode Ways

LeetCode: https://leetcode.com/problems/decode-ways/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A mapping 1->A ... 26->Z turns a digit string into letters. A decoding is a split of the string into tokens of one digit (1-9) or two digits (10-26). Count how many splits exist. Zeros cannot stand alone, and 0X is never a valid two-digit token unless it is impossible anyway (only 10 and 20 work).

## Pattern Recognition

Decode / climb-stairs DP with extra validity filters. Ways to finish a prefix come from a legal one-digit tail or a legal two-digit tail. Invalid zeros zero out a branch instead of adding it.

## Brute Force Approach

Recurse on the remaining suffix: take one digit if it is 1-9, take two if they form 10-26. Memoize on the start index or the DP below will recompute the same suffix exponentially.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i] = number of ways to decode the prefix s[:i] (length i). Transition: if s[i-1] is 1-9, add dp[i-1]; if s[i-2:i] is 10-26, add dp[i-2]. Base: dp[0] = 1 (one way to decode the empty prefix). dp[1] = 1 if s[0] != '0', else 0. Traversal: i from 2 through n, left to right. Space: two rolling integers prev2=dp[i-2], prev1=dp[i-1]. Zeros: a '0' contributes nothing as a single; it only survives as part of 10 or 20. '30', '01', and a leading zero make curr stay 0 and poison every later prefix.

## Why It Works

A decoding of the prefix of length i ends in either one or two digits. Those two cases are disjoint and cover every split. If a case is an illegal token, it simply does not extend any decoding of the shorter prefix, which is how zeros wipe the count instead of being special-cased as a third recurrence.

## Walkthrough

s = '1203'. Empty prefix: 1 way. Prefix '1': 1 way. Index 1, digit '2': single ok (+1), pair '12' in 10-26 (+1) -> 2 ways ('1,2' and '12'). Index 2, digit '0': single invalid; pair '20' valid -> 1 way ('1,20' from the empty-after-'1' branch; '12,0' dies). Index 3, digit '3': single ok (+1); pair '03' invalid. Return 1, the split 1 | 20 | 3. If the string had been '130', the last step would see single '0' invalid and pair '30' invalid, so 0 ways.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Full dp array of size n+1 is the same recurrence. DFS + memo on the remaining index is the recursive twin.

## Edge Cases

- Leading zero: whole answer is 0
- '10' and '20' are 1 way each; '30' is 0
- '27' is only 1 way (2,7) because 27 is not a letter
- A zero after a 1 or 2 is fine; a zero after 3-9 kills the prefix

## Common Mistakes

- Accepting '06' as 6, or treating any two-digit value <= 26 including 00-09
- Using 1 <= two <= 26 instead of 10 <= two, which counts leading-zero pairs
- Forgetting dp[0]=1, which undercounts two-digit takes at the start

## Interview Takeaway

Decode ways: dp[i] = (single 1-9) * dp[i-1] + (pair 10-26) * dp[i-2], and zeros only live inside 10 or 20.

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
