# 283. Rotate Array

LeetCode: https://leetcode.com/problems/rotate-array/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Rotate the array to the right by k steps, in place. The last k elements move to the front, preserving their order. k may be larger than the length.

## Pattern Recognition

Three reverses. Right rotation by k is: reverse the whole array, reverse the new prefix of length k, reverse the suffix. First reduce k modulo n so you never rotate more than a full turn. This uses O(1) extra memory and a linear number of swaps.

## Brute Force Approach

Pop the last element and insert it at index 0, k times (after k %= n). Correct but O(n) work per step because insert shifts.

### Complexity

Time: O(n*k)

Space: O(1)

## Optimal Approach

k %= n. Reverse nums[0..n-1], then nums[0..k-1], then nums[k..n-1]. If k is 0 the first reverse is undone by the third, and the middle reverse of an empty span is a no-op.

## Why It Works

A right rotation should send the block A (first n-k items) after the block B (last k items): [A|B] → [B|A]. Reversing everything yields [rev(B)|rev(A)]. Reversing each block independently restores B then A. The invariant is that reversal twice is identity, so each block's internal order comes back.

## Walkthrough

nums = [1, 2, 3, 4, 5], k = 2. k%=5 stays 2. Reverse all: [5, 4, 3, 2, 1]. Reverse first 2: [4, 5, 3, 2, 1]. Reverse last 3: [4, 5, 1, 2, 3]. That is a right rotation by two.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

An extra array nums[(i+k)%n] = original[i] is O(n) time and O(n) space. Cycle-following along i → (i+k)%n is O(n) time and O(1) space but harder to get right when gcd(k, n) > 1.

## Edge Cases

- k is 0 or a multiple of n, array unchanged
- k > n, must mod
- n = 1

## Common Mistakes

- Forgetting k %= n, then reversing a prefix longer than the array
- Reversing only once, or reversing left rotation order (prefix first) when the problem asked for right rotation
- Allocating a copy and still claiming O(1) space

## Interview Takeaway

Right rotate in place with k %= n, then reverse all / reverse prefix k / reverse suffix.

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
