# 269. Ones and Zeroes

LeetCode: https://leetcode.com/problems/ones-and-zeroes/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You have a list of binary strings and budgets m zeros and n ones. Choose the largest subset of strings whose total '0' count is <= m and total '1' count is <= n.

## Pattern Recognition

0/1 knapsack with two capacities. Each string is an item with weight (zeros, ones) and value 1. Roll both dimensions backward so a string is used at most once.

## Brute Force Approach

Try include/exclude each string, prune when budgets go negative. 2^len(strs).

### Complexity

Time: O(2^{len(strs)})

Space: O(len(strs))

## Optimal Approach

State: best[z][o] = largest subset size using at most z zeros and o ones from strings processed so far. Transition: for each string with (zeros, ones), for z from m down to zeros, o from n down to ones: best[z][o] = max(best[z][o], 1 + best[z-zeros][o-ones]). Base: all zeros. Order: items outer, both capacities descending. Space: O(m*n) after dropping the item index.

## Why It Works

Each string is taken or not, like a 0/1 item. Two independent weight axes (zeros and ones) just make the knapsack table 2-D. Descending loops freeze the 'without this string' values so we cannot pick the same string twice in one round.

## Walkthrough

strs=['10', '0', '1'], m=1, n=1. '10' fills best[1][1]=1. '0' sets best[1][0]=1, best[1][1] stays 1. '1' sets best[1][1] = max(1, 1+best[1][0]) = 2. Answer 2 (take '0' and '1', not the combined '10').

## Complexity

Time: O(len(strs)*m*n)

Space: O(m*n)

## Edge Cases

- A string that needs more than m zeros or n ones is skipped by the loop bounds.
- m=0 and n=0: only empty strings (none here) would count; answer 0 for nonempty bits.
- All strings identical: you still cannot exceed the budgets.

## Common Mistakes

- Iterating z and o upward, which reuses a string like unbounded knapsack.
- Counting characters once globally instead of per string.
- Maximizing total characters instead of number of strings.

## Interview Takeaway

Ones and zeroes: 0/1 knapsack on two budgets, both loops run backward.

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
