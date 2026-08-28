# 274. Sum of Two Integers

LeetCode: https://leetcode.com/problems/sum-of-two-integers/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Return a + b without using the + or - operators. The integers behave as 32-bit two's-complement values, including negatives. Python's unlimited ints do not wrap, so you have to simulate a 32-bit adder yourself.

## Pattern Recognition

Bitwise half-adder loop. XOR is the sum without carry; AND shifted left by one is the carry. Repeat until carry is zero. Search space is the 32 bit positions a carry can travel. In Python you must `& 0xFFFFFFFF` on every assignment so infinite sign-extension 1s cannot keep the carry alive forever, then convert a high-bit-set result back to a Python negative with `~(a ^ mask)`.

## Brute Force Approach

If the language allowed it you would just write a + b. Here a forbidden-operator workaround like `sum((a, b))` dodges the lesson. The honest brute is adding bit by bit with an explicit carry variable from bit 0 to bit 31.

### Complexity

Time: O(1)

Space: O(1)

## Optimal Approach

Mask a and b into 32-bit unsigned form. While the carry word b is nonzero: new carry is ((a & b) << 1) masked, new sum bits are (a ^ b) masked, then copy those into a and b. When b is 0, a holds the 32-bit two's-complement result as an unsigned integer. If a <= 0x7FFFFFFF it is a non-negative Python int; otherwise recover the negative value with `~(a ^ 0xFFFFFFFF)`, which sign-extends bit 31 into Python's infinite-width representation.

## Why It Works

At each bit, XOR writes 1 when the incoming bits differ, which is addition without carry. Carry into the next bit exists when both bits were 1, hence (a & b) << 1. Masking after every step truncates to 32 bits so a carry out of bit 31 disappears instead of shifting forever. A result with bit 31 set is a 32-bit negative; XOR with the mask flips those 32 bits and `~` in Python then yields the correct negative (e.g. 0xFFFFFFFE becomes -2).

## Walkthrough

a=5 (101), b=3 (011). Mask leaves them unchanged. carry=(101&011)<<1=010, a=101^011=110, b=010. Next: carry=(110&010)<<1=100, a=110^010=100, b=100. Next: carry=(100&100)<<1=1000, masked to 0 if we only had 3 bits; with 32 bits carry=8, a=0, b=8. Next: a=8, b=0. 8 <= max_int, return 8. For 1 + (-1): b masks to 0xFFFFFFFF. The carry walks left through all 32 ones until a becomes 0 and the carry shifts out of bit 31. a=0, return 0. For -2 as a final unsigned word 0xFFFFFFFE: 0xFFFFFFFE > max_int, ~(0xFFFFFFFE ^ 0xFFFFFFFF) = ~1 = -2.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

You can write `return a if a <= 0x7FFFFFFF else a - 0x100000000` instead of the `~` form; both map unsigned 32-bit values with the high bit set onto Python negatives.

## Edge Cases

- One operand is 0, the loop never runs; still mask a so a negative a is converted back correctly
- Both negative, e.g. -1 + -1 = -2
- Overflow of 32-bit two's complement (result still reported in 32 bits, then converted)

## Common Mistakes

- Omitting the 32-bit mask in Python — `while b` on negatives never terminates because sign bits are infinite
- Returning the masked unsigned value when bit 31 is set (you get a huge positive instead of a negative)
- Using `~a & mask` instead of `~(a ^ mask)` and getting off-by-one negatives
- Forgetting to mask the shifted carry, which can set bit 32 and break the loop condition

## Interview Takeaway

XOR + masked carry simulates 32-bit addition; Python still needs a mask to bound the word and a `~(a ^ mask)` conversion to re-enter negative ints.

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
