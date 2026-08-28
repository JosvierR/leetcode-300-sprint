# 042. Reverse Vowels of a String

LeetCode: https://leetcode.com/problems/reverse-vowels-of-a-string/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Reverse only the vowels in a string. Consonants, digits, and punctuation keep their positions. Vowels are a, e, i, o, u in either case. The letter y is not a vowel here. Return a new string because Python strings are immutable.

## Pattern Recognition

Same inward two-pointer reverse as the full-string reverse, but each pointer skips non-vowels before swapping. It is the palindrome skip-junk idea applied as a mutation of a selected subsequence.

## Brute Force Approach

Collect all vowels into a list, reverse that list, then scan the string again replacing each vowel with the next item from the reversed list. Extra O(vowel count) memory and two passes. Fine, but the two-pointer swap does it in one pass over a character array.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Turn the string into a list of characters. left and right walk inward. Advance left until it sits on a vowel (or meets right); decrement right until it sits on a vowel. Swap those two characters, then step both inward and repeat. Join the list at the end. Using a set of ten vowel characters makes the membership test O(1).

## Why It Works

The non-vowel subsequence is already in its final positions. The vowel subsequence must be reversed. Pairing the first remaining vowel with the last, and so on, is exactly that reversal. Skipping consonants is how you iterate the vowel subsequence without extracting it.

## Walkthrough

s = 'BAtman'. chars = [B, A, t, m, a, n]. left finds 'A' at index 1, right finds 'a' at index 4. Swap: [B, a, t, m, A, n]. Pointers move to 2 and 3, both consonants, they meet without another vowel pair. Result 'BatmAn'.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- No vowels: the string is unchanged
- All vowels: this reduces to a full reverse
- A single vowel: nothing to swap
- Uppercase and lowercase both count and must keep their case after moving
- y is not swapped

## Common Mistakes

- Forgetting uppercase vowels in the set
- Treating 'y' as a vowel
- Trying to assign into the Python string instead of a list
- Swapping even when one pointer landed on a consonant because the skip loops used the wrong bound

## Interview Takeaway

To reverse a subsequence in a string, two pointers skip everything else and swap only the characters that belong to that subsequence.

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
