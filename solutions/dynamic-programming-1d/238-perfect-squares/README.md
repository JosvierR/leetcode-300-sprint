# 238. Perfect Squares

LeetCode: https://leetcode.com/problems/perfect-squares/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Write n as a sum of perfect squares (1, 4, 9, ...), repeating squares allowed. Return the smallest number of squares in such a sum.

## Pattern Recognition

Unbounded knapsack with item sizes 1^2, 2^2, ... floor(sqrt(n))^2, minimizing the number of items. Same skeleton as coin change: dp[0]=0, other cells start high, add one square at a time.

## Brute Force Approach

Recurse on remaining n, subtracting every square <= remaining. Exponential without memo. Trying all unordered partitions is even worse.

### Complexity

Time: O(n^{sqrt(n)})

Space: O(sqrt(n))

## Optimal Approach

State: dp[x] = fewest squares that sum to x. Transition: dp[x] = min over k with k*k <= x of dp[x - k*k] + 1. Base: dp[0] = 0; initialize dp[1..n] to n, a safe upper bound (n ones). Traversal: x from 1 to n, and for each x try k = 1, 2, ... while k*k <= x. Space: O(n); every smaller remainder can be a predecessor, so the array does not collapse to a few variables.

## Why It Works

Any optimal sum for x has a last square k^2, and the prefix x-k^2 must itself be optimal. Trying every k covers the last term. Squares may repeat because the subproblem is allowed to pick the same k again, which is the unbounded-knapsack reading.

## Walkthrough

n = 13. Squares 1, 4, 9. dp[1]=1, dp[2]=2, dp[3]=3, dp[4]=1, dp[5]=2, ... dp[8]=2 (4+4), dp[9]=1, dp[12]=3 (4+4+4), dp[13]=min(dp[12]+1, dp[9]+1, dp[4]+1)=2. Return 2 because 4+9.

## Complexity

Time: O(n * sqrt(n))

Space: O(n)

## Alternative Approaches

BFS from n, subtracting squares, first time you hit 0 is the answer (often faster). Number theory: Lagrange says at most 4 squares; a number is 4 iff it is 4^k(8m+7), 1 iff square, 2 iff a sum of two squares, else 3. Elegant, easier to get wrong under pressure than the DP.

## Edge Cases

- n is itself a square: answer 1
- n = 2: 1+1, answer 2
- n = 7: 4+1+1+1, answer 4 (Lagrange's 4^k(8m+7) case)

## Common Mistakes

- Using each square at most once (0/1) so 8 cannot be 4+4
- Starting dp at 0 instead of a large bound
- Looping k*k < n instead of <= n and missing n itself being a square

## Interview Takeaway

Perfect squares is coin change with coins 1,4,9,...: unbounded min, dp[0]=0.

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
