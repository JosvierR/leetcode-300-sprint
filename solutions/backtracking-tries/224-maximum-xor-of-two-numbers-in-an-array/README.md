# 224. Maximum XOR of Two Numbers in an Array

LeetCode: https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Pick two numbers (indexes may be equal in the usual statement, which only adds a 0 option) whose bitwise XOR is as large as possible.

## Pattern Recognition

Bit trie from bit 31 down to bit 0. Insert every number as a 32-bit path. To maximize XOR with a query, at each bit prefer the opposite child if it exists; that greedy choice is optimal because higher bits outweigh all lower bits.

## Brute Force Approach

XOR every pair. O(n^2), too slow for n around 2e5.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Build a binary trie of all numbers, MSB first (31..0). For each number, walk the trie: at bit b, if the opposite bit child exists, set that bit in the candidate XOR and go there; else follow the same bit. Track the global max. Inserting all first, then querying all, is simple and correct.

## Why It Works

XOR is 1 when bits differ. The maximum XOR is the one that turns on the highest possible bits. Because bit 31 is worth more than the sum of bits 30..0, a locally greedy opposite-bit choice never needs to backtrack.

## Walkthrough

nums = [5, 9]. 5 is ...0101, 9 is ...1001.

Insert both. Query 5: at the high zeros both go the same way. At bit 3, 5 has 0, opposite 1 exists (from 9), take it. Lower bits follow the remaining path along 9. Candidate XOR is 5^9 = 12. Query 9 vs 5 yields the same 12. Answer 12.

A lone number queries itself and yields 0.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Prefix-set method: from high bit to low, keep the prefix set of nums and test whether there exist two prefixes whose XOR matches the candidate with this bit on. Same greedy idea, O(n) per bit.

## Edge Cases

- Single element: 0.
- All zeros: 0.
- Values up to 2^31 - 1, so bit 31 must be part of the walk even if it is always 0.
- Two identical numbers: XOR 0, but a different pair may win.

## Common Mistakes

- Walking bits 0..31 (LSB first), which greedily optimizes the wrong end.
- Using a 31-bit loop that drops the high bit of large values if you started at 30 on a 32-bit max.
- Inserting after querying in a way that the first number never pairs (insert all, then query all, avoids this).

## Interview Takeaway

Max XOR of two numbers: bit trie 31..0, at each bit take the opposite child when it exists.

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
