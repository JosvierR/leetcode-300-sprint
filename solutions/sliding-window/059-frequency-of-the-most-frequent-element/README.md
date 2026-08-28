# 059. Frequency of the Most Frequent Element

LeetCode: https://leetcode.com/problems/frequency-of-the-most-frequent-element/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

You may increment elements by 1, spending one unit of a budget k per increment. After at most k increments, as many elements as possible should equal the same value. Return that maximum frequency. You may only increase, never decrease.

## Pattern Recognition

Sort, then a window that we will raise to the rightmost value. nums[right] enters and is added to total. The cost to make every window entry equal to nums[right] is nums[right] * width - total. The window is valid while that cost <= k, invalid when it exceeds k. On invalid, nums[left] leaves (subtract from total) until the budget fits. After sorting, the target is always the current right end because increasing toward a smaller neighbor cannot beat increasing toward a larger one in the same set.

## Brute Force Approach

Sort, then for every possible target index, greedily take the longest suffix ending there whose raise-cost fits in k.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Sort nums. Expand right, keeping a running sum. While nums[right] * (right-left+1) - total is greater than k, drop nums[left]. The surviving window can all be raised to nums[right], so its width is a candidate frequency. Because left only advances, the whole scan after sorting is linear.

## Why It Works

The cheapest way to make a set of numbers equal, using only increments, is to raise them all to the maximum in the set. After sorting, candidate sets are contiguous: skipping a middle value would only throw away a cheaper increment. The cost formula target*width - sum is exactly the number of +1 operations. When cost exceeds k, the leftmost (smallest, most expensive to raise) value should leave first.

## Walkthrough

nums = [3, 1, 4, 4], k = 3. Sorted [1, 3, 4, 4]. 1 enters, total=1, cost 1*1-1=0, best=1. 3 enters, total=4, cost 3*2-4=2 <= 3, best=2 (raise 1 to 3). 4 enters, total=8, cost 4*3-8=4 > 3: 1 leaves, total=7, cost 4*2-7=1, best stays 2. 4 enters, total=11, cost 4*3-11=1 <= 3, best=3 (raise 3 to 4, two 4s already). Answer 3.

## Complexity

Time: O(n log n)

Space: O(n)

## Alternative Approaches

Binary search on the frequency f and, for each f, test whether some window of length f has cost <= k. That is O(n log n) as well (sort plus log n passes) but the two-pointer scan is one pass after sort.

## Edge Cases

- k = 0: answer is the highest existing frequency (longest equal run after sort).
- k large enough to raise the whole array to max(nums): answer n.
- All equal already: answer n.
- Single element: 1.

## Common Mistakes

- Forgetting to sort, so the window is not a cheapest-to-raise contiguous group.
- Using sum of the window as the cost instead of target*width - sum.
- Allowing decrements; the budget cannot lower a number that is already above the target.
- Binary-searching the answer without a monotonic check on a sorted prefix.

## Interview Takeaway

Max frequency after k increments: sort, then keep a window whose raise-to-right-end cost fits k.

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
