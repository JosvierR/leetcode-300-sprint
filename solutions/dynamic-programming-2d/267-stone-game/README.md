# 267. Stone Game

LeetCode: https://leetcode.com/problems/stone-game/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Even number of stone piles in a row. Alice and Bob take turns removing a pile from either end. Alice starts. Both play optimally. Return whether Alice gets strictly more stones.

## Pattern Recognition

Interval game DP. dp[i][j] is the extra stones the player about to move can force over the opponent on piles[i..j]. Taking an end flips the sign of the leftover interval.

## Brute Force Approach

Recurse both ends at every turn. Exponential. With memo on (i, j, whose turn) it is O(n^2).

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i][j] = maximum score difference (current player minus opponent) on the closed interval i..j. Transition: dp[i][j] = max(piles[i] - dp[i+1][j], piles[j] - dp[i][j-1]). The subtraction is the opponent becoming the 'current' player on the leftover interval. Base: dp[i][i] = piles[i] (take the only pile). Order: increasing interval length. Alice wins if dp[0][n-1] > 0. On this specific problem piles.length is even and Alice can always pick the better of the two colorings (odd vs even indices), so the DP always returns True; we still compute it because the same table is the template for Stone Game II/III.

## Why It Works

The position is fully described by the remaining interval and whose turn it is. Encoding 'whose turn' as a sign flip (minus the opponent's best difference) keeps one table. Because Alice can always answer so that she takes all of the richer checkerboard color (every other pile), her difference is positive whenever totals are not equal; the constraints make a tie impossible in spirit of the problem, and the DP confirms a positive difference. Implementing the table teaches the interval recurrence used later.

## Walkthrough

piles=[3, 9, 1, 2]. Length 1: [3, 9, 1, 2]. Length 2: 3 vs 9 -> 6; 9 vs 1 -> 8; 1 vs 2 -> 1. Length 3: for [3,9,1], max(3-8, 1-6)=max(-5,-5)=-5; similar for [9,1,2]. Full: max(3 - dp[1][3], 2 - dp[0][2]). Alice takes 2 then can answer toward 9; difference is positive, return True. (Alice 9+2=11, Bob 3+1=4.)

## Complexity

Time: O(n^2)

Space: O(n^2)

## Alternative Approaches

Shortcut return True is accepted on LeetCode for the original constraints (Alice always has a strictly winning strategy on even-length strictly-positive piles that are not a total-tie odd/even split). Prefer the DP in interviews so you can extend it.

## Edge Cases

- Two piles: Alice takes the larger, always wins unless equal (still >=, problem asks strictly more; equal would be False, but equal pair is rare under the 'Alice wins' folklore).
- All piles equal: difference 0, DP returns False; the famous 'always True' shortcut assumes Alice can force a strict win, which fails on a total tie.

## Common Mistakes

- Returning True blindly without noticing equal piles make a draw.
- Filling dp[i][j] as a sum instead of a difference, then comparing to total/2 with an off-by-one on whose stones.
- Using the wrong opponent interval (i+1, j-1) as if both ends were taken in one turn.

## Interview Takeaway

Stone Game interval DP: difference = max(end - opponent_difference on the rest).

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
