# 231. Palindromic Substrings

LeetCode: https://leetcode.com/problems/palindromic-substrings/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Count how many contiguous slices of s are palindromes. Every single character counts, and overlapping palindromes each count separately ('aaa' contributes 6, not 1).

## Pattern Recognition

Same expand-around-center engine as longest palindromic substring, except every successful growth increments a counter instead of tracking a best window.

## Brute Force Approach

Test every s[i..j] with two pointers. Correct, O(n^3). The DP table pal[i][j] from the sibling problem counts in O(n^2) time and O(n^2) space.

### Complexity

Time: O(n^3)

Space: O(1)

## Optimal Approach

State of an expansion: the open palindrome (left, right). Transition: if the next outer pair matches, that larger window is a new palindrome; add one and grow. Base: n odd seeds (i, i) and n-1 even seeds (i, i+1). Each seed of length 1 or 2 that already matches is a palindrome. Traversal: every center, expanding until a mismatch or the string border. Space: O(1) extra; no table.

## Why It Works

Each palindromic substring has one center. Counting once per successful expansion therefore counts each palindrome once. Stopping at the first mismatch is safe because a longer window through a failed pair cannot be a palindrome.

## Walkthrough

s = 'abaa'. Odd centers: 'a'; 'b' grows to 'aba'; 'a'; 'a'. Even centers: 'ab' no; 'ba' no; 'aa' yes. The six palindromes are the four singles, 'aba', and 'aa'.

## Complexity

Time: O(n^2)

Space: O(1)

## Alternative Approaches

Boolean DP pal[i][j] as in longest palindrome; increment the answer whenever a cell is true. Same O(n^2) time, O(n^2) space. Manacher can count in O(n) from the radius array; skip it in interviews.

## Edge Cases

- Empty string counts 0; a single char counts 1
- All characters equal: every substring is a palindrome, count is n(n+1)/2
- No repeats: count equals n

## Common Mistakes

- Returning the length of the longest palindrome instead of the count
- Forgetting even-length expansions
- Counting only maximal palindromes and skipping the nested ones inside them

## Interview Takeaway

Palindromic substring count is expand-around-center: every successful grow is one palindrome.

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
