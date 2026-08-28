# 078. Sum of Subarray Minimums

LeetCode: https://leetcode.com/problems/sum-of-subarray-minimums/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Sum the minimum of every contiguous subarray, modulo 10^9+7. Overlapping subarrays all count, so a small value in the middle contributes to many subarrays.

## Pattern Recognition

Contribution counting with previous/next smaller. For each index i, if you know how far you can stretch left and right while arr[i] remains the chosen minimum, you can add arr[i] * left_count * right_count. A monotonic increasing stack finds those bounds. Equals must be assigned to exactly one side so a duplicate minimum is not counted twice.

## Brute Force Approach

For every L, R compute the min of arr[L..R] and add it. O(n^2) with a running min.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Two monotonic-stack passes.

Previous strictly smaller: scan left to right, pop while top >= arr[i]. The remaining top is the nearest index to the left with a strictly smaller value, or -1. Distance left = i - previous[i] is the number of starting positions where arr[i] is still the min, treating equals on the left as belonging to i.

Next smaller-or-equal: scan right to left, pop while top > arr[i] (strict). The remaining top is the nearest index to the right with value <= arr[i], or n. Distance right = next[i] - i. Equals on the right belong to that later index, not to i.

Contribution of i is arr[i] * left * right. Sum mod 10^9+7.

The split is the equals rule: strict on the left, non-strict on the right (the sides can be swapped, but not both strict and not both non-strict).

## Why It Works

Every subarray has a leftmost minimum (when ties exist). Giving i all equal values on its left and stopping before an equal on its right makes i the unique owner of subarrays whose minimum is that tied value and whose chosen representative is i. Then the cartesian product of valid left starts and valid right ends is exactly the subarrays where arr[i] is that owner.

Pop in the first pass discovers that the current value is a new stricter minimum, so previous candidates cannot bound it. Pop in the second pass discovers the nearest smaller-or-equal to the right.

## Walkthrough

arr = [2, 4, 2]. Subarray mins: [2], [2,4]=2, [2,4,2]=2, [4], [4,2]=2, [2]. Sum=14.

Previous strictly smaller:
i=0: prev=-1
i=1: 2 < 4, prev=0
i=2: pop 1 (4>=2), pop 0 (2>=2), prev=-1

Next smaller-or-equal:
i=2: next=3
i=1: 2 <= 4, next=2
i=0: skip 4, stop at equal 2 at index 2, next=2

contrib[0] = 2 * (0-(-1)) * (2-0) = 2*1*2 = 4
contrib[1] = 4 * (1-0) * (2-1) = 4
contrib[2] = 2 * (2-(-1)) * (3-2) = 6
total 14.

If both sides were strict, index 0 and index 2 would both claim [2,4,2] and the sum would be 16.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

One increasing stack with sentinels, adding a bar's contribution when it is popped (the current index is then its next smaller). Same equals convention applies. DP with a stack of (value, count) also works.

## Edge Cases

- All equal: each value owns a triangular number of subarrays on one side; the formula must still hit n(n+1)/2 * value.
- Strictly increasing: each element's left is 1 (only itself) except as previous smaller allows longer left... actually previous is always i-1, left=1; right extends to n.
- Single element.
- Large products: take modulo after each contribution; Python ints are unbounded but the spec requires mod 10^9+7.

## Common Mistakes

- Using strict smaller on both sides, double-counting or dropping tied subarrays.
- Using non-strict on both sides, double-counting ties.
- Off-by-one on distances: left is i - prev, not i - prev - 1 (prev is exclusive).
- Forgetting the modulo.
- Sentinels stored as 0 in the array rather than -1 / n, colliding with a real 0 value if you stored values instead of indices.

## Interview Takeaway

arr[i] contributes to left*right subarrays; find previous strictly smaller and next smaller-or-equal so ties have one owner.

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
