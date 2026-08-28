# 275. Reverse Integer

LeetCode: https://leetcode.com/problems/reverse-integer/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Reverse the decimal digits of a 32-bit signed integer. If the reversed value would fall outside [-2^31, 2^31 - 1], return 0 instead of wrapping.

## Pattern Recognition

Digit pop and push with a pre-multiply overflow check. Repeatedly take n % 10 and peel n //= 10. Before `reversed = reversed * 10 + digit`, ask whether that multiply can exceed 2^31 - 1. That check is the interview point: in a language with 32-bit ints you cannot multiply first and inspect later.

## Brute Force Approach

Convert to a string, reverse the characters, parse back, and range-check. Easy, but it hides the overflow logic and uses extra memory.

### Complexity

Time: O(d) where d is the digit count

Space: O(d)

## Optimal Approach

Remember the sign, work with abs(x). Pop digits from the right. If reversed_n > INT_MAX // 10, the next *10 already overflows. If reversed_n equals INT_MAX // 10, the next digit may not exceed INT_MAX % 10 (which is 7). Only then do reversed_n = reversed_n * 10 + digit. Re-apply the sign. Inputs whose reverse would be 2^31 are rejected by the INT_MAX check; no valid 32-bit input reverses into INT_MIN except through a magnitude that already fails this test.

## Why It Works

A 32-bit signed max is 2147483647. Any prefix larger than 214748364 cannot absorb another digit. The prefix 214748364 can only absorb a last digit 0..7. Checking that before multiplying is the invariant: reversed_n always stays inside 32-bit range, or you abort with 0.

## Walkthrough

x = -1203. sign=-1, n=1203. Pop 3 → reversed=3, n=120. Pop 0 → reversed=30, n=12. Pop 2 → reversed=302, n=1. Pop 1 → reversed=3021, n=0. 3021 <= INT_MAX, return -3021. For a value that would reverse past 2147483647, say the accumulator is already 214748364 and the next digit is 8: reversed_n == INT_MAX // 10 and digit > 7, so return 0 before the multiply.

## Complexity

Time: O(d) where d is the digit count

Space: O(1)

## Edge Cases

- x = 0
- x ends with zeros, which become leading zeros and vanish
- x = INT_MIN, whose abs is not a 32-bit positive (Python is fine; the reverse still overflows)

## Common Mistakes

- Multiplying first and checking the result afterward — illegal in a 32-bit language and misses the interview constraint
- Using Python `//` on a negative x without taking abs, which floors instead of truncating toward zero
- Forgetting to return 0 on overflow and returning a wrapped value

## Interview Takeaway

Pop digits with % 10, and refuse the next *10 when the accumulator is already past INT_MAX // 10 (or equal with a too-large last digit).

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
