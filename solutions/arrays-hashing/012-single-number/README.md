# 012. Single Number

LeetCode: https://leetcode.com/problems/single-number/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Every integer in the array appears exactly twice, except for one integer that appears once. Return that singleton.

## Pattern Recognition

XOR fold. Pairing two equal numbers with XOR yields 0. Folding XOR across the whole array therefore cancels every pair and leaves the unpaired value. Initializing with 0 does not change the result because 0 is the identity for XOR.

## Brute Force Approach

For each value, count how many times it occurs in the array and return the one with count 1. A hash set that removes on the second sighting is linear time but uses extra memory: add if missing, remove if present; the last remaining element is the answer.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Set xor = 0. For each value, xor ^= value. Return xor. No branching, no extra structure. Order does not matter because XOR is commutative.

## Why It Works

Write the multiset as {x} union pairs (a,a), (b,b), ... . Then a^a = 0 for each pair, and x ^ 0 ^ 0 ^ ... = x. Commutativity lets the two copies of a sit far apart in the array and still cancel. This identity fails if some value appears three times or if two different values appear once each; the problem's pairing guarantee is what makes a single XOR sufficient.

## Walkthrough

nums = [5, 8, 5, 2, 8]. xor = 0. 0^5 = 5. 5^8 = 13. 13^5 = 8 (the two 5s cancelled). 8^2 = 10. 10^8 = 2 (the two 8s cancelled). Return 2, the only value that never paired.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

A hash map of counts, or a set that deletes on the second visit, both use O(n) extra space. Sorting and scanning neighbors is O(n log n). For 'every value appears three times except one', XOR alone is not enough; you need bit counts mod 3 or a similar trick.

## Edge Cases

- Single-element array: the XOR is that element.
- The singleton is at the front, middle, or tail; position is irrelevant.
- Negative numbers: XOR still pairs equal bit patterns, including the sign bit.
- Zero is the singleton: the paired values cancel to 0 and stay 0.

## Common Mistakes

- Using addition or subtraction of the whole array, which does not isolate the singleton without extra information.
- Hashing to a set and returning min(set) or set.pop() after a wrong update rule that left more than one element.
- Assuming the array is sorted so you can scan adjacent pairs, then forgetting the singleton can sit between pairs after a sort you never performed.

## Interview Takeaway

When every extra copy comes in pairs, XOR is a constant-space counter that annihilates duplicates and keeps the unique value.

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
