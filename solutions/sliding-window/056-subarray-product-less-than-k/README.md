# 056. Subarray Product Less Than K

LeetCode: https://leetcode.com/problems/subarray-product-less-than-k/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

The array holds positive integers. Count how many contiguous slices have a product strictly less than k. Empty slices do not count.

## Pattern Recognition

Variable window whose product stays < k. nums[right] enters by multiplying. The window is invalid while product >= k; then nums[left] leaves by integer division until the product is again < k (or the window is empty). Once valid, every subarray that ends at right and starts anywhere in [left, right] is a new valid slice, so add the width to the answer. If k <= 1, no positive product can be strictly smaller, so return 0.

## Brute Force Approach

For every start, multiply forward until the product reaches k, counting the prefixes that stayed below.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Guard k <= 1. Then expand right, multiplying the incoming value. While the product is at least k, divide out nums[left] and advance left. After the window is legal, add (right - left + 1) because each choice of start in that range, paired with this right, is a subarray whose product is < k (products only grow as the window grows, since nums[i] >= 1).

## Why It Works

With positive integers, product is monotone in window size. All illegal prefixes of the current right have already been trimmed from the left. Every remaining start is legal, and every discarded start would still be illegal if reattached. The k <= 1 guard avoids a left pointer that would otherwise race past right while dividing.

## Walkthrough

nums = [2, 3, 1, 4], k = 10. 2 enters, product=2 < 10, add 1 (just [2]). 3 enters, product=6, add 2 ([3] and [2,3]). 1 enters, product=6, add 3 ([1], [3,1], [2,3,1]). 4 enters, product=24 >= 10: 2 leaves, product=12 still >= 10; 3 leaves, product=4. Window is [1, 4]. Add 2 ([4] and [1,4]). Total 8.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- k = 0 or k = 1: return 0 immediately.
- A 1 in the array: it can always join a valid window without raising the product.
- A value >= k: that singleton is invalid; left will catch up to right+1 and add 0 for that step.
- Entire array product already < k: answer is n(n+1)/2.

## Common Mistakes

- Forgetting the k <= 1 shortcut, then dividing until left overshoots right.
- Using floating division instead of //=, which wrecks integer products.
- Adding 1 per window instead of the count of new subarrays that end at right.
- Treating the condition as product <= k rather than strictly less.

## Interview Takeaway

Count subarrays by maintaining a product < k, then add the window width after each shrink.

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
