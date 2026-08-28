# 298. String to Integer atoi

LeetCode: https://leetcode.com/problems/string-to-integer-atoi/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Parse a 32-bit signed integer from a string the way classic atoi does: skip leading spaces, read an optional sign, then consume consecutive digits. Anything after the digit run is ignored. If there are no digits, the result is 0. Clamp into [−2^31, 2^31 − 1] rather than wrapping.

## Pattern Recognition

Single-pass parser with an explicit state order: whitespace, sign, digits, stop. Clamp is a post-condition on the numeric value. In Python the accumulator can grow freely, then clip; in C++ you would detect overflow before multiplying by 10.

## Brute Force Approach

Regex out an optional sign and a digit run, convert with int(), then clamp. Hidden work and easy to accept illegal inner whitespace. A character-by-character scan is what the problem is testing.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Advance i over spaces only (character ' ', not other unicode whitespace). If the next char is '+' or '-', record sign and advance once. Then while digits remain, value = value * 10 + digit. Stop at the first non-digit. Apply sign and clip to 32-bit signed range. No digits after the optional sign yields 0.

## Why It Works

The grammar is a prefix: spaces, at most one sign, then the longest digit run. Everything after that prefix is discarded, so a single left-to-right scan with three phases is complete. Clamping models saturating conversion into a 32-bit register: values past INT_MAX become INT_MAX, past INT_MIN become INT_MIN. Python's unlimited ints make the 'detect overflow during multiply' dance optional; the mathematical value is still clipped to that range.

## Walkthrough

'  -42abc': skip two spaces, sign -, digits 4 then 2, stop at 'a', value -42, inside range. '4193 with words' reads 4193. '+-12' reads sign +, then '-' is not a digit, value 0. '  +  1' signs at '+', next is space, value 0. '91283472332' exceeds INT_MAX and clamps to 2147483647. '-91283472332' clamps to -2147483648.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

In languages with 32-bit ints, before value = value*10+digit check whether value > INT_MAX//10 or the equal-and-last-digit-too-large case, and return the clamped bound immediately. Python can accumulate then clip.

## Edge Cases

- Leading spaces, then sign, then digits
- No digits at all, or sign without digits
- Digits followed by junk, which must be ignored
- Value exactly INT_MAX or INT_MIN
- Value that overflows 32-bit in either direction
- Leading zeros

## Common Mistakes

- Using strip() and then allowing inner spaces as part of the number
- Treating tabs or other whitespace as leading skip if the spec only allows ' '
- Continuing to parse after a non-digit (reading '12a3' as 123)
- Wrapping with modulo 2^32 instead of clamping
- Applying the sign to only the first digit

## Interview Takeaway

atoi is a three-phase scan—spaces, optional sign, digits—then clamp to 32-bit signed range.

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
