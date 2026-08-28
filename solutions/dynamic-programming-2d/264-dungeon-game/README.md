# 264. Dungeon Game

LeetCode: https://leetcode.com/problems/dungeon-game/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A knight walks only right or down through a dungeon. Each cell adds (orb) or subtracts (trap) health. Health must stay at least 1 after every cell, including the start and the princess cell. Return the minimum initial health that makes some path survivable.

## Pattern Recognition

Grid DP computed from the princess backward. Forward min-path-sum fails because a large orb later cannot rescue an earlier death; you must track health needed, not health gained.

## Brute Force Approach

Try every path, simulate health, track the lowest point, convert to required start HP. Exponential paths.

### Complexity

Time: O(2^{m+n} * (m+n))

Space: O(m+n)

## Optimal Approach

State: need[c] after processing cell (r, c) is the min HP you must have BEFORE entering that cell in order to reach the princess. Transition: required = min(need_down, need_right) - dungeon[r][c], then max(1, required). If the cell is a big orb, required clamps to 1: you never enter with 0 or negative HP. Base: a sentinel of 1 'after' the princess (need[cols-1]=1 below the last row) so the princess cell itself uses max(1, 1 - dungeon[last]). Right/bottom padding is inf so the last row/column only look at the legal neighbor. Order: bottom-right to top-left. Space: one row plus a right sentinel.

## Why It Works

The constraint is a floor at 1 on every prefix of a path. Working backward converts that into a local rule: given how much HP the next cell demands, this cell must supply the difference, but never asks you to start at 0. Forward totals mix 'how bad it got' with 'how much you gained later' and pick the wrong path. The DAG still has only two exits per cell, so min of the two future demands is exact.

## Walkthrough

dungeon=[[-2, -3], [1, -5]]. Princess -5 needs max(1, 1-(-5))=6 on entry. Cell 1: -3 needs max(1, 6-(-3))=9. Cell 1,0: 1 needs max(1, 6-1)=5. Start -2 needs max(1, min(9, 5)-(-2))=7. Start 7: 5 after first cell, go down to 6, then -5 to 1. Going right first dies.

## Complexity

Time: O(m*n)

Space: O(n)

## Edge Cases

- Single cell: max(1, 1 - dungeon[0][0]).
- All positive orbs: answer 1 (you can enter everywhere with 1 and never drop below 1).
- A lethal cell in the only corridor forces a large start HP.

## Common Mistakes

- Running ordinary min-path-sum from the start (ignores the floor-at-1 constraint).
- Allowing HP 0; the knight dies at 0.
- Filling top-left first so future demands are unknown.

## Interview Takeaway

Dungeon HP is backward DP: need = max(1, next_need - cell), start from the princess.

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
