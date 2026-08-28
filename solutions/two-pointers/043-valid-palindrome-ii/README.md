# 043. Valid Palindrome II

LeetCode: https://leetcode.com/problems/valid-palindrome-ii/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Check whether a string can become a palindrome after deleting at most one character. You may delete zero characters (already a palindrome) or exactly one. You may not rearrange. Unlike Valid Palindrome I, every character counts; there is no alphanumeric filter.

## Pattern Recognition

A palindrome scan until the first mismatch. At most one deletion means you get exactly one chance to skip either the left character or the right character, then the rest of that range must be a strict palindrome. You do not keep recursing; a second mismatch after the skip is fatal.

## Brute Force Approach

For every index, delete that character and test whether the remainder is a palindrome, plus one test with no deletion. O(n^2) palindrome scans. Too slow once n is tens of thousands, which is the usual constraint.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Run two pointers from the ends. While characters match, move inward. On the first mismatch, try two candidate ranges: [left+1, right] (delete left) and [left, right-1] (delete right). Each candidate is checked with a strict palindrome helper that is not allowed any further deletion. If either helper succeeds, return True. If the outer scan never mismatches, return True.

## Why It Works

Until the first mismatch the string is already palindromic on the outside, so those characters must stay. The one allowed deletion must be one of the two characters that broke the pair; deleting anything further inward cannot fix this outer mismatch. After that single skip, no more deletions remain, so the rest is a yes/no palindrome test. Greedy 'always skip the left one' is wrong, which is why both options are tried.

## Walkthrough

s = 'radarr'. Pair r with r, then a with r at left=1, right=4. Skip left and the slice indices 2..4 is 'dar', which is not a palindrome. Skip right and indices 1..3 is 'ada', which is. True. For 'abc', the first pair a/c already mismatches; both remainders 'bc' and 'ab' fail, so False.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Already a palindrome: never take the skip branch
- Exactly one extra character in the middle of an odd palindrome
- The character to delete is at an end
- Two mismatches that cannot be repaired by a single skip
- Two-character string that differs: deleting either leaves one character, which is a palindrome

## Common Mistakes

- Skipping non-alphanumeric characters as in problem 125; this problem uses the raw string
- Continuing to skip after the first mismatch (that would allow many deletions)
- Only trying one of the two skip directions
- Slicing the string for each helper call, which quietly becomes O(n^2) memory and time

## Interview Takeaway

At most one deletion on a palindrome is: scan until the first mismatch, then strictly check both 'skip left' and 'skip right' remainders.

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
