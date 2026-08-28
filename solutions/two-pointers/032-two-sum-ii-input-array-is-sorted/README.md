# 032. Two Sum II Input Array Is Sorted

LeetCode: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

The input is a 1-indexed sorted array of integers. Return the two distinct positions whose values add to a given target. There is exactly one valid pair, and you may not reuse the same index. The return values are 1-based.

## Pattern Recognition

Sorted plus a target sum is the classic inward two-pointer search. The leftmost value is the smallest unused number, the rightmost is the largest. Their sum tells you which end is too extreme. A hash map still works, but it ignores the sorted promise and spends extra memory the interviewer usually wants back.

## Brute Force Approach

For each index i, scan j > i looking for target - numbers[i]. Because the array is sorted you can binary-search the complement instead of scanning, which is O(n log n), still slower than a linear two-pointer pass and easier to get index-off-by-one wrong.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

left starts at 0, right at n-1. Sum the two values. Equal to target: return left+1 and right+1. Too small: the small end cannot help this large partner, so increment left. Too large: decrement right. The pointers never cross because a unique pair exists and the array is nondecreasing. Each step discards one index forever.

## Why It Works

If numbers[left] + numbers[right] < target, every pair that still uses numbers[left] with a partner at or left of right is even smaller, so left is useless and can be thrown away. The symmetric argument discards right when the sum is too big. Monotonicity of the sorted array makes that discard safe.

## Walkthrough

numbers = [1, 3, 4, 8, 11], target = 12. left=0 (1), right=4 (11), sum=12. That is the target, so return [1, 5] in 1-based indices. If the target were 7 instead: 1+11=12 too big, right moves to 8; 1+8=9 still big, right moves to 4; 1+4=5 too small, left moves to 3; 3+4=7, return [2, 3].

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Pair uses the first and last elements
- Pair is two adjacent middle values
- Negative numbers in a still-sorted array
- Zeros: [0, 0, 3] with target 0 uses the two zeros at distinct indices

## Common Mistakes

- Returning 0-based indices
- Allowing left == right, which reuses one element
- Moving both pointers after a mismatch instead of the one the sum dictates
- Reaching for a hash map and then struggling to explain why extra O(n) space is needed

## Interview Takeaway

On a sorted array, a target sum is solved by shrinking from both ends; the sum itself tells you which pointer to move.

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
