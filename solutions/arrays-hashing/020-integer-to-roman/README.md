# 020. Integer to Roman

LeetCode: https://leetcode.com/problems/integer-to-roman/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Convert a positive integer into its canonical Roman representation. The numeral should use the standard subtractive shortcuts (4, 9, 40, 90, 400, 900) rather than four identical letters in a row, and it should use as few symbols as the usual greedy form allows.

## Pattern Recognition

Greedy by denomination, just like making change when the coin system is canonical. List value/symbol pairs from largest to smallest, including the six subtractive compound symbols, and peel as many of each as the remainder allows.

## Brute Force Approach

Build the string from repeated 1s and then replace runs with V, X, and so on, finally substituting IIII with IV. That is a pile of special cases. Searching all concatenations of symbols that sum to num is exponential and needs a uniqueness rule to pick the canonical form.

### Complexity

Time: O(num)

Space: O(num)

## Optimal Approach

Store the thirteen (value, symbol) pairs: 1000/M, 900/CM, 500/D, 400/CD, 100/C, 90/XC, 50/L, 40/XL, 10/X, 9/IX, 5/V, 4/IV, 1/I. For each pair, take count = num // value, append symbol count times, and set num %= value. Concatenate. Because the list already contains the subtractive forms, you never emit four identical digits.

## Why It Works

The Roman system with subtractive pairs is a canonical coin system for 1..3999: the greedy choice of the largest available symbol never blocks a better combination. Including 900, 400, 90, 40, 9, and 4 as first-class denominations is what makes greedy correct; without them greedy would emit IIII instead of IV. Each step strictly decreases num, so the loop terminates with a unique remainder-zero representation.

## Walkthrough

num = 247. 247 // 100 = 2 -> 'CC', remainder 47. 47 // 40 = 1 -> 'XL', remainder 7. 7 // 5 = 1 -> 'V', remainder 2. 2 // 1 = 2 -> 'II'. Result 'CCXLVII'. Another pass: 94 takes XC once (remainder 4) then IV once, giving 'XCIV'.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

Four parallel arrays for thousands, hundreds, tens, and ones, indexed by each decimal digit. Same result, more tables to memorize.

## Edge Cases

- 1 maps to I and 3999 maps to MMMCMXCIX
- Values that hit a subtractive pair exactly: 4, 9, 40, 90, 400, 900
- A value just below a subtractive pair, such as 3 or 8
- Multiples of 1000 only
- A mixed number that uses several subtractive pairs, such as 944

## Common Mistakes

- Omitting the six subtractive denominations and then trying to patch IIII after the fact
- Sorting pairs ascending, which emits tiny symbols first
- Using a loop of 1s instead of divmod, which is slower to explain and easier to off-by-one
- Building with string concatenation in a huge loop when a parts list is enough (constraints are tiny either way)

## Interview Takeaway

Integer to Roman is greedy change-making once 4, 9, 40, 90, 400, and 900 sit in the denomination list.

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
