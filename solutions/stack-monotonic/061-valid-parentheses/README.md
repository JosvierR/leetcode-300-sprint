# 061. Valid Parentheses

LeetCode: https://leetcode.com/problems/valid-parentheses/

Difficulty: Easy

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

A string of brackets is valid when every closer matches the most recent unmatched opener of the same type, and nothing is left unmatched at the end. Openers can nest, but they cannot cross: a closer must pair with the innermost still-open bracket.

## Pattern Recognition

This is the textbook stack problem. The last opener that has not been closed is the only one a closer is allowed to match, which is exactly LIFO order.

## Brute Force Approach

Enumerate every pairing of openers and closers and check that pairs nest correctly. The number of pairings grows with Catalan numbers, so this is slower and harder to implement than a linear scan.

### Complexity

Time: O(C_n * n)

Space: O(n)

## Optimal Approach

Scan left to right. Push every opener. On a closer, the stack top must be the matching opener; otherwise the string is invalid. Pop that opener and continue. At the end the stack must be empty so no opener was left hanging.

## Why It Works

Validity is a last-in-first-out property of unmatched openers. The stack stores exactly the unmatched prefix. A closer is legal only if it cancels the current top; any other closer would cross or mismatch. An empty stack at the end means every push had a matching pop.

## Walkthrough

s = '{[()]}'

- '{': push. stack = ['{']
- '[': push. stack = ['{', '[']
- '(': push. stack = ['{', '[', '(']
- ')': top is '(', match, pop. stack = ['{', '[']
- ']': top is '[', match, pop. stack = ['{']
- '}': top is '{', match, pop. stack = []

Empty stack, so the string is valid. Contrast with '{[(])}': after '(', the next ']' does not match '(', so we reject immediately.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Empty string is valid.
- A closer with an empty stack is invalid.
- A leftover opener at the end is invalid.
- Same-type nesting '([])' is valid; crossing '([)]' is not.

## Common Mistakes

- Using a counter instead of a stack, which cannot detect crossing pairs.
- Forgetting to check the stack is empty after the scan.
- Comparing the closer to a hardcoded opener instead of a map, and missing one of the three types.

## Interview Takeaway

Unmatched openers live on a stack; a closer is valid only when it pops the current top.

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
