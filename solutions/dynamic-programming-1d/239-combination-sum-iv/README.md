# 239. Combination Sum IV

LeetCode: https://leetcode.com/problems/combination-sum-iv/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Count ordered sequences of numbers from nums that sum to target. Order matters: (1,3) and (3,1) are two different sequences. Numbers may be reused freely.

## Pattern Recognition

Unbounded knapsack that counts permutations, not combinations. The giveaway is 'order matters'. Loop amounts in the outer loop and numbers in the inner loop so that different last elements create different sequences.

## Brute Force Approach

Recurse on remaining target, trying every number as the next term. Memo on remaining amount turns this into the same DP. Generating combinations and then multiplying by permutations of duplicates is messier than counting permutations directly.

### Complexity

Time: O(n^{target/min(nums)})

Space: O(target)

## Optimal Approach

State: dp[x] = number of ordered sequences that sum to x. Transition: dp[x] += dp[x - value] for every value <= x. Reading this as 'sequences of sum x that end with value'. Base: dp[0] = 1, one empty sequence. Traversal: for total from 1 to target, for each value in nums. Amount-outer is mandatory for permutations. (If you swapped the loops you would count combinations, like coin-change-2.) Space: O(target). The array cannot shrink because every smaller sum is a prefix of some sequence.

## Why It Works

Every non-empty sequence has a last value. Summing dp[x-value] over choices of that last value counts each sequence once. dp[0]=1 seeds the one-element sequences. Because the inner loop runs for every total, a sequence is built left-to-right in any order of values, which is why (1,3) and (3,1) both appear.

## Walkthrough

nums = [1, 3], target = 4. dp[0]=1. dp[1]=dp[0]=1 -> [1]. dp[2]=dp[1]=1 -> [1,1]. dp[3]=dp[2]+dp[0]=2 -> [1,1,1] and [3]. dp[4]=dp[3]+dp[1]=3 -> [1,1,1,1], [1,3], [3,1]. Return 3. [3,1] and [1,3] are both present; [1,1,3] would overshoot 4 so it is not a fourth way.

## Complexity

Time: O(n * target)

Space: O(target)

## Alternative Approaches

Top-down memo on remaining target with a loop over nums as the next choice. Same counts.

## Edge Cases

- target = 0 is 1 (empty sequence); constraints usually start at 1, but dp[0]=1 is still the seed
- A number larger than target is skipped
- nums containing 1 makes every target reachable

## Common Mistakes

- Swapping the loops and counting combinations instead of permutations
- Forgetting dp[0]=1, which zeros the entire array
- Deduplicating sequences as sets, which contradicts 'order matters'

## Interview Takeaway

Combination Sum IV is permutation-complete unbounded DP: amount outer, nums inner, dp[0]=1.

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
