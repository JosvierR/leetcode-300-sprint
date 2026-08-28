# 233. Coin Change

LeetCode: https://leetcode.com/problems/coin-change/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You have an unlimited supply of each coin value. Make amount exactly, using as few coins as possible. If no combination sums to amount, return -1.

## Pattern Recognition

Unbounded knapsack for a minimum, not a count. The capacity is the remaining amount; each coin may be used any times. Interview flags: initialize the unreachable cells to a sentinel larger than any real answer (amount+1), and set dp[0] = 0 so the empty combination seeds the rest.

## Brute Force Approach

Recurse on the remaining amount, trying every coin and taking min(1 + recurse(remaining - coin)). Without memo this is exponential in the number of coins used. You can also DFS with a greedy sort; greedy is wrong for this problem (coins 1, 3, 4 and amount 6 wants two 3s, not 4+1+1).

### Complexity

Time: O(n^{amount/min(coin)})

Space: O(amount)

## Optimal Approach

State: dp[x] = fewest coins that sum to exactly x, or inf if x is impossible. Transition: dp[x] = min over coins c <= x of (dp[x-c] + 1). Each coin is an unbounded item: using c once reduces the sub-amount, and that sub-amount may use c again. Base: dp[0] = 0; dp[1..amount] start at inf = amount+1 (more coins than any feasible answer, since even all-ones would use only 'amount' coins). Traversal: amounts from 1 to amount (so x-c is already settled), and for each amount try every coin. Coin-outer vs amount-outer both work for a min; the amount-outer loop is the usual write-up. Space: the 1D array of size amount+1 is already optimal; you cannot drop it to O(1) because every smaller remainder can be a predecessor.

## Why It Works

Optimal substructure: a cheapest combination for x has some last coin c, and the rest is a cheapest combination for x-c. Trying every c finds the best last coin. The inf sentinel stays in a cell that no coin can complete, and comparing against inf then mapping inf to -1 at the end is how impossibility is reported. Starting at 0, not inf, is mandatory: zero coins make amount 0.

## Walkthrough

coins = [3, 5], amount = 11, inf = 12. dp[0]=0; 1 and 2 stay 12. dp[3]=1, dp[4]=12, dp[5]=1, dp[6]=2 (3+3), dp[7]=12, dp[8]=2 (3+5), dp[9]=3 (3+3+3), dp[10]=2 (5+5), dp[11]=min(dp[8]+1, dp[6]+1)=3. Return 3 (5+3+3). If amount were 7, dp[7] would still be 12, so return -1.

## Complexity

Time: O(n * amount)

Space: O(amount)

## Alternative Approaches

BFS from 0 adding one coin per layer finds the same minimum depth and can be faster when the answer is a small number of coins. DFS + memo on remaining amount is the recursive form of the same DP.

## Edge Cases

- amount = 0 returns 0
- No coin divides a remainder, answer -1
- A coin larger than amount is simply skipped
- One coin equal to amount returns 1

## Common Mistakes

- Initializing dp with 0 instead of inf, so min never updates off the zeros
- Returning 0 when the amount is impossible because leftover inf was never mapped to -1
- Using a 0/1 inner loop that treats each coin as usable only once
- Greedy 'always take the largest coin' which fails on many denominations

## Interview Takeaway

Coin change (min coins) is unbounded knapsack: dp[0]=0, everything else inf, dp[x]=min(dp[x-c]+1).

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
