# 292. Find the Difference

LeetCode: https://leetcode.com/problems/find-the-difference/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

String t is string s after one extra character has been inserted anywhere. Characters may repeat. Return that extra character.

## Pattern Recognition

XOR cancellation. A value XOR itself is 0, and 0 XOR x is x. XOR every character code of s and of t; every original letter appears twice and dies, the inserted letter appears once and remains.

## Brute Force Approach

Count frequencies in s and in t (maps or 26-length arrays) and return the letter whose count is one higher in t. Sorting both and scanning for the first mismatch also works.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Initialize an integer accumulator to 0. XOR in ord(ch) for every character of s, then of t. The leftover integer is the extra character's code; convert with chr. Order does not matter; one loop over s + t is the same.

## Why It Works

XOR is commutative, associative, and its own inverse. The multiset of characters in s appears in t plus one extra symbol. Pairing each s-character with a matching t-character cancels those bits; the unpaired code is the answer. Working on integer codes is enough because the alphabet is ordinary characters.

## Walkthrough

s = 'abcd', t = 'cabed'. XOR stream a,b,c,d,c,a,b,e,d. Pairs a,b,c,d cancel, leftover is e. If the extra letter were a duplicate, s = 'a', t = 'aa', the two a's from t and one from s leave a single a.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

`chr(sum(map(ord, t)) - sum(map(ord, s)))` or two 26-bucket counts. XOR is the bit-trick version and uses constant extra space without large intermediate sums.

## Edge Cases

- s empty, t is a single character
- Extra character is a duplicate of one already in s
- Extra character sits at the front, middle, or end of t

## Common Mistakes

- Using a set, which collapses duplicates and fails on 'a' vs 'aa'
- Subtracting sums of codes without considering that the extra character's code is what you want—that actually works, but overflow worries appear in fixed-width languages; XOR avoids the sum
- Comparing sorted strings and returning the last character of t without checking the first mismatch index

## Interview Takeaway

The extra character is the XOR of all codes in s and t: paired letters cancel, the new one remains.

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
