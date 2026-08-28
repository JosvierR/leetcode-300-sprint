# 079. Remove All Adjacent Duplicates In String

LeetCode: https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/

Difficulty: Easy

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Repeatedly delete any two adjacent equal letters until none remain. Deletions can cascade: after a pair vanishes, the new neighbors might also match.

## Pattern Recognition

The remaining prefix is a stack with no two consecutive equals at the top. A new letter either cancels the top or becomes the new top.

## Brute Force Approach

Scan with a string builder, and whenever you delete, restart from the beginning. Quadratic copying.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

For each character, if it equals the stack top, pop (the pair is gone). Otherwise push. Cascades are automatic: after a pop, the next character compares against the new top.

## Why It Works

Any two adjacent equals should disappear, and only the most recently unmatched letter can participate in the next pair. That is LIFO. Each character is pushed and popped at most once.

## Walkthrough

s = 'abbaca'

- a: push. ['a']
- b: push. ['a','b']
- b: equals top, pop. ['a']
- a: equals top, pop. []
- c: push. ['c']
- a: push. ['c','a']

'ca'. The inner 'bb' vanished, then the two 'a's became adjacent and vanished too.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- No duplicates: the string is unchanged.
- Entire string cancels to empty.
- Odd-length run of the same letter leaves one copy.
- Single character.

## Common Mistakes

- Removing a whole run at once when the problem only removes pairs (three 'a's should become one 'a').
- Using two pointers on a string you are shrinking without care, missing a cascade.
- Comparing to stack[-1] without checking the stack is non-empty.

## Interview Takeaway

Adjacent pair deletion is a stack: equal to the top means pop, else push.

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
