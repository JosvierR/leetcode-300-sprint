# 268. Stone Game II

LeetCode: https://leetcode.com/problems/stone-game-ii/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Piles in a row, taken from the left prefix only. Start with M=1. On a turn you take the first X piles where 1 <= X <= 2M, then M becomes max(M, X). Both play optimally. Return how many stones Alice (first) gets.

## Pattern Recognition

Game DP on (index, M) with suffix sums. The current player maximizes their stones, which equals remaining_suffix minus the opponent's best from the resulting state.

## Brute Force Approach

Recurse every legal X at every (index, M). Branching factor 2M, exponential without memo.

### Complexity

Time: O(n * 2^n)

Space: O(n)

## Optimal Approach

Precompute suffix[i] = piles[i] + ... + piles[n-1] (stones left if we start at i). State: best(i, M) = stones the player to move can obtain from piles[i:] with parameter M. Transition: for X in 1..2M, opponent = best(i+X, max(M, X)); we get suffix[i] - opponent; take the X that maximizes our stones (equivalently minimizes opponent). Base: if 2M >= remaining piles, take them all (suffix[i]). If i>=n, 0. Order: memoized recursion; dependencies go to larger i. Alice's answer is best(0, 1). Space: O(n^2) states because M never exceeds n.

## Why It Works

The remaining piles are always a suffix, and M is a small integer, so (i, M) is a full description. Stones are zero-sum on the leftover suffix: maximizing self is minimizing the opponent's best(i', M'). When 2M covers the suffix, greedily taking everything is forced-optimal because the opponent would never get another turn.

## Walkthrough

piles=[2, 7, 9, 4], suffix=[22, 20, 13, 4, 0]. Alice M=1, X=1 or 2. X=2: Bob faces [9, 4] with M=2, 2M>=2 so Bob takes 13, Alice 22-13=9. X=1: Bob faces [7,9,4] M=1 and can take two piles for 16, Alice would get 6. Alice chooses X=2 and scores 9.

## Complexity

Time: O(n^3)

Space: O(n^2)

## Edge Cases

- One pile: Alice takes it (2M>=1).
- M grows quickly; after a large X the rest is often taken in one gulp.

## Common Mistakes

- Letting X run past the remaining piles without a cap (harmless if you suffix-check, harmful if you index off the end).
- Returning the difference instead of Alice's raw stone count.
- Forgetting to update M to max(M, X).

## Interview Takeaway

Stone Game II: memo(i, M), take X in 1..2M, score = suffix[i] - opponent(i+X, max(M,X)).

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
