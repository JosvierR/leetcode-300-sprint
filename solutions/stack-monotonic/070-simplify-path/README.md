# 070. Simplify Path

LeetCode: https://leetcode.com/problems/simplify-path/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Turn a Unix absolute path into its canonical form: no '.', no '..', no extra slashes, and it always starts with a single '/'. '..' climbs to the parent, and climbing above root stays at root.

## Pattern Recognition

Split on '/' and treat the remaining tokens as a stack of directory names. '.' and empty tokens (from '//' or a trailing slash) are no-ops. '..' pops if possible.

## Brute Force Approach

Walk the string character by character, maintaining the same stack. Splitting first is just a cleaner tokenizer.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

path.split('/') yields names, empty strings, '.', and '..'. Skip empties and '.'. On '..', pop if the stack is not empty. Any other token is a real directory name, including names that contain dots like 'a.b'. Join the stack with '/' and prefix a leading slash. An empty stack means root: '/'.

## Why It Works

Canonicalization is exactly 'apply directory changes in order'. The stack is the list of directories still on the path after each change. Root has no parent, so popping an empty stack is ignored.

## Walkthrough

path = '/a/./b/../../c/'

tokens: '', 'a', '.', 'b', '..', '..', 'c', ''
- skip ''
- push a. ['a']
- skip '.'
- push b. ['a', 'b']
- '..' pop b. ['a']
- '..' pop a. []
- push c. ['c']
- skip ''

Join -> '/c'.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Root only: '/' or '///' or '/.' or '/..' all become '/'.
- Trailing slash is dropped.
- Directory names that look like '...' are real names, not parents.
- Hidden names like '.hidden' are real (they are not exactly '.' or '..').

## Common Mistakes

- Treating any token that starts with '.' as special.
- Popping '..' at root and introducing an error instead of staying at '/'.
- Returning an empty string for root instead of '/'.
- Not splitting on '/', then mishandling '//' .

## Interview Takeaway

Tokenize on slashes; the stack of names is the canonical path, with '..' as pop.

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
