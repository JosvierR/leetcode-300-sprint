# 245. Min Cost For Tickets

LeetCode: https://leetcode.com/problems/minimum-cost-for-tickets/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You travel on a given list of calendar days. A 1-day, 7-day, or 30-day pass can be bought on a travel day and covers a window of that length. Minimize the total money spent so every travel day is covered. Idle days need no ticket.

## Pattern Recognition

Calendar DP with three ticket durations. On a travel day the last purchase that covers it started 1, 7, or 30 days ago (or today, which is day-1 / day-7 / day-30 relative to the end of the pass). Non-travel days copy yesterday's cost.

## Brute Force Approach

From the next uncovered travel day, try buying each of the three passes and recurse. Memo on the index into days. Exponential without memo.

### Complexity

Time: O(3^n)

Space: O(n)

## Optimal Approach

State: dp[d] = min cost to cover all travel days among 1..d. Transition: if d is not a travel day, dp[d] = dp[d-1]. Else dp[d] = min(dp[d-1]+costs[0], dp[d-7]+costs[1], dp[d-30]+costs[2]), clamping the index at 0. Buying a 7-day pass that ends on d means the prefix through d-7 was already paid. Base: dp[0] = 0. Traversal: d from 1 to last travel day. Space: O(last day). You can store only 30 rolling days because a 30-day pass is the longest lookback.

## Why It Works

There is an optimal schedule whose last pass ends on or after the last travel day and starts on some travel day. Conditioning on that pass's duration lands on a strictly earlier prefix that is already optimal. Copying through idle days keeps the calendar index aligned without charging for staying home.

## Walkthrough

days = [1, 3, 8], costs = [2, 7, 15] (1-day, 7-day, 30-day). d=1 travel: min(2,7,15)=2. d=2 idle: 2. d=3 travel: min(dp[2]+2=4, dp[0]+7=7, 15)=4. d=4..7 idle: 4. d=8 travel: min(dp[7]+2=6, dp[1]+7=9, dp[0]+15=15)=6. Return 6 (three 1-day passes). A 7-day pass on day 1 would cover 1 and 3 but still need day 8, totaling 9.

## Complexity

Time: O(D)

Space: O(D)

## Alternative Approaches

DP over the n travel days: for each i, binary-search the last day not covered by a pass bought at i, O(n log n). Same idea, indexed by trip number instead of calendar day.

## Edge Cases

- One travel day: min of the three pass prices (usually the 1-day)
- Travel days packed inside 7 days: a single 7-day pass may beat seven 1-days
- days spanning more than 30: a 30-day pass can cover a dense month

## Common Mistakes

- Charging idle days as if they needed a ticket
- Using day-7 without max(0, ...) and indexing negative
- DP only on travel indices but then subtracting 7 calendar days instead of finding the previous uncovered travel index

## Interview Takeaway

Ticket DP: on a travel day take min of 1/7/30 lookbacks; idle days copy yesterday.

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
