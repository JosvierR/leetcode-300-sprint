# 288. Add Digits

LeetCode: https://leetcode.com/problems/add-digits/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Repeatedly replace a non-negative integer by the sum of its decimal digits until a single digit remains. That single digit is the digital root. Return it without being required to simulate every addition if a closed form is available.

## Pattern Recognition

Digital root in base 10. The value is congruent to num modulo 9, except that multiples of 9 map to 9 rather than 0 (unless the number itself is 0). The formula 1 + (num - 1) % 9 encodes that exception cleanly.

## Brute Force Approach

While num has at least two digits, replace it by the sum of its digits: peel num % 10 and num //= 10. Repeat until num < 10. Correct and easy to code; the number of rounds is tiny because each pass shrinks a d-digit number to at most 9d.

### Complexity

Time: O(log num)

Space: O(1)

## Optimal Approach

If num is 0, return 0. Otherwise return 1 + (num - 1) % 9. This is the digital-root formula: it sends 1..9 to themselves, 10 to 1, 18 to 9, 19 to 1, and so on, matching repeated digit sums.

## Why It Works

A number equals the sum of its digits modulo 9, because 10^k ≡ 1 (mod 9). Iterating digit sum therefore preserves the residue class modulo 9. The unique value in 1..9 with that residue is the digital root, with 0 reserved for the number 0. Shifting by (num - 1) % 9 maps residues 1..9 onto 0..8 and then adding 1 restores 1..9, so multiples of 9 become 9 instead of 0.

## Walkthrough

num = 38. Formula: 1 + 37 % 9 = 1 + 1 = 2. Loop check: 3+8=11, 1+1=2. num = 9: 1 + 8 % 9 = 9, not 0. num = 0 stays 0. num = 99: 1 + 98 % 9 = 1 + 8 = 9, matching 9+9=18 then 1+8=9.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

The explicit loop that sums digits until a single digit remains is acceptable and easier to invent under pressure. `num % 9 or (9 if num else 0)` is the same formula with a different zero-handling shape.

## Edge Cases

- 0, whose digital root is 0 not 9
- Single-digit inputs 1 through 9, which must be unchanged
- Multiples of 9 such as 9, 18, 99
- Large inputs where a naive loop is still fine but the formula is O(1)

## Common Mistakes

- Returning num % 9, which maps 9, 18, 27 to 0
- Forgetting the num == 0 special case when using 1 + (num - 1) % 9 without the guard (the formula actually handles 0, but interviewers expect you to name the 0 vs 9 distinction)
- Simulating digit sums with strings in a way that hides the modulo-9 invariant

## Interview Takeaway

Digital root is 1 + (n - 1) % 9 for n > 0, and 0 for n = 0: modulo 9 with multiples of 9 sent to 9.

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
