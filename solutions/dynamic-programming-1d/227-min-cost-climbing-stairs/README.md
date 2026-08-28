# 227. Min Cost Climbing Stairs

LeetCode: https://leetcode.com/problems/min-cost-climbing-stairs/

Difficulty: Easy

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Each stair i has a fee cost[i] that you pay when you leave it. You may start for free on stair 0 or stair 1, then hop one or two stairs at a time. The top is one step past the last stair. Return the cheapest total fee that reaches the top.

## Pattern Recognition

Min-cost path on a line with jumps of +1 and +2. The free starts at 0 and 1 are the two legal base positions; after that every arrival pays the fee of the stair it is leaving.

## Brute Force Approach

From each index recurse to i+1 and i+2, adding cost[i] on the way out, and take the min. Branching without memo is exponential, and overlapping subproblems (cheapest way to reach i) are obvious.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i] = cheapest cost to reach index i, where i == n is the top. You do not pay to stand on a stair; you pay cost[j] when you leave j toward i. Transition: dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2]). Base: dp[0] = dp[1] = 0, because either start is free. Traversal: i from 2 through n, left to right. Space: only dp[i-1] and dp[i-2] are needed, so two rolling integers.

## Why It Works

Any cheapest path to the top has a last paid stair, either n-1 or n-2. Those two candidates already store the cheapest way to have arrived there, so adding the leave-fee and taking min is optimal substructure. Starting both dp[0] and dp[1] at zero encodes the 'start on 0 or 1' rule without a special case later.

## Walkthrough

cost = [4, 1, 6, 3, 2], top is index 5. dp[0]=0, dp[1]=0. dp[2] = min(0+1, 0+4) = 1 (leave stair 1). dp[3] = min(1+6, 0+1) = 1 (leave stair 1, skip 2). dp[4] = min(1+3, 1+6) = 4 (leave stair 3). dp[5] = min(4+2, 1+3) = 4 (leave stair 3, skip 4). Return 4. One realizing path: start at 1 (pay 1), jump to 3 (pay 3), jump to the top.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Backward: dp[i] = cost[i] + min(dp[i+1], dp[i+2]) with dp[n]=0, then answer min(dp[0], dp[1]). Same O(n) time; the forward form above makes the free starts more obvious.

## Edge Cases

- Exactly two stairs: answer is min(cost[0], cost[1]), since you start on one and jump to the top
- A cheap last stair that you still skip because paying the previous two-step is better

## Common Mistakes

- Forcing a start only at index 0
- Paying cost[i] on arrival instead of on departure, which double-counts or misses the top
- Returning dp[n-1] instead of dp[n] (the top sits one past the last paid stair)

## Interview Takeaway

Min-cost climbing starts free at 0 or 1; dp[i] is min of leaving i-1 or i-2, and the answer is the top, not the last stair.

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
