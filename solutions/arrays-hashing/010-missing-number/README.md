# 010. Missing Number

LeetCode: https://leetcode.com/problems/missing-number/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

You have n distinct integers, each in the range 0 through n, so exactly one number from that closed range is absent. Return the missing one.

## Pattern Recognition

XOR cancellation. XOR is commutative, associative, and its own inverse: x ^ x = 0 and x ^ 0 = x. XOR every index in 0..n-1 together with n and together with every array value. Each number that is present appears twice (once as an index or as n, once as a value) and dies. The missing number appears only in the 0..n side and remains.

## Brute Force Approach

For each candidate k from 0 to n, scan the array to see if k occurs. The absent k is the answer. Sorting and then looking for the first index i with nums[i] != i (after sort) is O(n log n). Gauss's formula n(n+1)/2 minus the sum of the array also works but needs care with overflow in other languages.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Initialize missing = n (the index that is not produced by enumerate). Then for each index i and value v, do missing ^= i ^ v. Return missing. Equivalently XOR the range 0..n with all elements of nums. No extra set, no summation.

## Why It Works

Let S be 0 ^ 1 ^ ... ^ n. Let A be the XOR of all array entries. S ^ A equals the unique value in {0,...,n} that is not in the array, because every present value hits both S and A. enumerate supplies 0..n-1, and the initial n supplies the last term of S, so one pass over the array builds S ^ A without a second loop. XOR never overflows and does not need 64-bit sums.

## Walkthrough

nums = [4, 1, 0, 2], n = 4, so the range is 0..4 and 3 is missing. Start missing=4. i=0,v=4: 4^0^4 = 0. i=1,v=1: 0^1^1 = 0. i=2,v=0: 0^2^0 = 2. i=3,v=2: 2^3^2 = 3. Return 3. Pairing view: 0,1,2,3,4 vs 4,1,0,2 leaves 3.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Sum of 0..n minus sum(nums) is the same identity with addition. A boolean array or set of seen values is O(n) space. Cyclic-sort / swap-into-place also finds the hole but mutates the input.

## Edge Cases

- Missing 0: the array is a permutation of 1..n.
- Missing n: the array is a permutation of 0..n-1; the initial missing=n never gets cancelled.
- n = 1: either [0] missing 1, or [1] missing 0.
- The missing value sits in the middle of the range, not at an endpoint.

## Common Mistakes

- XORing only the array values, which yields garbage without the 0..n side.
- Using sum and then subtracting in a language where n(n+1)/2 overflows 32-bit ints; XOR avoids that class of bug.
- Starting the XOR at 0 and forgetting to include n when enumerate only goes to n-1.
- Building a set of nums and scanning 0..n, which is correct but O(n) extra memory the XOR solution does not need.

## Interview Takeaway

A missing number in 0..n is the XOR of the full range with the given values: pairs cancel, the absence does not.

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
