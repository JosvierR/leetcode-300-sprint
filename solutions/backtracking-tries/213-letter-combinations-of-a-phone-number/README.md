# 213. Letter Combinations of a Phone Number

LeetCode: https://leetcode.com/problems/letter-combinations-of-a-phone-number/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Map a string of digits 2-9 to every word you can type on a phone keypad, one letter per digit, in order.

## Pattern Recognition

Cartesian-product backtracking. Choice: which letter for digits[index]. Constraint: the letter comes from that digit's map. Recurse to index+1. Undo the letter. No pruning beyond the map; every branch is valid.

## Brute Force Approach

Nested loops, one per digit, with a hardcoded maximum length. Backtracking is the same idea with a variable number of digits.

### Complexity

Time: O(4^n * n)

Space: O(n)

## Optimal Approach

If digits is empty, return []. Otherwise DFS: at index, loop letters for that digit, append, recurse, pop. Join the path at the leaf. Digit 7 and 9 have four letters, which is why the bound is 4^n.

## Why It Works

Each position is independent given the digit. The tree is a product of the letter lists. Undo lets a single path buffer generate the whole product.

## Walkthrough

digits = '29'. 2 -> abc, 9 -> wxyz.

- 'a' then 'w'..'z' -> aw ax ay az
- 'b' then those four
- 'c' then those four

Twelve strings. Empty digits never enter the tree; returning [] (not ['']) is the usual spec.

## Complexity

Time: O(4^n * n)

Space: O(n)

## Edge Cases

- Empty digits -> [].
- One digit -> its three or four letters as one-character strings.
- A mix of 7/9 (four letters) and 2-6/8 (three).

## Common Mistakes

- Including digit 0 or 1 in the map.
- Returning [''] for an empty input.
- Building strings with + at every step without a path list; still fine, but remember to pass a new string so siblings do not share mutations.

## Interview Takeaway

Phone letters: one choice per digit from a fixed map, recurse to the next digit, undo.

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
