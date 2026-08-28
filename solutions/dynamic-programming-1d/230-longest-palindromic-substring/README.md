# 230. Longest Palindromic Substring

LeetCode: https://leetcode.com/problems/longest-palindromic-substring/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Return any longest contiguous slice of s that reads the same forwards and backwards. A single character is always a palindrome, so the answer is never empty for a non-empty string.

## Pattern Recognition

Expand around center. Every palindrome has a unique center: a character (odd length) or a gap between two characters (even length). Growing left and right while the ends match enumerates all of them in O(n^2). That is the interview default; a DP boolean table is the same complexity with more memory.

## Brute Force Approach

Check every substring s[i..j] for palindrome by a two-pointer scan. O(n^2) substrings times O(n) checks.

### Complexity

Time: O(n^3)

Space: O(1)

## Optimal Approach

For each index i, expand an odd palindrome centered at i (left=i, right=i) and an even palindrome centered at (i, i+1). While s[left]==s[right], the window is a palindrome; record it if it beats the best length, then step left-1 and right+1. There is no DP array here: the 'state' is the current (left, right) window, the transition is 'grow if the next pair matches', the bases are the n odd seeds and n-1 even seeds, and the traversal is every center from left to right. Space is O(1) besides the output slice.

## Why It Works

A palindrome is determined by its center and its radius. Every palindromic substring has exactly one center of the odd or even kind, so visiting all 2n-1 centers and growing until a mismatch enumerates each palindrome once. Keeping only the longest start and length is enough because the problem asks for one substring, not all of them.

## Walkthrough

s = 'ababd'. Centers in order: 'a'; even 'ab' fails. 'b' grows to 'aba' (indices 0..2), best becomes 3. Even 'ba' fails. 'a' grows to 'bab' (indices 1..3), length 3 does not replace. Even 'ab' fails. 'b'; even 'bd' fails. 'd'. Return s[0:3] = 'aba' (first longest; 'bab' is the same length).

## Complexity

Time: O(n^2)

Space: O(1)

## Alternative Approaches

DP: let pal[i][j] be true when s[i..j] is a palindrome. State pal[i][j] = (s[i]==s[j]) and (j-i < 2 or pal[i+1][j-1]). Base: every pal[i][i] is true, and pal[i][i+1] is true when the two chars match. Traversal: increasing length, so the inner pair is already filled. O(n^2) time and O(n^2) space; use it to show you know interval DP, then prefer expand. Manacher's algorithm is O(n) and is not expected.

## Edge Cases

- Single character
- Entire string is a palindrome
- No even palindrome (all unique adjacent pairs), answer is any longest odd one, often length 1
- Two equal longest palindromes; returning either is accepted

## Common Mistakes

- Expanding only odd centers and missing 'aa'
- Updating best on >= instead of > and unnecessarily rewriting a same-length answer, which is fine, but using a broken length formula right-left without +1 is not
- Building a new string on every expand instead of storing indices

## Interview Takeaway

Longest palindromic substring: expand around 2n-1 centers; it is the O(n^2) interview answer.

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
