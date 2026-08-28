# 019. Roman to Integer

LeetCode: https://leetcode.com/problems/roman-to-integer/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Roman numerals are a sum of letter values, except a smaller symbol immediately before a larger one is subtracted instead of added. IV is 4, IX is 9, XL is 40, and the same idea applies at 400 and 900. Given a well-formed numeral, evaluate that signed sum.

## Pattern Recognition

Local lookahead on a value table. You do not need to parse subtractive pairs as special tokens. At each index, compare the current value to the next one: smaller means this character is the left half of a subtractive pair, so subtract; otherwise add.

## Brute Force Approach

Replace the six subtractive substrings (CM, CD, XC, XL, IX, IV) with their values first, then add whatever single letters remain. That works but is easy to get order-wrong if you replace greedily in the wrong sequence. Recursively splitting on pair boundaries is heavier than a single pass.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Map each Roman letter to its integer. Scan left to right. If the current value is strictly less than the next letter's value, subtract the current value; else add it. The last character has no next letter, so it is always added. The running total is the Arabic value.

## Why It Works

In a valid numeral, a subtractive pair is exactly a rise in value from one character to the next. Subtracting the left character and later adding the right one yields (right - left), which is the pair's contribution. Non-decreasing steps are ordinary additive terms. Because subtractive pairs never nest or overlap, a one-token lookahead is a complete parser.

## Walkthrough

s = 'CMXLIX'. C=100 is less than M=1000, so total = -100. M is not less than X, add 1000 -> 900. X=10 is less than L=50, subtract -> 890. L added -> 940. I=1 is less than X=10, subtract -> 939. X added -> 949. Check: CM=900, XL=40, IX=9, sum 949.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Walk right to left, always add, and subtract when the current value is less than the running 'max seen to the right'. Same O(n), one extra variable.

## Edge Cases

- Single character such as 'M' or 'I'
- Purely additive string such as 'XXVII'
- Stacked subtractive pairs such as 'CMXLIX'
- The smallest subtractive pair 'IV' and the largest 'CM'
- A long run of the same letter such as 'MMM'

## Common Mistakes

- Adding every letter and only handling pairs in a separate regex, which double-counts if you are not careful
- Comparing to the previous character instead of the next, which signs the pair backwards
- Forgetting the last index has no neighbor and must be added
- Hard-coding only IV and IX and missing XL, XC, CD, CM

## Interview Takeaway

Roman to integer is a signed scan: subtract when the current value is smaller than the next, otherwise add.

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
