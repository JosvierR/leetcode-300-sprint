# 051. Sliding Window Maximum

LeetCode: https://leetcode.com/problems/sliding-window-maximum/

Difficulty: Hard

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Slide a block of exactly k consecutive values across the array. For each placement, emit the maximum value inside that block. Return the list of those maxima.

## Pattern Recognition

Fixed window of size k, plus a deque of indices that is strictly decreasing in value. nums[index] enters. First, any deque head with index <= index - k has left the window and is popped from the front. Next, any deque tail whose value is <= the incoming value can never be the max of a future window that also contains the newcomer, so those tails leave the back. Then push index. Once the window is full (index >= k - 1), the head of the deque is the max of the current block.

## Brute Force Approach

For each start i, scan nums[i:i+k] for the max. Simple and quadratic.

### Complexity

Time: O(n k)

Space: O(1)

## Optimal Approach

Maintain a monotonic decreasing deque of indices still inside the window. On each index: drop the head if it is now outside [index-k+1, index]; drop smaller-or-equal tails; append the new index. After the first k-1 steps, append nums[deque[0]] to the answer. Each index is pushed once and popped at most once.

## Why It Works

If A sits left of B and A <= B, then A is useless as soon as B enters: any window that contains A and B has max at least B, and once A leaves, B may still be present. Keeping only decreasing candidates therefore preserves the true maximum at the front without scanning the window. Evicting by index keeps the deque inside the current k-block.

## Walkthrough

nums = [8, 3, 6, 2, 7], k = 3. 8 enters, deque [0]. 3 enters; 3 < 8 so deque [0,1]. 6 enters; 3 <= 6 so index 1 leaves the back; 8 > 6 so deque [0,2]. Window full: max is 8. 2 enters; head 0 is at index-k (0 <= 1), so 8 leaves the front. 2 < 6, deque [2,3]. Max 6. 7 enters; 2 <= 7 and 6 <= 7 so both tails leave; deque [4]. Max 7. Answer [8, 6, 7].

## Complexity

Time: O(n)

Space: O(k)

## Alternative Approaches

Sparse tables or a block-precomputed range-max query also answer each window in O(1) after preprocessing, but the deque is the expected interview solution and is strictly linear.

## Edge Cases

- k = 1: the answer is a copy of nums.
- k = n: a single value, the global max.
- Strictly decreasing array: the window max is always the leftmost (the one about to expire).
- Equal values: the deque must drop <= so older ties leave and do not block a later equal max.

## Common Mistakes

- Storing values in the deque instead of indices, then being unable to tell when the max has left the window.
- Using a strictly decreasing check with < instead of <=, which leaves stale equal values at the head.
- Forgetting to pop the head when index - k catches up to it.

## Interview Takeaway

Window maxima come from a decreasing index deque: expire the front, beat the back, read the head.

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
