# 279. Add Binary

LeetCode: https://leetcode.com/problems/add-binary/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Add two non-negative integers given as binary strings (no leading zeros except the number 0 itself) and return the sum as a binary string.

## Pattern Recognition

Same addition-with-carry as decimal plus-one, but the radix is 2. Walk both strings from the last character. At each step the sum of two bits plus carry is 0, 1, 2, or 3: write sum % 2 and set carry to sum // 2. Continue until both strings and the carry are exhausted.

## Brute Force Approach

int(a, 2) + int(b, 2) then format as binary. Allowed in Python, but it skips the carry logic interviews want.

### Complexity

Time: O(max(len(a), len(b)))

Space: O(max(len(a), len(b)))

## Optimal Approach

Two indices at the ends, carry = 0, collect output bits in reverse in a list. While either index is live or carry is 1, add the current bits (0 if a string is exhausted) plus carry, append the low bit, and keep the high bit as carry. Reverse the list at the end (or insert at 0, which is slower).

## Why It Works

Binary addition is identical to decimal column addition with base 2. The loop invariant is that all columns strictly right of the current pair have already been written, and carry is the only information still owed to the left.

## Walkthrough

a='1011', b='110'. Start i=3,j=2, carry=0. 1+0+0=1, write 1. 1+1+0=2, write 0, carry=1. 0+1+1=2, write 0, carry=1. 1+0+1=2, write 0, carry=1. Strings done, carry=1, write 1. Bits reversed: 1,0,0,0,1 → '10001'. 11+6=17.

## Complexity

Time: O(max(len(a), len(b)))

Space: O(max(len(a), len(b)))

## Edge Cases

- One string is '0'
- Different lengths
- All ones so a final extra carry creates a new high bit

## Common Mistakes

- Stopping when the shorter string ends and dropping the remaining carry
- Using total % 2 as the carry and total // 2 as the bit
- Returning the bit list without reversing

## Interview Takeaway

Add binary strings from the right with a 0/1 carry; keep looping while either string or the carry remains.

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
