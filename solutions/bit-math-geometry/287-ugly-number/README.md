# 287. Ugly Number

LeetCode: https://leetcode.com/problems/ugly-number/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

An ugly number is a positive integer whose only prime factors are 2, 3, and 5. 1 is ugly (empty product of those primes). Zero and every negative integer are not ugly. Decide whether n belongs to that set.

## Pattern Recognition

Peel allowed prime factors. If a positive integer is of the form 2^a * 3^b * 5^c, repeatedly dividing out 2, then 3, then 5 must leave 1. Any leftover greater than 1 is some other prime factor.

## Brute Force Approach

Factor n completely with trial division up to sqrt(n) and check that every prime factor is in {2, 3, 5}. Correct but slower than dividing only the three allowed primes.

### Complexity

Time: O(sqrt(n))

Space: O(1)

## Optimal Approach

Reject n <= 0 immediately. Then, for each of 2, 3, and 5, divide n by that prime for as long as it divides evenly. After the three loops, n is ugly exactly when the leftover is 1.

## Why It Works

Unique factorization: stripping every factor of 2, 3, and 5 leaves the product of the remaining primes. That product is 1 if and only if there were no remaining primes. Non-positive integers are outside the definition, so they are a gate at the front rather than a special case inside the loop (negatives are not divisible down to 1 by positive primes in this scheme).

## Walkthrough

n = 90. Divide by 2 -> 45. 45 is not even. Divide by 3 -> 15 -> 5. Divide by 5 -> 1. Return True. n = 14. Divide by 2 -> 7. 7 is not divisible by 3 or 5, leftover 7, False. n = 0 and n = -6 both fail the n <= 0 check before any division.

## Complexity

Time: O(log n)

Space: O(1)

## Alternative Approaches

You can divide in any order or keep a while n > 1 loop that tries 2, 3, 5 at each step. Same bound; grouping by prime is clearer.

## Edge Cases

- n = 1, which is ugly
- n <= 0
- A pure power of 2, 3, or 5
- A number whose leftover is a larger prime such as 7 or 11
- INT_MIN-scale negatives if the language uses 32-bit ints

## Common Mistakes

- Treating 0 or negatives as ugly because a later loop never runs
- Dividing each prime at most once, missing 12 = 2*2*3
- Checking divisibility by 2, 3, 5 once and returning True without reducing to 1
- Using / instead of // and turning n into a float

## Interview Takeaway

Ugly numbers are 2^a 3^b 5^c: divide those primes out and test that 1 remains; non-positives are false.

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
