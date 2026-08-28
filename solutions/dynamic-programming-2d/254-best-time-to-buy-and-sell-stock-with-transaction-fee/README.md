# 254. Best Time to Buy and Sell Stock with Transaction Fee

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You may buy and sell the stock as many times as you like, but every completed sale pays a fixed fee. You never hold more than one share. Return the maximum net profit.

## Pattern Recognition

Two-state stock DP: cash (not holding) and hold (holding one share). The fee is charged on the sell transition so you do not pay it on a buy that never sells.

## Brute Force Approach

Recurse on day and holding flag, try buy / sell / skip. Exponential without memo; with memo it is O(n) states.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State after considering prices[:i]: cash = best profit with no share, hold = best profit while holding a share (usually negative early on). Transition: next_cash = max(stay cash, sell = hold + price - fee); next_hold = max(stay hold, buy = cash - price). Use snapshots so one day does not sell and rebuy from the same update. Base: cash=0, hold=-prices[0]. Order: left to right. Space: two integers.

## Why It Works

At each price the optimal strategy is either idle or a single buy/sell. Charging the fee only when converting hold -> cash means a leftover hold at the end is never forced into a fee-paying sale. Independent snapshots keep the two transitions from sharing a share on the same day in a way that would skip the fee incorrectly; selling then buying the same day is dominated because you pay the fee for zero net position.

## Walkthrough

prices=[2, 7, 1, 8], fee=2. Start cash=0, hold=-2. Price 7: sell  -2+7-2=3, cash=3; hold stays -2 (buying at 7 from cash 0 is worse). Price 1: cash stays 3; buy 3-1=2, hold=max(-2, 2)=2. Price 8: sell 2+8-2=8, cash=8. Answer 8 (buy 2 sell 7, buy 1 sell 8, fees 4, gross 12).

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Fee larger than every uptick: answer 0 (never sell).
- Single day: cannot complete a trade, answer 0.
- Strictly decreasing prices: answer 0.

## Common Mistakes

- Subtracting the fee on buy instead of sell (or twice).
- Updating cash then hold from the new cash without realizing same-day sell+buy pays an extra fee; snapshots avoid the debate.

## Interview Takeaway

Fee-stock DP is two scalars: sell into cash with -fee, buy into hold with -price.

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
