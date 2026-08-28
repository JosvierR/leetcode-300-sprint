# 261. Target Sum

LeetCode: https://leetcode.com/problems/target-sum/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Prefix each number with + or -. Count assignments whose signed sum equals target.

## Pattern Recognition

Split into two bags: P (plus) and N (minus). P - N = target and P + N = total, so P = (total + target) / 2. Then it is a 0/1 subset-sum count (knapsack).

## Brute Force Approach

Recurse on index, add or subtract nums[i]. 2^n assignments.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: ways[cap] = number of subsets of the processed prefix that sum to cap. Transition: 0/1 knapsack, cap from subset down to num, ways[cap] += ways[cap-num]. Base: ways[0]=1. Reject if |target|>total or total+target is odd (P would not be integer). Order: each num once, capacity descending. Space O(subset). Zeros double ways[cap] (the zero can sit in P or N without changing the subset sum).

## Why It Works

Every sign pattern is a partition of the array. The two linear equations fix the plus-bag sum uniquely. Counting subsets with that sum is therefore equivalent to counting sign patterns. Descending capacity ensures each number is used at most once.

## Walkthrough

nums=[1, 1, 2], target=0. total=4, P=2. First 1: ways=[1, 1, 0]. Second 1: [1, 2, 1]. Then 2: ways[2]+=ways[0] -> 2. Two patterns: +1+1-2 and -1-1+2.

## Complexity

Time: O(n * sum(nums))

Space: O(sum(nums))

## Alternative Approaches

DP with offset: ways[i][sum+total] after i numbers. Clearer picture, O(n*total) space before rolling. Same idea.

## Edge Cases

- target larger in absolute value than the total: 0.
- total+target odd: 0.
- Zeros in nums: they double the count for every already-reachable sum.

## Common Mistakes

- Using unbounded (upward) knapsack so a number is reused.
- Forgetting the parity check and indexing a fractional P.
- Offset DP on all sums from -total..total but then mishandling the shift by total.

## Interview Takeaway

Target sum is subset-sum count: P = (total+target)/2, then 0/1 knapsack.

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
