# 256. Distinct Subsequences

LeetCode: https://leetcode.com/problems/distinct-subsequences/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Count how many (not necessarily contiguous) subsequences of s equal t exactly. Order in s is preserved; different index tuples count as different ways.

## Pattern Recognition

Knapsack-style string DP: s characters are items processed once, t prefixes are the capacity. A match may use or skip the s character. Rolling must go right-to-left like 0/1 knapsack.

## Brute Force Approach

Recurse on (i, j): skip s[i], or if s[i]==t[j] also take it. 2^len(s) without memo.

### Complexity

Time: O(2^{len(s)})

Space: O(len(s))

## Optimal Approach

State: ways[j] after scanning a prefix of s = number of ways to build t[:j]. Transition: walking s left to right, for j from n down to 1, if s-char == t[j-1] then ways[j] += ways[j-1] (the old ways[j] is 'skip this s-char', ways[j-1] is 'take it'). Base: ways[0] = 1 (one way to form the empty target), ways[j>0] start at 0. Order: each s character once; j descending so ways[j-1] is still the previous s-prefix. Space: O(len(t)). Forward j would reuse the current s-char twice (unbounded bug).

## Why It Works

Each s character can join at most one position of t in a given subsequence, so it is 0/1. Adding ways[j-1] from the previous s prefix counts the tuples that now end at j. Descending j freezes that previous-prefix value. ways[0] stays 1 forever because skipping into the empty target is always legal.

## Walkthrough

s='aabb', t='ab'. ways=[1, 0, 0]. First 'a': j=1 matches, ways[1]+=ways[0] -> [1, 1, 0]. Second 'a': j=1 matches again, ways[1]+=1 -> [1, 2, 0]. First 'b': j=2 matches, ways[2]+=ways[1]=2 -> [1, 2, 2]. Second 'b': ways[2]+=2 -> 4. Four index pairs: a1-b1, a1-b2, a2-b1, a2-b2.

## Complexity

Time: O(len(s)*len(t))

Space: O(len(t))

## Alternative Approaches

Full dp[i][j] table: if s[i-1]==t[j-1] then dp[i-1][j-1]+dp[i-1][j], else dp[i-1][j]. Easier to draw; same recurrence as the rolling array.

## Edge Cases

- t empty: 1 (the empty subsequence).
- t longer than s: 0.
- No matches: stays 0.

## Common Mistakes

- Rolling j upward: ways[j-1] already includes the current s-char, so you overcount.
- Resetting ways[0] to 0 after the first character.
- Using modular arithmetic when this problem's counts fit in 32-bit on LeetCode but Python needs no MOD.

## Interview Takeaway

Distinct subsequences is 0/1 knapsack on string prefixes: roll the t-dimension backwards.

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
