# 169. Maximum Subarray

LeetCode: https://leetcode.com/problems/maximum-subarray/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Return the maximum sum of any non-empty contiguous slice of the array. The slice can be a single element. Negatives are allowed, so the answer may itself be negative (the largest element) when every slice that adds a neighbor is worse.

## Pattern Recognition

Kadane: at each index decide whether to extend the previous best-ending-here slice or to start a new slice at this index. Track the global max of those ending-here values.

## Brute Force Approach

For every pair L, R compute the sum of nums[L..R]. O(n^2) with prefix sums, O(n^3) without.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

best = current = nums[0]. For each later value: current = max(value, current + value) — start fresh if the prefix ending at the previous index was negative baggage. Then best = max(best, current). Return best.

## Why It Works

Any maximum slice either includes the previous index or starts here. If the best slice ending at i-1 has a negative sum, appending it to nums[i] cannot beat starting over at i. So the best ending at i is a local two-way choice, and the global answer is the max of those. The invariant current = best sum of a slice that ends at the current index is maintained in O(1).

## Walkthrough

nums = [3, -4, 5, -2, 1, 3, -6, 2].
3: current=3, best=3.
-4: max(-4, 3-4)=-1, best=3.
5: max(5, -1+5)=5, best=5.
-2: max(-2, 5-2)=3, best=5.
1: max(1, 3+1)=4, best=5.
3: max(3, 4+3)=7, best=7.
-6: max(-6, 7-6)=1, best=7.
2: max(2, 1+2)=3, best=7.
Answer 7 from [5, -2, 1, 3]. Kadane dropped the leading 3,-4 because that prefix was a net -1.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Divide and conquer (max of left half, right half, and the best crossing suffix+prefix) is O(n log n) and is the usual follow-up. Prefix sums plus a running minimum prefix is the same O(n) idea in extra space.

## Edge Cases

- All negative: answer is the largest (least negative) single element; current restarts at every index.
- All positive: answer is the whole array; current never restarts.
- Single element: return it.
- A zero: starting at 0 is only useful if everything around is negative; Kadane still handles it.

## Common Mistakes

- Initializing best to 0, which fails on an all-negative array.
- Using min instead of max when choosing to restart, or writing current += value without the restart option.
- Allowing an empty subarray (sum 0) when the problem requires non-empty.
- Resetting current to 0 after a negative instead of to the current value, which drops a lone large negative that might be the answer.

## Interview Takeaway

Kadane: the best slice ending here is either this element alone or this element glued to the best slice that ended just before.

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
