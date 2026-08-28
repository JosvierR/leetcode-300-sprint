# 057. Find All Anagrams in a String

LeetCode: https://leetcode.com/problems/find-all-anagrams-in-a-string/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

List every start index in s where a block of length len(p) is an anagram of p. Order inside the block does not matter; the letter counts must match.

## Pattern Recognition

Same fixed-length frequency window as permutation-in-string. s[index] enters. When the window is longer than p, s[index - width] leaves. Valid means window counts equal need counts; then the start index is index - width + 1. Collect every valid start instead of stopping at the first match.

## Brute Force Approach

Sort p. For every start, sort s[i:i+len(p)] and compare. Or count from scratch at each start.

### Complexity

Time: O(n m)

Space: O(1)

## Optimal Approach

Build need from p. Slide a window of that length over s, incrementing the incoming letter and decrementing the outgoing one once the window is full. Whenever the two 26-length arrays match, append the current start. Return the list (possibly empty).

## Why It Works

An anagram is a permutation, so the histogram test is exact. Overlapping windows share m-1 characters; updating two bins reuses that overlap. Finding all starts is the same scan as checking existence, just with a list instead of an early return.

## Walkthrough

s = "abab", p = "ab". width = 2, need = {a:1, b:1}. a enters. b enters: window matches, start 0. a enters and the first a leaves: window 'ba' still matches, start 1. b enters and the first b leaves: window 'ab' matches, start 2. Answer [0, 1, 2].

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

A rolling difference of 26 bins, or a matched-bin counter, avoids array equality. Hashing sorted slices is shorter to write and much slower.

## Edge Cases

- p longer than s: empty list.
- p equals s: [0].
- No anagram anywhere: [].
- Overlapping hits, as in 'abab' / 'ab', must all be reported.

## Common Mistakes

- Recording the right index instead of the start (off by width - 1).
- Clearing the window counts instead of subtracting the outgoing character.
- Using a set, which cannot see that 'aab' is not an anagram of 'abb'.

## Interview Takeaway

All anagram starts are the permutation window with every match recorded, not just the first.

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
