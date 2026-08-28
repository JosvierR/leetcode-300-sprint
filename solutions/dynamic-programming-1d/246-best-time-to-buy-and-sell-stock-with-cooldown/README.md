# 246. Best Time to Buy and Sell Stock with Cooldown

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You may buy and sell a stock as many times as you like, but after every sell you must sit out the next day (cooldown). You hold at most one share. Maximize profit.

## Pattern Recognition

State machine DP with three labels: hold (have a share), sold (just sold today, cooldown tonight), rest (flat, allowed to buy tomorrow). Transitions are the legal actions; yesterday's triple must be snapshotted so a sell cannot buy on the same day.

## Brute Force Approach

DFS on (index, holding, cooldown flag). Exponential without memo. Memo on those three coordinates is O(n) states and is the recursive form of the machine below.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State after considering a prefix of days: hold, sold, rest as defined above. Transition on price: hold = max(stay holding, buy from rest: prev_rest - price); sold = sell today: prev_hold + price; rest = max(stay resting, enter rest from yesterday's sold). Base: hold = -inf (cannot hold a share you never bought), sold = 0, rest = 0. Traversal: left to right, one price at a time, always from the previous day's triple. Space: O(1) three integers. An array dp[i][3] is the unrolled form. Answer max(sold, rest); ending in hold means you never sold the last share, which cannot beat selling it.

## Why It Works

The cooldown is a one-day delay between a sell and the next buy. Encoding that delay as its own sold state makes an illegal rest->buy-from-sold-same-day transition impossible: buy only reads rest, and rest only absorbs sold on the next iteration. Each state stores the best profit of all histories that currently sit in that label, which is enough by optimal substructure of the machine.

## Walkthrough

prices = [2, 6, 1, 7]. Start hold=-inf, sold=0, rest=0. After 2: hold=max(-inf, 0-2)=-2, sold stays a sentinel (sold a share we never held), rest=0. After 6: hold=-2, sold=-2+6=4, rest=0. After 1: hold=max(-2, 0-1)=-1 (rebuy cheaper from rest), sold=-1, rest=max(0, 4)=4 (cooldown after the 4-profit sale). After 7: hold=-1, sold=-1+7=6, rest=4. Return max(6, 4)=6 (buy at 1, sell at 7). Buying at 2 and selling at 6 is only 4, and cooldown blocks buying the 1 the next day.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

dp[i][holding] with an extra cooldown boolean, or rest[i] = max(rest[i-1], sold[i-1]). Same O(n).

## Edge Cases

- Length 1: profit 0
- Strictly decreasing: never buy, profit 0
- A dip that is the cooldown day after a sell: you cannot buy that dip

## Common Mistakes

- Reusing today's sold as the source of a same-day buy (no snapshot)
- Only two states hold/cash as in stock II, which ignores the cooldown
- Returning hold as a candidate answer

## Interview Takeaway

Cooldown stock is a 3-state machine: hold, sold, rest; buy only from rest, and snapshot yesterday.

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
