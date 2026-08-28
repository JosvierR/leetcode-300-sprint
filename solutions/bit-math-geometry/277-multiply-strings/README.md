# 277. Multiply Strings

LeetCode: https://leetcode.com/problems/multiply-strings/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Multiply two non-negative integers given as decimal strings and return the product as a string. You may not convert the whole strings to integers; the lengths can be large.

## Pattern Recognition

Grade-school multiplication into an array of digits. A product of an m-digit and an n-digit number has at most m+n digits. Digit num1[i] times num2[j] contributes to index i+j+1 (and carry into i+j) if you index the output left-to-right. Nested loops from the least significant ends fill that array; a final pass strips leading zeros.

## Brute Force Approach

If the language's int is unlimited (Python), `str(int(num1) * int(num2))` works but is banned in spirit and in many interviews.

### Complexity

Time: O(m*n)

Space: O(m+n)

## Optimal Approach

Allocate digits[0..m+n-1] = 0. For i from m-1 down to 0 and j from n-1 down to 0, add the single-digit product into digits[i+j+1], then write %10 there and add the carry //10 into digits[i+j]. After all pairs, skip leading zeros (leave one zero if the product is zero, already handled by the early return) and join the remaining digits.

## Why It Works

Place value of num1[i] is 10^(m-1-i); of num2[j] is 10^(n-1-j). Their product belongs at 10^((m+n-2)-(i+j)), which is output index i+j after accounting for the extra leading slot, i.e. position i+j+1. Carries propagate one column left, the same as paper multiplication.

## Walkthrough

num1='12', num2='34'. digits length 4. i=1,j=1: 2*4=8 → digits=[0,0,0,8]. i=1,j=0: 2*3=6 at pos 1+0+1=2 → [0,0,6,8]. i=0,j=1: 1*4=4 at pos 2 → total 10 → [0,1,0,8]. i=0,j=0: 1*3=3 at pos 1 → total 4 → [0,4,0,8]. Strip leading 0 → '408'. 12*34=408.

## Complexity

Time: O(m*n)

Space: O(m+n)

## Edge Cases

- Either string is '0'
- Single-digit operands
- Product that needs the full m+n digits (e.g. 99*99=9801)

## Common Mistakes

- Mapping (i, j) onto the wrong output index (off-by-one between i+j and i+j+1)
- Forgetting to fold an existing digit at that position into total before % 10
- Returning a string with leading zeros, or returning '' for a zero product

## Interview Takeaway

Multiply digit by digit into an m+n slot array: product of indices i and j lands at i+j+1 with carry to i+j.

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
