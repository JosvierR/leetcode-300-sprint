# 280. Excel Sheet Column Number

LeetCode: https://leetcode.com/problems/excel-sheet-column-number/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Excel columns are labeled A, B, ..., Z, AA, AB, ... Convert a column title into its 1-based column number (A=1, Z=26, AA=27).

## Pattern Recognition

Base-26 positional numbering, except digits run from 1 to 26 rather than 0 to 25. Left-to-right Horner's rule: start at 0, for each character do number = number * 26 + (letter_index). Letter_index is ord(ch) - ord('A') + 1.

## Brute Force Approach

You could map length-1 titles, then length-2, and so on with nested loops. Unnecessary once you see it is a base conversion.

### Complexity

Time: O(26^L)

Space: O(1)

## Optimal Approach

One left-to-right pass. Each new character shifts the previous value one Excel place (multiply by 26) and adds the current letter's 1..26 value.

## Why It Works

A title c0 c1 ... c_{L-1} equals c0*26^{L-1} + c1*26^{L-2} + ... + c_{L-1}*26^0 with each ci in 1..26. Horner's method evaluates that polynomial without explicitly computing powers. There is no zero digit, so this is not quite standard base-26, but Horner still holds because the place values are powers of 26.

## Walkthrough

columnTitle = 'BY'. 'B' → 2. Then 'Y' → 2*26 + 25 = 77. Check: after Z (26) comes AA (27), so BA is 53, BY is 53+24=77.

## Complexity

Time: O(L)

Space: O(1)

## Alternative Approaches

The inverse problem (number to title) subtracts 1 before % 26 so that 26 maps to Z instead of a phantom digit 0.

## Edge Cases

- Single letter A and Z
- Title that wraps past Z, e.g. AA
- Long title near the upper length limit

## Common Mistakes

- Using 0-based letters (ord(ch)-ord('A')) without +1, which maps A to 0 and collapses the system
- Treating it as base 26 with a zero digit and trying to skip 'A' as a leading zero
- Iterating right-to-left and getting the power off by one

## Interview Takeaway

Excel titles are 1-indexed base-26: Horner from the left with `ord(ch) - ord('A') + 1`.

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
