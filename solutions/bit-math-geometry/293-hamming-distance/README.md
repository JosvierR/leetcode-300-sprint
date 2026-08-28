# 293. Hamming Distance

LeetCode: https://leetcode.com/problems/hamming-distance/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

The Hamming distance of two non-negative integers is how many bit positions differ in their binary representations. Count those differing bits.

## Pattern Recognition

XOR highlights differences: a bit in x^y is 1 exactly where x and y disagree. Then count set bits (Brian Kernighan: repeatedly clear the lowest set bit with n &= n - 1).

## Brute Force Approach

Shift through 32 (or 64) bit positions and compare (x >> i) & 1 to (y >> i) & 1. Fine for fixed width; still linear in word size.

### Complexity

Time: O(word size)

Space: O(1)

## Optimal Approach

Compute xor = x ^ y. While xor is nonzero, do xor &= xor - 1 and increment a counter. Each iteration destroys one set bit, so the loop runs once per differing bit rather than once per bit position.

## Why It Works

x ^ y is the bitwise difference mask. n - 1 flips all bits through the lowest 1 of n, so n & (n - 1) zeros that 1 and leaves the higher ones. Starting from the difference mask, the number of times you can apply that operation is the popcount, which is the Hamming distance.

## Walkthrough

x = 1 (0001), y = 4 (0100). XOR is 0101, two bits. First n &= n-1: 0101 & 0100 = 0100. Second: 0100 & 0011 = 0. Distance 2. x = y yields XOR 0 and distance 0 immediately.

## Complexity

Time: O(number of 1-bits in x^y)

Space: O(1)

## Alternative Approaches

`bin(x ^ y).count('1')` or `int.bit_count()` on 3.10+. The Kernighan loop is the portable interview form.

## Edge Cases

- x == y, distance 0
- One value 0, distance is the popcount of the other
- Values that differ only in the high bit

## Common Mistakes

- Counting bits of x and of y separately and subtracting, which is not a distance (11 vs 00 vs 10)
- Using n & 1 and n >>= 1 but forgetting that Python ints are unbounded, so you must stop at n == 0 not after 32 steps if you want correctness for large ints
- Returning the XOR value itself instead of its popcount

## Interview Takeaway

Hamming distance is popcount of XOR; Kernighan's n &= n-1 counts the 1-bits without scanning zeros.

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
