# 076. Next Greater Element II

LeetCode: https://leetcode.com/problems/next-greater-element-ii/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

For each index, find the next strictly greater value walking to the right, wrapping around the array as a circle. If the whole circle has nothing greater, that index is -1.

## Pattern Recognition

Same decreasing index stack as linear next-greater, but the scan is length 2n so each element can see the prefix to its left as if it sat on the right. Push only on the first pass to avoid duplicate indices.

## Brute Force Approach

From each i, walk up to n-1 steps around the circle. O(n^2).

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Initialize answer to -1. Iterate i from 0 to 2n-1 with idx = i % n. Pop while nums[idx] is strictly greater than nums[stack top]; the current value is that index's next greater, wrapping if i >= n. Push idx only when i < n. The second lap only fills answers; it does not enqueue indices again.

## Why It Works

A circular next-greater of i is the next greater in nums[i+1:] + nums[:i]. Doubling the scan concatenates those two pieces. After one full pass every index is on the stack or already answered; the second pass supplies wrap-around greater values. Pops still discover the nearest greater because the stack remains decreasing in value.

## Walkthrough

nums = [2, 1, 3], n=3, scan 6 steps.

i=0 idx=0 val=2: push 0. stack=[0]
i=1 idx=1 val=1: 2<1? no. push 1. stack=[0,1]
i=2 idx=2 val=3: 1<3, answer[1]=3; 2<3, answer[0]=3. push 2. stack=[2]
i=3 idx=0 val=2: 3<2? no. no push
i=4 idx=1 val=1: no
i=5 idx=2 val=3: no (we do not push 2 again)

answer = [3, 3, -1]. 3 is the maximum so it stays -1 even after wrapping.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Single element: [-1].
- All equal: all -1.
- The unique maximum is -1.
- Strictly increasing: last element wraps to nums[0] if nums[0] is greater, else -1; here last wraps only if some left value is greater.

## Common Mistakes

- Pushing on the second lap, which can overwrite answers or cycle.
- Looping only n times, which misses wrap-around.
- Using <= and treating equals as greater.

## Interview Takeaway

Circular next greater is a 2n decreasing-stack scan; push indices only once.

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
