# 271. Number of 1 Bits

LeetCode: https://leetcode.com/problems/number-of-1-bits/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Count how many 1-bits sit in the binary representation of a non-negative integer n. The value is the Hamming weight (population count) of n.

## Pattern Recognition

Brian Kernighan's bit trick. Each step `n = n & (n - 1)` clears the lowest set bit and leaves every other bit unchanged. The search space is the set bits themselves, not the full word width: the loop runs once per 1, then n becomes 0. No mask is required in Python when n is non-negative, because there are no infinite sign-extension 1s. If an interviewer models a 32-bit register, you can `& 0xFFFFFFFF` first or iterate a fixed 32 times instead.

## Brute Force Approach

Shift n right 32 times (or until it is zero) and add `n & 1` on each step. Correct, but you pay for every bit position including zeros.

### Complexity

Time: O(32)

Space: O(1)

## Optimal Approach

Initialize a counter. While n is nonzero, replace n with n & (n - 1) and increment the counter. Each replacement deletes exactly one 1-bit, so the counter equals the original population count when n hits zero.

## Why It Works

Subtracting one from n flips every trailing 0 into a 1 and turns the lowest 1 into a 0. AND-ing that with the original n zeros out that lowest 1 and restores the trailing zeros, so all higher bits survive. Repeating this peels set bits from low to high until none remain.

## Walkthrough

n = 22, binary 10110. First peel: 22 & 21 = 20 (10110 & 10101 = 10100), count=1. Next: 20 & 19 = 16 (10100 & 10011 = 10000), count=2. Next: 16 & 15 = 0, count=3. Three 1-bits, matching 16+4+2.

## Complexity

Time: O(k) where k is the number of 1-bits

Space: O(1)

## Alternative Approaches

A fixed 32-iteration `n & 1` / `n >>= 1` loop matches a hardware popcount on a 32-bit word and does not depend on Kernighan's identity.

## Edge Cases

- n = 0, already no set bits
- n is a power of two (exactly one loop iteration)
- All low bits set, e.g. 31 = 11111b

## Common Mistakes

- Looping `while n` on a Python negative int — infinite leading 1s never clear
- Shifting only until n is zero when the problem is reverse-bits (different problem; early exit is correct here)
- Using bin(n).count('1') in an interview without being able to explain the bit identity

## Interview Takeaway

n & (n - 1) deletes the lowest set bit, so a loop around it counts 1-bits in proportion to the Hamming weight, not the word size.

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
