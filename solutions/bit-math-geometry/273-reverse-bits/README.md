# 273. Reverse Bits

LeetCode: https://leetcode.com/problems/reverse-bits/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Treat n as an unsigned 32-bit word and return the integer you get by reversing those 32 bits. Leading zeros in n become trailing zeros in the result, so the output is still a 32-bit value, not a 'trimmed' reverse.

## Pattern Recognition

Fixed-width bit reversal. The loop bound is the word size 32, not 'until n is zero'. Each iteration takes n's current least bit and appends it onto the low end of the accumulator via a left shift plus OR. After 32 steps the accumulator holds the reversed word.

## Brute Force Approach

Build a 32-character bit string, reverse the string, and parse it as binary. Correct but heavier than necessary and easy to drop padding zeros.

### Complexity

Time: O(1)

Space: O(1)

## Optimal Approach

Start reversed_n at 0. Repeat 32 times: shift reversed_n left by one, OR in (n & 1), then shift n right by one. The first bit pulled from n lands in the high bit of the result after the remaining shifts.

## Why It Works

A left shift on the accumulator makes room at bit 0; feeding in n's LSB writes the next reversed bit. Doing this exactly 32 times maps original bit i to result bit (31 - i). Stopping early when n becomes 0 would skip the remaining left shifts and drop the high zeros that must become low zeros in a 32-bit reverse.

## Walkthrough

n = 13, which as 32 bits is 0...01101. After 1 step reversed=1, n=6. After 2: reversed=2, n=3. After 3: reversed=5, n=1. After 4: reversed=11, n=0. The next 28 steps only left-shift the accumulator, so the four bits 1101 end at the top: result = 11 << 28 = 2952790016.

## Complexity

Time: O(1)

Space: O(1)

## Edge Cases

- n = 0, result 0
- n = 1, result 2^31
- n already a palindrome of 32 bits

## Common Mistakes

- Looping while n instead of a fixed 32 times, which fails for small n that need leading-zero padding
- Forgetting that Python ints are not 32-bit; you must still emit a 32-bit reverse, not a 'natural' bit reverse
- Using arithmetic on signed interpretation; this problem is unsigned 32-bit

## Interview Takeaway

Bit reverse on a 32-bit word is 32 shifts: pull LSB from the source, append it to the destination, and never stop early.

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
