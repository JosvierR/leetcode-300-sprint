# 048. Longest Repeating Character Replacement

LeetCode: https://leetcode.com/problems/longest-repeating-character-replacement/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

You may rewrite up to k letters in a contiguous slice. After those rewrites, the slice should be one repeated letter. Return the longest slice you can obtain.

## Pattern Recognition

The window [left, right] is valid when (window size) - (count of the most frequent letter in it) <= k: those leftover positions are exactly the ones you would rewrite. s[right] enters and its count, plus max_freq, is updated. If the window becomes invalid (too many letters that are not the majority), s[left] leaves until size - max_freq <= k again. You never need a tighter window than that; you only want the longest valid one.

## Brute Force Approach

For every pair of endpoints, count letters in that slice, take the max frequency, and accept the slice if its length minus that frequency is at most k.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Expand right through the string. Increment the incoming letter. max_freq is the highest count seen while expanding (the majority you would keep). While size - max_freq > k, decrement the letter at left and advance left so the extras leave. Then record the width. max_freq is allowed to be a historical peak: a strictly longer answer can appear only if some letter's count beats that peak, which the expand step already tracks.

## Why It Works

Inside a window the cheapest way to make every cell the same letter is to keep the current majority and rewrite the rest. If those rewrites exceed k, the window is too wide and the left end must leave. Because we only care about the maximum valid width, left never needs to move backward, and a slightly stale max_freq cannot hide a better answer: any improved window would require a larger majority count, which would raise max_freq when that letter entered.

## Walkthrough

s = "BAAAB", k = 1. B enters: counts B=1, max_freq=1, size-max=0 <= 1, best=1. A enters: A=1,B=1, size-max=1, best=2. A enters: A=2, max_freq=2, size-max=1, best=3. A enters: A=3, max_freq=3, size-max=1, best=4 (rewrite the leading B). B enters: A=3,B=2, size=5, 5-3=2 > 1, so the first B leaves; left=1, size=4, 4-3=1. best stays 4. Answer 4.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

You may recompute the true max of the 26 counts after every shrink; it is still O(n) and makes the invariant obvious, at a larger constant factor.

## Edge Cases

- k = 0: the answer is the longest run of a single letter already in the string.
- k >= n: the whole string is always valid.
- One distinct letter throughout: answer n regardless of k.

## Common Mistakes

- Using the frequency of s[right] instead of the max frequency in the window.
- Forgetting that the k replacements are spent on the minority letters, not on the majority.
- Recomputing max_freq from scratch incorrectly after shrinking and then shrinking too far.

## Interview Takeaway

A window can become one letter iff size minus its majority count is at most k.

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
