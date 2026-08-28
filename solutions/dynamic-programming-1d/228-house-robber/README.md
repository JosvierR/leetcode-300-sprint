# 228. House Robber

LeetCode: https://leetcode.com/problems/house-robber/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Houses sit in a line, each holding some cash. Robbing two neighbors alerts the police. Pick a subset with no two adjacent houses that maximizes the total.

## Pattern Recognition

Classic 'take or skip' DP on a line. The adjacency constraint means the decision at house i only depends on the best totals for the prefixes ending just before i and two before i.

## Brute Force Approach

Recurse down the houses: skip i, or take i and skip i+1. Without memo the tree is exponential. You can also generate all 2^n subsets and reject those with an adjacent pair.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: after processing the first i houses, prev1 is the best total using that prefix and prev2 is the best total using the prefix of length i-1. Equivalently dp[i] = max money from nums[:i]. Transition: skip the current house (keep prev1) or take it (prev2 + value). Base: empty prefix is 0, so both rollers start at 0. Traversal: left to right through the houses. Space: two integers; the full dp array is unnecessary.

## Why It Works

An optimal plan either includes house i or it does not. If it includes i, it cannot include i-1, so it is optimal-on-the-prefix-before-i-1 plus nums[i]. If it excludes i, it is already optimal on the prefix through i-1. Those two options cover every feasible plan. The max of them is therefore optimal for the longer prefix.

## Walkthrough

nums = [6, 2, 8, 3, 9]. Start prev2=0, prev1=0. 6: max(0, 0+6)=6, rollers (0, 6). 2: max(6, 0+2)=6, rollers (6, 6). 8: max(6, 6+8)=14, rollers (6, 14). 3: max(14, 6+3)=14, rollers (14, 14). 9: max(14, 14+9)=23, rollers (14, 23). Return 23, from houses 6, 8, and 9 (indices 0, 2, 4).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Explicit dp[i] = max(dp[i-1], dp[i-2] + nums[i]) with dp[0]=nums[0], dp[1]=max(nums[0], nums[1]). Same answer, O(n) extra space.

## Edge Cases

- A single house: take it
- Two houses: take the larger
- A long run of zeros mixed with one large house

## Common Mistakes

- Using dp[i-1] + nums[i] instead of dp[i-2] + nums[i] (adjacent take)
- Off-by-one on whether dp[i] means 'ending at i' or 'using the first i houses'
- Initializing the first two houses incorrectly when writing an explicit array

## Interview Takeaway

House robber is take-or-skip: dp[i] = max(skip = dp[i-1], take = dp[i-2] + nums[i]).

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
