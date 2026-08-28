# 297. Fraction to Recurring Decimal

LeetCode: https://leetcode.com/problems/fraction-to-recurring-decimal/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Convert a fraction numerator/denominator into a decimal string. If the fractional part repeats, wrap the repeating run in parentheses. Handle sign, a zero numerator, terminating decimals, and long repeating cycles. Python integers do not overflow, so you can take abs of both ends freely.

## Pattern Recognition

Long division with a remainder map. The integer part is n // d. For the fraction, each step multiplies the remainder by 10, emits one digit, and keeps the new remainder. The same remainder appearing twice means the digit stream has entered a cycle; the map stores remainder -> index in the output so you can insert '(' at the cycle start and append ')'.

## Brute Force Approach

Compute the float quotient and stringify it. Floating point cannot represent repeating decimals exactly and rounds, so strings like 1/3 become '0.333333333333' without parentheses and eventually drift. Not acceptable.

### Complexity

Time: O(1) but wrong

Space: O(1)

## Optimal Approach

If numerator is 0, return '0' (no negative zero). Record '-' when the inputs have opposite signs. Work with abs values. Append the integer quotient. If the remainder is 0, stop. Otherwise append '.' and loop: if this remainder was already seen, insert '(' at the stored index and ')' at the end, then break. Else remember remainder -> current length of parts, multiply remainder by 10, append remainder // d, remainder %= d. Python's abs avoids the 32-bit overflow that bites C++ on INT_MIN.

## Why It Works

There are only d possible remainders (0..d-1). Remainder 0 terminates. A repeated nonzero remainder means the sequence of future digits is determined and will loop from the earlier occurrence. Recording the output index of each remainder's first appearance is exactly where the parenthesis must open. Sign is independent of the digit algorithm: the digit string is built from absolute values, then a prefix '-' is applied when the true quotient is negative.

## Walkthrough

1/6: integer 0, remainder 1. Map 1->index after the dot. 10//6=1, rem 4. Map 4. 40//6=6, rem 4, already mapped: insert '(' before the 6, close -> '0.1(6)'. 1/2: remainder becomes 0 after emitting 5 -> '0.5'. 4/333: remainders 4,40,67,4,... digits 0,1,2 then remainder 4 repeats -> '0.(012)'. -50/8: negative sign, 50//8=6, remainders produce 25 -> '-6.25'. 0/7 -> '0'.

## Complexity

Time: O(denominator) in the worst repeating length

Space: O(denominator)

## Alternative Approaches

You can build the fractional digits in a separate list and slice at the cycle index instead of insert. Same map. Detecting terminating decimals first (denominator's primes after removing 2 and 5) is optional; the remainder-0 exit already handles them.

## Edge Cases

- numerator 0
- Negative numerator, negative denominator, or both (double negative is positive)
- Terminating decimal such as 1/2, 1/5, 1/8
- Pure repeating such as 1/3, 1/6, 4/333
- Integer result with no decimal point
- Denominator with large prime factors, long cycle

## Common Mistakes

- Using float division
- Putting parentheses around the whole fractional part when only a suffix repeats (1/6 is 0.1(6) not 0.(16))
- Dropping the sign when the integer part is 0 (must be '-0.5' for -1/2)
- Inserting '(' at the wrong map index, off by one relative to the '.'
- In other languages, abs(INT_MIN) overflowing; Python does not

## Interview Takeaway

Repeating decimals are long division plus a remainder-to-index map: a repeated remainder is where the parentheses open.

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
