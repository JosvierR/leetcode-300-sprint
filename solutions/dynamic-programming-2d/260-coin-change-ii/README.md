# 260. Coin Change II

LeetCode: https://leetcode.com/problems/coin-change-ii/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You have unlimited coins of given denominations. Count how many unordered combinations sum to amount. Order does not matter: 1+2 and 2+1 are the same combination.

## Pattern Recognition

Unbounded knapsack for combinations. Loop coins in the outer loop so each denomination is considered in a fixed order and permutations collapse into one count.

## Brute Force Approach

Recurse remaining amount and start-index into coins (to keep combinations ordered). Without memo, exponential.

### Complexity

Time: O(amount^{len(coins)})

Space: O(amount)

## Optimal Approach

State: ways[cap] = combinations that sum to cap using coins processed so far. Transition: for each coin, for cap from coin to amount, ways[cap] += ways[cap-coin] (use one more of this coin; unbounded because we iterate cap upward). Base: ways[0] = 1. Order: coins outer, capacity inner ascending. Space: O(amount). Swapping the loops counts permutations instead.

## Why It Works

Outer coin order imposes a canonical sequence (all 1s before all 2s before all 5s, say). Each combination is generated once along that sequence. Inner ascending capacity lets the same coin be reused, which is what unlimited supply means.

## Walkthrough

amount=4, coins=[1, 2, 3]. After 1s: ways=[1, 1, 1, 1, 1]. After 2s: cap2 -> 2, cap3 -> 2, cap4 -> 3. After 3s: cap3 -> 3, cap4 -> 4. Four combinations: 1+1+1+1, 1+1+2, 2+2, 1+3.

## Complexity

Time: O(len(coins)*amount)

Space: O(amount)

## Edge Cases

- amount 0: 1 (take nothing).
- No coin can form the amount: 0.
- A coin larger than amount is simply skipped.

## Common Mistakes

- Looping amount outer and coins inner: that counts ordered sequences (permutations).
- Iterating cap downward with unlimited coins, which forbids reusing a coin.
- Confusing with Coin Change I (min number of coins, not number of combinations).

## Interview Takeaway

Coin Change II: coins outer for combinations, capacity upward for unbounded reuse.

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
