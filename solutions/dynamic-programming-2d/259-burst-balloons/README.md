# 259. Burst Balloons

LeetCode: https://leetcode.com/problems/burst-balloons/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Balloons sit in a row, each with a number. Bursting one scores the product of its neighbors' numbers at that moment (missing ends count as 1) and the row closes the gap. Choose a burst order that maximizes the total score.

## Pattern Recognition

Interval DP. Reverse the timeline: decide which balloon in an open interval (left, right) is burst last. Then the two sub-intervals are independent, and the last burst always sees the still-alive walls left and right.

## Brute Force Approach

Try every permutation of burst order, resimulate the array each time. n! orders.

### Complexity

Time: O(n! * n)

Space: O(n)

## Optimal Approach

Pad the row with virtual 1s: balloons = [1] + nums + [1]. State: dp[left][right] = max coins from bursting every balloon strictly between left and right, with balloons[left] and balloons[right] still alive as walls. Transition: for last in (left, right), coins = balloons[left]*balloons[last]*balloons[right] + dp[left][last] + dp[last][right]. Take the max over last. Base: gap=1 (adjacent walls, empty interior) stays 0. Order: increasing gap = right-left, so both subintervals are shorter and already known. Answer dp[0][n+1] after padding.

## Why It Works

The last balloon burst inside (left, right) is the only one that still sees both walls. Everything burst before it lives entirely in (left, last) or (last, right), and those regions never interact because last is still standing until the very end of this interval. Enumerating last therefore partitions the problem without missing an order. Padding 1s makes the real ends ordinary walls so the same formula applies at the boundaries.

## Walkthrough

nums=[4, 2], padded [1, 4, 2, 1]. Length-2 interiors: burst 4 between 1 and 2 scores 8; burst 2 between 4 and 1 scores 8. Full interval (0, 3): last=4 scores 1*4*1 + 0 + 8 = 12; last=2 scores 1*2*1 + 8 + 0 = 10. Best 12 (burst 2 first for 8, then 4 against the two 1s for 4).

## Complexity

Time: O(n^3)

Space: O(n^2)

## Alternative Approaches

Top-down memo on (left, right) with the same last-burst loop. Same O(n^3). Do not sort or greedy-pick the largest balloon; local products depend on who remains.

## Edge Cases

- Single balloon: score is 1 * val * 1.
- All ones: every product is 1, order does not matter.
- Empty nums: padded [1, 1], answer 0.

## Common Mistakes

- Thinking dp[i][j] bursts i and j themselves; the state is the open interval (left, right).
- Filling by index i, j increasing instead of by interval length, so subproblems are missing.
- Forgetting to pad the 1s, then special-casing the real ends.
- Using currently-adjacent neighbors as if bursting first, not last.

## Interview Takeaway

Burst balloons last-inside-(L,R): pad 1s, length order, last burst scores walls * last.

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
