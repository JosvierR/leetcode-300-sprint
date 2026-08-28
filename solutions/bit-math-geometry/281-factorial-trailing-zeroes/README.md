# 281. Factorial Trailing Zeroes

LeetCode: https://leetcode.com/problems/factorial-trailing-zeroes/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

How many trailing zeros does n! have in decimal? You must not compute the factorial; n can be large enough that n! does not fit in a fixed integer type.

## Pattern Recognition

Count factors of 10 in n!, which means pairs (2, 5). There are always more 2s than 5s, so the answer is the exponent of 5 in n!. That exponent is floor(n/5) + floor(n/25) + floor(n/125) + ... because multiples of 25 contribute an extra 5, multiples of 125 another, and so on.

## Brute Force Approach

Compute n! (or a running product) and count how many times it is divisible by 10. Overflows and is far too slow for large n.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

zeros = 0. While n > 0, set n = n // 5 and add n to zeros. Each division by 5 folds in the next term floor(n / 5^k). Stop when n is 0.

## Why It Works

Every fifth integer contributes at least one factor 5. Among those, every 25th contributes a second, every 125th a third, etc. Summing floor(n/5^k) over k >= 1 is exactly the 5-adic valuation of n!. Extra 2s are abundant in the even factors, so they never limit the number of tens.

## Walkthrough

n = 26. 26 // 5 = 5, zeros=5 (the multiples 5,10,15,20,25). Then 5 // 5 = 1, zeros=6 (the extra 5 inside 25). Then 1 // 5 = 0. 26! has six trailing zeros, same as 25!, because 26 adds no factor 5.

## Complexity

Time: O(log_5 n)

Space: O(1)

## Edge Cases

- n = 0 or n < 5, no trailing zeros
- n exactly a power of 5, which adds a new extra factor
- Large n where many powers of 5 nest

## Common Mistakes

- Counting only floor(n/5) and missing 25, 125, ...
- Trying to count 2s as well and taking min(2s, 5s) with a buggy 2-count
- Computing factorial first

## Interview Takeaway

Trailing zeros of n! equal the number of times 5 divides n!, computed by summing n//5 + n//25 + n//125 + ...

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
