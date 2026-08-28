# 270. Profitable Schemes

LeetCode: https://leetcode.com/problems/profitable-schemes/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

There are several crimes. Crime i needs group[i] members and yields profit[i]. You have n members total; each member is used in at most one crime of a scheme. A scheme is any subset of crimes (including none) whose profits sum to at least minProfit and whose members sum to at most n. Count schemes modulo 10^9+7.

## Pattern Recognition

0/1 knapsack with two coupled capacities: members used and profit earned. Profit is capped at minProfit because anything at or above is already 'good enough' and we only need the count. Rolling the crime index keeps a 2-D table (members, capped_profit).

## Brute Force Approach

For each crime include/exclude, track leftover members and profit. 2^{number of crimes}.

### Complexity

Time: O(2^{len(group)})

Space: O(len(group))

## Optimal Approach

3-D picture: dp[k][members][p] = ways using a subset of the first k crimes, exactly 'members' people, and profit min(actual, minProfit) = p. Transition: skip crime k (copy) or take it if members>=group[k], adding into p' = min(minProfit, p + profit[k]). Base: dp[0][0][0] = 1 (empty scheme). Order: crimes as stages; for a rolling implementation copy the table (or iterate members descending) so each crime is 0/1. Answer: sum_members dp[len][members][minProfit] mod 10^9+7. Capping profit collapses every profitable total into one bucket so the p dimension stays minProfit+1 instead of sum(profit).

## Why It Works

Subsets of crimes are 0/1 items. Two resource axes (people, profit) are independent weights. Once profit hits minProfit, extra profit does not change 'is profitable', so those states may merge; that is why we clamp. The empty subset is counted when minProfit==0 because base state (0 members, 0 profit) already sits in the capped bucket. Copying the table before applying a crime is the safest 0/1 update: every addition reads the pre-crime counts only.

## Walkthrough

n=4, minProfit=2, group=[2, 2], profit=[1, 3]. Start schemes[0][0]=1. Crime A (2 people, profit 1): writes schemes[2][1]=1 (subset {A}). Crime B (2 people, profit 3): from empty, {B} lands in schemes[2][2]; from {A}, {A,B} lands in schemes[4][2]. Sum at profit bucket 2: 1+1=2. Empty and {A} stay at profit 0 and 1, not counted.

## Complexity

Time: O(len(group) * n * minProfit)

Space: O(n * minProfit)

## Alternative Approaches

In-place reverse loops on members (and on profit if source and dest share a row) avoid the extra copy. 3-D array dp[k][members][p] is the clearest interview drawing before compressing k.

## Edge Cases

- minProfit 0: include the empty scheme; answer is all subsets that fit in n members.
- A crime needing more than n people is never taken.
- Zero-profit crimes still consume members and multiply subset counts.
- Need modulo at every addition; the count can exceed 32-bit.

## Common Mistakes

- Not capping profit, then either TLE on a huge third dimension or missing states.
- Unbounded update (iterating members upward in place) so one crime is used twice.
- Forgetting mod 10**9+7.
- Only looking at schemes[n][minProfit] instead of summing every member count 0..n.
- Excluding the empty scheme when minProfit is 0.

## Interview Takeaway

Profitable schemes: 0/1 knapsack on (members, profit capped at minProfit), then sum the cap bucket.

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
