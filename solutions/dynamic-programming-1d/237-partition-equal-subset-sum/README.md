# 237. Partition Equal Subset Sum

LeetCode: https://leetcode.com/problems/partition-equal-subset-sum/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Split the array into two subsets with equal sums. Every element must go in one subset or the other, and the subsets must be disjoint and cover the array. Return whether such a split exists.

## Pattern Recognition

0/1 knapsack subset-sum. Equal partition is possible only when the total is even, and then only when some subset sums to total/2. Each number may be used at most once, so the inner amount loop walks backward.

## Brute Force Approach

Try all 2^n assignments of items to left or right and compare sums. Meet-in-the-middle on two halves is O(2^{n/2}) and still heavier than DP for the usual n<=200, sum<=2e4 constraints.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

If total is odd, return False. Target = total/2. State: reachable[t] is True iff some subset of the numbers processed so far sums to t. Transition: for each value, for amount from target down to value, reachable[amount] becomes True if reachable[amount - value] was already True. Walking downward makes sure each value is used at most once (the amount-value lookup still holds yesterday's set). Base: reachable[0] = True. Traversal: items outer, amounts inner backward. Space: one boolean array of size target+1; a 2D table of items vs amounts is the uncompressed form. Early exit when reachable[target] flips True.

## Why It Works

A partition exists exactly when a subset sums to half the total, because the complement automatically gets the other half. The 0/1 update is the subset-sum recurrence: take the number (need amount-value already possible without it) or skip it (amount already possible). Backward iteration is the standard trick that reuses one array without resurrecting the same item in the same pass.

## Walkthrough

nums = [3, 1, 4, 2, 2], total=12, target=6. Start reachable = {0}. 3: {0, 3}. 1: {0, 3, 1, 4}. 4: {0, 3, 1, 4, 7, 8, 5, 8} clipped to 6 -> {0,1,3,4,5}. 4+2 not yet. 2: 6-2=4 is True, so 6 becomes True. Return True (e.g. {2,4} and {3,1,2}).

## Complexity

Time: O(n * sum(nums))

Space: O(sum(nums))

## Alternative Approaches

Bitset shift (reachable |= reachable << value) is the same DP packed into bits; handy in Python, rarer on a whiteboard.

## Edge Cases

- Odd total: immediately False
- A single element equal to the rest combined (target equals that element)
- All zeros: total 0, target 0, reachable[0] is True
- One number larger than target: it can never be in a half, and the inner loop just skips it

## Common Mistakes

- Iterating amounts upward, which turns the 0/1 knapsack into unbounded (the same number is reused)
- Forgetting the odd-sum cutoff
- Using a set of reachable sums without capping at target, which wastes time on huge sums

## Interview Takeaway

Equal partition is subset-sum to total/2: 0/1 knapsack, backward inner loop, reachable[0]=True.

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
