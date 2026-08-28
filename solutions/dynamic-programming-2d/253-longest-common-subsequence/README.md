# 253. Longest Common Subsequence

LeetCode: https://leetcode.com/problems/longest-common-subsequence/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Given two strings, find the length of the longest sequence of characters that appears in both, not necessarily contiguously, but in order.

## Pattern Recognition

Classic 2-D string DP. Compare prefixes text1[:i] and text2[:j]. A match extends the diagonal; a mismatch takes the better of dropping one character from either string.

## Brute Force Approach

Generate all subsequences of one string and test which are subsequences of the other. 2^min(m,n) subsequences.

### Complexity

Time: O(2^{min(m,n)} * max(m, n))

Space: O(min(m, n))

## Optimal Approach

State: dp[i][j] = LCS length of text1[:i] and text2[:j]. Transition: if text1[i-1] == text2[j-1], dp[i][j] = dp[i-1][j-1] + 1; else dp[i][j] = max(dp[i-1][j], dp[i][j-1]). Base: dp[0][*] = dp[*][0] = 0 (empty prefix). Order: increasing i, then j, so the three parents already exist. Space: two rows (or one plus a diagonal save) drop the table to O(min(m, n)).

## Why It Works

If the last characters match they belong in some optimal LCS of those prefixes, so the problem shrinks to the two shorter prefixes. If they differ, at least one of them is not in the LCS, so the answer is the better of the two drop-one subproblems. Empty prefixes have LCS 0, which anchors the table.

## Walkthrough

text1='axbyc', text2='abc'. Match 'a' -> 1, then 'x' vs 'b' takes max(drop x, drop b). 'b' matches later -> 2, 'y' skipped, 'c' matches -> 3. Table corner is 3 (a, b, c).

## Complexity

Time: O(m*n)

Space: O(m*n)

## Alternative Approaches

Keep only the previous row. On a match you need the old diagonal, so stash prev_diag before overwriting dp[j]. Time still O(m*n), space O(n).

## Edge Cases

- No shared characters: answer 0.
- One string empty: answer 0.
- Identical strings: answer is the length.

## Common Mistakes

- Using dp[i-1][j-1] on a mismatch (that would be longest common substring thinking).
- Returning the subsequence string when the problem only asks for length.

## Interview Takeaway

LCS: match takes the diagonal plus one; mismatch takes max of skip-left or skip-up.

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
