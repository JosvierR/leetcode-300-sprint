# 049. Permutation in String

LeetCode: https://leetcode.com/problems/permutation-in-string/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Decide whether s2 contains any contiguous block whose letter counts match s1 exactly. Order inside that block does not matter; it only has to be an anagram of s1.

## Pattern Recognition

Fixed window of length len(s1). Valid means the 26-bin count of the window equals the need count of s1. On each step s2[index] enters on the right. When the window would exceed width, s2[index - width] leaves on the left. After that pair of updates, compare the two count arrays.

## Brute Force Approach

Sort s1 once. For every start in s2, take the next len(s1) characters, sort them, and compare. Or generate every permutation of s1 and search; that explodes.

### Complexity

Time: O(n m log m)

Space: O(m)

## Optimal Approach

Build need from s1. Slide a window of that same length across s2. Increment the entering letter, and once the window is full, decrement the letter that just left. A match of the two frequency arrays means the current block is a permutation of s1, so return True. If the right pointer finishes without a match, return False.

## Why It Works

Two strings are permutations of each other iff they have the same character histogram. A window of exactly len(s1) is the only length that can match that histogram, so shrinking or growing is unnecessary. Each index of s2 enters once and leaves once.

## Walkthrough

s1 = "adc", s2 = "dcda". need = {a:1, d:1, c:1}, width = 3. d enters: window {d:1}. c enters: {d:1, c:1}. d enters: {d:2, c:1} against the block 'dcd' — not equal. a enters and the first d leaves: window {c:1, d:1, a:1}, which equals need. Return True (the block 'cda').

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Track a `matched` integer of how many of the 26 bins currently equal need, and update it on each increment/decrement so you never compare full arrays. Same complexity, tighter inner loop.

## Edge Cases

- len(s1) > len(s2): impossible, False.
- s1 equals s2: True.
- Matching counts appear only at the very end of s2.
- Repeated letters in s1 that s2 never concentrates into one window: False.

## Common Mistakes

- Using a window longer or shorter than s1.
- Decrementing the leaving character before the window has actually reached width.
- Comparing sorted slices at every step (correct but slower) and calling it linear.

## Interview Takeaway

Permutation search is a fixed-length frequency window: enter one, leave one, compare counts.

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
