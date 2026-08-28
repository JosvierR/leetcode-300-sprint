# 241. Integer Break

LeetCode: https://leetcode.com/problems/integer-break/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Split the integer n into at least two positive integers that sum to n. Maximize the product of those parts. Order does not matter; 2+3 and 3+2 are the same break.

## Pattern Recognition

Unbounded break DP on a single integer. For each total, try the first cut, and let the right piece either stay whole or be further broken (already stored in dp[right]). A famous math shortcut is 'break into 3s, avoid leftover 1s'.

## Brute Force Approach

Recurse on every split point, multiplying the left integer by the best product of the right. Without memo the split tree is exponential.

### Complexity

Time: O(n * 2^n)

Space: O(n)

## Optimal Approach

State: dp[t] = maximum product from breaking t into at least two parts. Transition: for left in 1..t-1, right = t-left, dp[t] = max(left * right, left * dp[right]). left * right covers a single cut with both sides uncut; left * dp[right] covers further cuts of the right. (dp[right] is 0 for right=1, so that branch contributes nothing extra.) Base: dp[0]=dp[1]=0; the loop starts at 2, and 2 can only become 1*1=1. Traversal: increasing t so every smaller right is already solved. Space: O(n) array; two variables cannot store every smaller right.

## Why It Works

An optimal break of t has a first part left and a remainder right. The remainder is either a single part or an optimal break of right, and we take the better. Trying every left finds the first cut. Requiring a cut at the top level (the left loop always splits t) enforces 'at least two parts' even when a smaller integer's dp stored a forced split of that smaller integer.

## Walkthrough

n = 8. dp[2]=1, dp[3]=2, dp[4]=4 (2*2), dp[5]=6 (2*3), dp[6]=9 (3*3), dp[7]=12 (3*4), dp[8]=18 (3*3*2 via left=2 and dp[6]=9, or left=3 and dp[5]=6). Return 18.

## Complexity

Time: O(n^2)

Space: O(n)

## Alternative Approaches

Math: parts of 4 should become 2+2; parts of 1 never; prefer 3s; if n % 3 == 1 use two 2s plus 3s (because 3+1=4 is worse than 2+2). Product is 3^{k} or 3^{k}*2 or 3^{k}*4. O(1) after the observation. Mention it; the DP is the one that shows you can derive the answer without the theorem.

## Edge Cases

- n = 2 returns 1 (only 1+1)
- n = 3 returns 2 (1+2, not 1+1+1)

## Common Mistakes

- Allowing dp[n] = n itself, which skips the required split of the original integer
- Only comparing left * right and missing further breaks
- Starting the loop at 1, where there is no legal break

## Interview Takeaway

Integer break DP: dp[t] = max over cuts of left * max(right, dp[right]), and n itself must be split.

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
