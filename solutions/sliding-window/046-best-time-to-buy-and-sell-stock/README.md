# 046. Best Time to Buy and Sell Stock

LeetCode: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

Difficulty: Easy

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Daily prices arrive left to right. You may buy once and sell once on a later day. Return the largest profit that one trade can make, or zero if every later price is worse.

## Pattern Recognition

Treat the scan as a window whose right end is always 'today' and whose left end is the cheapest day seen so far. A new price enters on the right. If it is a new minimum, the old left bound leaves forever and the window restarts at that cheaper buy. The window is always valid because the tracked min is from an earlier or equal index, so the sell is never before the buy.

## Brute Force Approach

For every buy index i, try every sell index j > i and keep the maximum prices[j] - prices[i]. That compares every ordered pair.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Walk the array once. Keep min_price, the lowest value that has entered so far, and best, the best profit from selling at any day already visited. For each new price: it enters as today's candidate sell. If it undercuts min_price, it becomes the new left bound and every older buy leaves the picture. Otherwise compute price - min_price and update best. No element is revisited.

## Why It Works

Any optimal buy must be the minimum on the prefix that ends at the optimal sell. Tracking the running min therefore never misses a better pair: if a later sell is the answer, the min already stored is the best buy for that sell. Resetting the min when a cheaper price arrives is safe because any future sale would rather buy at that new low than at an older, higher price.

## Walkthrough

prices = [9, 2, 8, 1, 7]. Start min_price = 9, best = 0. 9 enters: profit 0. 2 enters, becomes the new min; the window's left jumps from 9 to 2; profit 0. 8 enters: 8 - 2 = 6, best = 6. Window is [2, 8]. 1 enters and undercuts the min; 2 leaves; window restarts at 1; profit 0, best stays 6. 7 enters: 7 - 1 = 6, best stays 6. Answer 6 (buy at 2 sell at 8, or buy at 1 sell at 7).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Kadane on the adjacent differences (max subarray of daily changes) yields the same number, because a contiguous run of changes is exactly one buy at the start of the run and one sell at the end.

## Edge Cases

- A single price: no trade, profit 0.
- Strictly decreasing prices: every window profit is non-positive, answer 0.
- The minimum sits on the last day: it never becomes a successful buy.
- The maximum sits on the first day: it can only be a buy, never a sell.

## Common Mistakes

- Allowing a sell index before the buy, or resetting min after computing profit incorrectly.
- Returning the min-to-max of the whole array instead of a time-respecting pair.
- Trying to make two trades; this problem is one transaction only.

## Interview Takeaway

One-pass stock profit is a running window: right end = today, left end = min so far.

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
