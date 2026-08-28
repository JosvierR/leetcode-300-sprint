# 064. Generate Parentheses

LeetCode: https://leetcode.com/problems/generate-parentheses/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Given n pairs, list every string of n '(' and n ')' that is correctly matched. Order of the list does not matter, but every valid nesting shape should appear once.

## Pattern Recognition

This sits in the stack category because validity is a stack property, but the interview solution is backtracking: grow a path while maintaining counts of open and close so the path is always a valid prefix.

## Brute Force Approach

Generate every string of 2n characters from '(' and ')', then filter with a stack checker. There are 2^(2n) candidates, most invalid.

### Complexity

Time: O(2^{2n} * n)

Space: O(n)

## Optimal Approach

DFS with two counters. You may append '(' if opened < n. You may append ')' if closed < opened (never more closers than openers in any prefix). The path list is the current partial string and acts like a stack: append to go deeper, pop to backtrack. When the path length hits 2n, record a copy.

## Why It Works

A prefix is valid iff it has no unmatched closer (closed <= opened) and it does not use more than n openers. Those two inequalities generate exactly the Catalan-many well-formed strings and never produce a dead invalid suffix. Backtracking explores the binary choice at each step without repeating work.

## Walkthrough

n = 2. Start path=[], opened=0, closed=0.

Must open first: path='(', opened=1.
From here two choices:
- open again: path='((', then close twice -> '(())'
- close: path='()', opened=1, closed=1, then must open: '()(', then close: '()()'

The tree never tries ')(' because closed < opened fails at the start. Result: ['(())', '()()'].

## Complexity

Time: O(4^n / sqrt(n))

Space: O(n)

## Alternative Approaches

An explicit stack of characters is the same path array. Closing the problem with a BFS of prefixes also works but uses more memory for the queue of strings.

## Edge Cases

- n = 1 yields only '()'.
- n = 0 if allowed yields [''].
- Do not reuse the same path buffer without copying when you store a result.

## Common Mistakes

- Allowing closed > opened, which emits invalid strings.
- Comparing closed < n instead of closed < opened, which permits crossing.
- Forgetting to pop on backtrack, so later branches share leftover characters.

## Interview Takeaway

Generate only valid prefixes: open while you have quota, close only when a matching opener is still unmatched.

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
