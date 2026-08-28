# 249. Best Time to Buy and Sell Stock IV

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/

Difficulty: Hard

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

At most k buy/sell transactions, one share at a time, sell before the next buy. Maximize profit. When k is huge the cap disappears and the problem collapses to unlimited trades (stock II).

## Pattern Recognition

General k-transaction state machine: buy[t] and sell[t] for t = 1..k. The important interview optimization: if k >= n//2 you cannot actually complete more than n//2 trades (each needs a buy day and a later sell day), so switch to the uphill-sum of stock II instead of an O(kn) loop.

## Brute Force Approach

DFS on (day, remaining transactions, holding). Exponential. The split-the-array-into-k-segments view is O(k n^2) if each segment runs Kadane, which is the slow DP some people write first.

### Complexity

Time: O(k * n^2)

Space: O(k n)

## Optimal Approach

If k == 0 or there are no prices, profit is 0. If k >= n//2, return the stock-II uphill sum. Otherwise: State: buy[t] = best profit after the t-th buy on the prefix so far; sell[t] after the t-th sell. Transition for each price, t from 1 to k: buy[t] = max(buy[t], sell[t-1] - price); sell[t] = max(sell[t], buy[t] + price). sell[0] stays 0 (no completed trade). Base: buy[*] = -inf, sell[*] = 0. Traversal: days outer, transaction index inner. Using the just-updated buy[t] for sell[t] on the same day is the usual same-day no-op. Space: two arrays of length k+1. Answer sell[k] (using fewer than k trades is already folded in because extra t layers can stay at 0).

## Why It Works

The t-th buy can only be funded by a completed (t-1)-st sell, which is the sell[t-1] - price edge. The t-th sell closes that buy. Taking max with the stored state is 'skip this day for this t'. When k is at least n//2, the transaction cap is not binding: an optimal unlimited plan never needs more than one trade per adjacent ascent, and there are at most n-1 ascents and at most n//2 non-overlapping buy/sell pairs. Falling back to summing those ascents is therefore exact and avoids a large k.

## Walkthrough

k = 2, prices = [1, 4, 2, 6] (n//2 = 2, k is not greater, so run the arrays). t=1,2; buy=[-inf,-inf,-inf], sell=[0,0,0]. price 1: buy[1]=-1, sell[1]=0; buy[2]=-1, sell[2]=0. price 4: buy[1]=-1, sell[1]=3; buy[2]=-1, sell[2]=3. price 2: buy[1]=-1, sell[1]=3; buy[2]=1, sell[2]=3. price 6: buy[1]=-1, sell[1]=5; buy[2]=1, sell[2]=7. Return 7. If k were 100 with n=4, k >= 2, so we would instead add 3 + 4 = 7 directly as unlimited trades.

## Complexity

Time: O(n) when k >= n//2, else O(k n)

Space: O(k)

## Alternative Approaches

dp[t][i] = max profit using at most t trades on prices[:i], with a rest-day max-hold helper. O(k n) too. The two rolling arrays above are the compressed form.

## Edge Cases

- k = 0 or empty prices: 0
- k = 1: reduces to one-transaction stock I (best single valley-peak)
- k huge: must take the unlimited shortcut both for speed and for matching stock II
- All decreasing: 0 for any k

## Common Mistakes

- Skipping the k >= n//2 shortcut and TLE'ing on large k
- Updating t from k down to 1 without copying old states, which can reuse a sale twice in one day incorrectly depending on layout; the 1..k order with sell[t-1] is the safe one
- Using buy[t] = max(buy[t], -price) for t>1, which forgets that the second buy is paid from prior profit
- Returning buy[k] or sell[0]

## Interview Takeaway

Stock IV: if k >= n//2 do unlimited uphills; else DP buy[t]/sell[t] for t=1..k from previous sells.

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
