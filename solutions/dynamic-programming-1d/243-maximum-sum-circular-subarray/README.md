# 243. Maximum Sum Circular Subarray

LeetCode: https://leetcode.com/problems/maximum-sum-circular-subarray/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

The array is circular: the tail may join the head as one contiguous block. Return the maximum sum of any non-empty contiguous block, possibly wrapping around the join.

## Pattern Recognition

Kadane twice. A non-wrapping answer is ordinary max-subarray. A wrapping answer is total minus the minimum (non-wrapping) subarray, because the wrap is the complement of a middle gap. If every value is negative, the wrap formula would invent an empty selection, so fall back to ordinary Kadane.

## Brute Force Approach

For each start, walk n elements around the circle and keep a running sum, tracking the max. O(n^2). Doubling the array and running Kadane with a length cap is also O(n) extra space and easy to get wrong.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

State: max_ending / min_ending are the best max and min subarray sums ending at the current index (standard Kadane states). best_max and best_min are global. total is the sum of the whole array. Transition: max_ending = max(value, max_ending + value); min_ending analogously with min. Base: both ending sums start at 0 so the first value becomes value; best_* start at nums[0] to cover n=1. Traversal: a single left-to-right pass. Answer: max(best_max, total - best_min), except when best_max < 0 (all negative), return best_max. Space: O(1).

## Why It Works

Every circular subarray is either a linear interval or the union of a prefix and a suffix. The latter is total minus the excluded middle, and the excluded middle that maximizes the wrap is the minimum linear subarray. Kadane's min and max recurrences find those two linear extremes in one pass. When the whole array is negative, the minimum subarray is the whole array, total - best_min = 0, which would be an empty wrap; the problem requires non-empty, so the largest (least negative) element from ordinary max Kadane is the answer.

## Walkthrough

nums = [5, -3, 5]. total=7. Kadane max: 5, then 5-3=2, then 2+5=7, best_max=7. Kadane min: 5, then -3, then -3+5=2, best_min=-3. Wrap = 7 - (-3) = 10, which is the two 5s joined around the circle. Return max(7, 10)=10. On [-2, -5, -1], best_max=-1 < 0, return -1, not 0.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Prefix and suffix maxes: best prefix[i] + best suffix[i+1]. Same O(n), more arrays.

## Edge Cases

- All negative: return the largest element
- All positive: return the total (wrap and non-wrap agree)
- Single element
- Wrap that uses both ends and skips a deep negative hole in the middle

## Common Mistakes

- Returning total - minKadane even when that is 0 and every element is negative
- Allowing an empty subarray as max Kadane's default 0 on all-negative input
- Forgetting the array is circular and only running ordinary Kadane

## Interview Takeaway

Circular max subarray is max(Kadane, total - minKadane), and all-negative input is just Kadane.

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
