# 247. Best Time to Buy and Sell Stock II

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Unlimited buy/sell of one share at a time, no cooldown, no fee. Maximize profit. You may complete as many transactions as you want, but you must sell before buying again.

## Pattern Recognition

Two equivalent views. Greedy: every uphill adjacent difference is a profitable micro-trade, and chaining them equals one buy at the valley and sell at the peak. DP: two states hold and cash.

## Brute Force Approach

DFS choosing buy/sell/skip at each day with a holding flag. Memo is O(n). Trying every pair of cut points to split into k transactions is unnecessary once you see unlimited k.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

Implemented: scan adjacent pairs and add prices[i]-prices[i-1] whenever it is positive. That is the sum of every uphill edge. DP twin: cash = max(cash, hold + price), hold = max(hold, cash - price), with cash=0 and hold=-inf, left to right. The two are equal because an optimal DP plan sells every ascent and never holds through a drop. Base of greedy: profit 0. Base of DP: cash 0, hold -inf. Traversal: i from 1 to n-1. Space O(1).

## Why It Works

If a price sequence goes a < b < c, (b-a)+(c-b) = c-a, so summing adjacent gains matches a single valley-to-peak sale. If it goes a > b, that edge is skipped; you would never buy at a to sell at b. Therefore summing the positive edges captures every useful transaction and nothing else. The hold/cash machine reaches the same number because its optimal policy is exactly 'buy on up, sell before down'.

## Walkthrough

prices = [3, 1, 4, 2, 6]. 3->1 drop, add 0. 1->4 add 3. 4->2 drop. 2->6 add 4. Profit 7. Same as buy at 1 sell at 4, buy at 2 sell at 6. Hold/cash: after 3, hold=-3 cash=0; after 1, hold=-1 cash=0; after 4, hold=-1 cash=3; after 2, hold=-1 cash=3; after 6, cash=7.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Explicit state machine: cash, hold updated from the previous day. Prefer that write-up if the interviewer is steering toward stock III/IV. The uphill sum is the fastest to code for this problem alone.

## Edge Cases

- Monotone decreasing: 0
- Monotone increasing: last - first, equal to the sum of all adjacent diffs
- One price: 0

## Common Mistakes

- Thinking you may hold two shares
- Skipping a small uphill because a later peak looks better; with unlimited trades you should take both
- Applying a cooldown or a two-transaction cap from a sibling problem

## Interview Takeaway

Stock II is sum of uphill edges; the hold/cash machine is the same policy written as DP.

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
