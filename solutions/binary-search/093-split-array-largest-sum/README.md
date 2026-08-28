# 093. Split Array Largest Sum

LeetCode: https://leetcode.com/problems/split-array-largest-sum/

Difficulty: Hard

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Split an array into exactly k nonempty contiguous subarrays. Minimize the maximum subarray sum among those pieces. Same numeric shape as shipping packages: the 'capacity' is the allowed largest sum, and the 'days' are the allowed number of pieces.

## Pattern Recognition

Binary search on the minimized maximum. Search space [max(nums), sum(nums)]. Predicate: the array can be covered with at most k contiguous pieces each summing to <= mid (using extra pieces only when needed is fine because leftover budget can always split further, and we only care that k is sufficient). Monotonic: a larger limit never requires more pieces. This is the same binary-search-on-answer as sprint 092.

## Brute Force Approach

Recursively try every split position for k-1 cuts and track the best max-sum. Exponential, or O(n^2 k) with DP on prefix sums.

### Complexity

Time: O(n^2 * k)

Space: O(n*k)

## Optimal Approach

Identical loop to shipWithinDays: low bound is the heaviest element (a piece cannot be smaller than its largest value), high bound is the whole sum (k=1). Feasibility greedily starts a new piece when adding the next value would exceed mid. The smallest feasible mid is the minimized maximum.

## Why It Works

For a fixed limit, the fewest contiguous pieces you need is produced by packing each piece as full as possible. If that count is <= k you can always split further to use exactly k pieces without increasing the max, so 'at most k' is the right predicate. The DP alternative computes the same answer more slowly.

## Walkthrough

nums = [5, 1, 4, 2, 3], k = 3. lo=5, hi=15. mid=10: pieces (5+1+4), (2+3) = 2 <= 3, hi=10. mid=7: (5+1), (4+2), (3) = 3, hi=7. mid=6: (5+1), (4), (2+3) = 3, hi=6. mid=5: (5), (1+4), (2+3) = 3, hi=5. Answer 5. Each piece sum is at most 5 (5 | 1+4 | 2+3).

## Complexity

Time: O(n log S) where S = sum(nums)

Space: O(1)

## Alternative Approaches

DP: dp[i][p] = min max-sum to split the first i elements into p parts. O(n^2 k) time, useful when k is tiny and you want an explicit reconstruction.

## Edge Cases

- k == 1 (answer is the total sum)
- k == n (answer is max(nums))
- Zeros mixed with positive numbers

## Common Mistakes

- Allowing non-contiguous groups
- Using a predicate of exactly k pieces in the greedy pack — the greedy counts the minimum pieces, so compare with <= k
- Forgetting that a single nums[i] > mid is immediately infeasible (handled by lo = max(nums))

## Interview Takeaway

Minimizing the largest contiguous-group sum is the shipping-capacity problem: binary search the limit, greedy-split to count pieces.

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
