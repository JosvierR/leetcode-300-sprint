# 282. Palindrome Number

LeetCode: https://leetcode.com/problems/palindrome-number/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Decide whether a 32-bit integer reads the same forward and backward in decimal. Negative numbers are not palindromes (the minus sign does not mirror). Do not convert the whole number to a string if you can avoid it.

## Pattern Recognition

Reverse only the second half of the digits and compare. You stop when the reversed half has at least as many digits as what remains of x. For even length, the two halves should be equal; for odd length, the middle digit sits in reversed_half and you drop it with // 10. Negatives and numbers that end in 0 (except 0 itself) can never be palindromes.

## Brute Force Approach

Convert to a string and check s == s[::-1]. Simple, uses extra memory, and is what many people do; the half-reverse is the intended constant-space trick.

### Complexity

Time: O(d)

Space: O(d)

## Optimal Approach

Reject x < 0. Reject x that end in 0 unless x is 0 (a leading zero cannot exist, so a trailing zero cannot match). Then peel last digits into reversed_half until reversed_half >= x. Equal means even palindrome; x == reversed_half // 10 means odd palindrome (middle digit discarded).

## Why It Works

A palindrome's second half is the reverse of its first half. Building that reverse digit by digit from the original's low end reconstructs the first half. The early-zero rule is required: without it, 10 yields reversed_half=1, x=0, and 0 == 1//10 would falsely pass.

## Walkthrough

x = 12321. reversed=0. 12321>0 → reversed=1, x=1232. 1232>1 → reversed=12, x=123. 123>12 → reversed=123, x=12. Now 12 <= 123, stop. 12 == 123//10, True. For 1221: stop when x=12, reversed=12, equal. For 1231: stop at x=12, reversed=13, neither equality holds.

## Complexity

Time: O(d)

Space: O(1)

## Edge Cases

- x = 0 is a palindrome
- Negative x is false
- x = 10, 100, etc. must be false

## Common Mistakes

- Reversing the whole number and overflowing 32-bit (the half reverse also avoids that)
- Forgetting the trailing-zero filter, which breaks the odd-length //10 check
- Comparing only x == reversed_half and missing odd-length palindromes

## Interview Takeaway

Negatives and trailing zeros (except 0) are not palindromes; reverse the last half of the digits and compare, dropping a middle digit when the length is odd.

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
