# 248. Best Time to Buy and Sell Stock III

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/

Difficulty: Hard

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

At most two buy/sell transactions on a one-share inventory. A second buy may happen only after the first sell. Maximize profit; using zero or one transaction is allowed.

## Pattern Recognition

Four-state machine, one pair of (buy, sell) per transaction index. This is stock IV with k=2, unrolled so you can name the states buy1, sell1, buy2, sell2.

## Brute Force Approach

Split the timeline at every index i and run one-transaction Kadane (best profit) on prices[:i] and on prices[i:]. O(n^2) if each half is O(n), or O(n) if you precompute best-from-left and best-from-right. DFS with a remaining-k counter is the exponential version.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

State: buy1 = best profit after the first buy (typically negative); sell1 after completing the first sale; buy2 after the second buy (sell1 minus a later price); sell2 after the second sale. Transition, left to right, using the same day's price in order buy1 -> sell1 -> buy2 -> sell2: buy1 = max(buy1, -price); sell1 = max(sell1, buy1 + price); buy2 = max(buy2, sell1 - price); sell2 = max(sell2, buy2 + price). Using today's updated left state is safe: a buy and sell on the same day nets zero extra and is equivalent to skipping that transaction. Base: buys = -inf, sells = 0 (zero profit from unused sales). Space: four integers.

## Why It Works

Any plan uses 0, 1, or 2 transactions. The four states store the best prefix plan that currently sits at each of those milestones. Because a later transaction can only start from a completed earlier sale, feeding sell1 into buy2 sequences the two trades. Taking max with the previous value of each state is how 'do nothing today' stays available.

## Walkthrough

prices = [1, 4, 2, 6]. price 1: buy1=-1, sell1=0, buy2=-1, sell2=0. price 4: buy1=-1, sell1=3, buy2=-1, sell2=3. price 2: buy1=-1, sell1=3, buy2=1, sell2=3. price 6: buy1=-1, sell1=5, buy2=1, sell2=7. Return 7 (buy 1 sell 4 for 3, buy 2 sell 6 for 4).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Precompute best profit on the left of i and on the right of i, then max left[i]+right[i]. O(n) time, O(n) space, and a useful picture of the split. The four-state pass is tighter.

## Edge Cases

- Fewer than two uphill moves: the second pair stays at the one-trade profit or 0
- Strictly decreasing: 0
- The best plan uses only one trade; sell2 still tracks it because buy2/sell2 can no-op

## Common Mistakes

- Allowing a second buy before the first sell (using -price for buy2 instead of sell1 - price)
- Resetting sell2 from 0 every day instead of maxing with its history
- Thinking two transactions must be used even when one is better

## Interview Takeaway

Stock III is four rolling states: first buy, first sell, second buy, second sell.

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
