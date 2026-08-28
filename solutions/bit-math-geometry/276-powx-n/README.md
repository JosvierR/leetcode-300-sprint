# 276. Pow(x, n)

LeetCode: https://leetcode.com/problems/powx-n/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Compute x raised to the integer power n. n may be negative, in which case the answer is 1 / x^(-n). Do not multiply x by itself n times.

## Pattern Recognition

Binary exponentiation (exponentiation by squaring). The exponent's binary bits decide which squared bases contribute. Search space is the bits of |n|. Each step squares x (so the base represents x^(2^k)) and multiplies into the answer when the current bit of n is 1. Negative n is handled up front by inverting x and negating n.

## Brute Force Approach

If n >= 0, multiply 1 by x, n times. If n < 0, compute the positive power and take the reciprocal. O(|n|) multiplications.

### Complexity

Time: O(|n|)

Space: O(1)

## Optimal Approach

If n is 0, return 1. If n is negative, set x = 1/x and n = -n (Python can negate INT_MIN safely). Then, while n is nonzero: if n is odd, multiply result by the current x; square x; shift n right by one. The current x is always the original base raised to a power of two matching the bit you just consumed.

## Why It Works

n = n0*2^0 + n1*2^1 + ... so x^n = product of x^(2^k) over set bits nk. Squaring updates the running x^(2^k). Multiplying when the bit is set includes that factor. Inverting x for negative n uses x^(-k) = (1/x)^k.

## Walkthrough

x=3, n=13 (1101b). result=1. n odd → result=3, square x=9, n=6. n even, square x=81, n=3. n odd → result=243, square x=6561, n=1. n odd → result=1594323, n=0. 3^13=1594323. For n=-2, x becomes 1/3, n=2, result=(1/3)^2.

## Complexity

Time: O(log |n|)

Space: O(1)

## Alternative Approaches

A recursive form `myPow(x*x, n//2)` with an extra `* x` when n is odd is the same algorithm; watch the negative-n base case so you invert once.

## Edge Cases

- n = 0, any x (including 0.0) yields 1
- n negative, including n = -2^31 which overflows a 32-bit negate in some languages
- x = 1.0 or x = -1.0 with a large |n|

## Common Mistakes

- Integer-dividing the exponent or using ** in a setting that bans it
- Forgetting to invert x when n is negative
- Recursive squaring without the odd-bit multiply, which computes x^(2^k) instead of x^n

## Interview Takeaway

Walk the bits of the exponent: square the base every step, and multiply into the answer only when the current exponent bit is set.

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
