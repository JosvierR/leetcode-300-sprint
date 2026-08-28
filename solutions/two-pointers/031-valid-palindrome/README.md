# 031. Valid Palindrome

LeetCode: https://leetcode.com/problems/valid-palindrome/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Decide whether a string reads the same forward and backward after you throw away every character that is not a letter or digit and ignore case. Punctuation, spaces, and symbols do not count. The empty filtered string is a palindrome.

## Pattern Recognition

A palindrome is defined by pairing characters from the outside in. Two indices start at the ends of the raw string and walk toward the middle. Each index skips junk until it lands on an alphanumeric character, then the pair is compared with casefold. That is the opposite-ends two-pointer scan, not a sliding window and not a stack of tokens.

## Brute Force Approach

Build a new string that keeps only alphanumeric characters, casefold it, and compare it to its reverse. Correct, but it allocates a filtered copy and a reversed copy before doing any real work.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Place left at index 0 and right at the last index. While they have not crossed, advance left until it hits an alphanumeric character (or meets right), and do the same leftward for right. Compare the two characters with casefold. A mismatch is an immediate no. A match moves both indices inward and the loop continues. When the pointers meet, every kept pair matched, so the answer is yes. No extra string is built.

## Why It Works

The filtered palindrome is fully determined by the sequence of kept characters. Pairing the first kept character with the last, the second with the second-to-last, and so on, is necessary and sufficient. Skipping non-alphanumeric characters is just walking that sequence without materializing it. Casefold makes the comparison alphabet-case-blind without changing positions.

## Walkthrough

s = 'Ab, c  BA!'. Start left=0 ('A'), right=8 ('!'). Right is not alphanumeric, so it slides to 7 ('A'). 'A' casefolds equal to 'A'. Advance to left=1 ('b'), right=6 ('B'). Both alphanumeric and casefold equal. Advance to left=2 (','), right=5 (' '). Left skips comma and spaces to 4 ('c'); right skips spaces to 4. Pointers have met, so the remaining middle character does not need a partner. True.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Filter into a list of casefolded alphanumeric characters, then check `filtered == filtered[::-1]`. Same time, extra O(n) memory, simpler to type if the interviewer is not pressing for constant space.

## Edge Cases

- Empty string or a string of only punctuation: vacuously true
- Single alphanumeric character
- Mixed case that should still match, e.g. 'Aa'
- Digits count as alphanumeric and must pair like letters
- All junk in the middle between two matching letters

## Common Mistakes

- Using lower() on the whole string first, then forgetting to skip non-alnum on the copy
- Treating underscore as a letter (isalnum is False for '_')
- Comparing without case folding so 'A' and 'a' fail
- Moving only one pointer after a successful compare, which desynchronizes the pairs

## Interview Takeaway

For a palindrome on a filtered view of a string, skip junk in place with two pointers instead of building the filtered copy.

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
