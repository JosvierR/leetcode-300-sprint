# 050. Minimum Window Substring

LeetCode: https://leetcode.com/problems/minimum-window-substring/

Difficulty: Hard

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Return the shortest contiguous piece of s that covers every character of t with at least the required multiplicity. If no piece of s can cover t, return the empty string. Extra letters in the piece are allowed; missing required letters are not.

## Pattern Recognition

Variable window with a coverage invariant. s[right] enters; if that letter's have count just reached need[letter], one more required letter type is satisfied and missing drops. The window is valid when missing == 0 (every key in need is fully covered). While valid, record the slice if it is the shortest so far, then s[left] leaves. If that eviction breaks a need count, missing rises and the window becomes invalid, so you stop shrinking.

## Brute Force Approach

For every pair of endpoints, count letters in s[i:j+1] and check whether that bag covers t. Keep the shortest covering slice.

### Complexity

Time: O(n^2 * alphabet)

Space: O(alphabet)

## Optimal Approach

Build need and set missing to the number of distinct keys. Expand right across s. After each enter, while the window covers t, it is a candidate: store start/length if smaller, then drop s[left] and advance left. The first time an eviction makes some required letter fall short, the inner loop stops and right continues. At the end, slice s using the stored best start and length, or return '' if no valid window ever appeared.

## Why It Works

Once a window covers t, any longer window that still includes this range is worse, so you should shrink from the left as far as coverage allows. The first index that breaks coverage must stay out; the next useful window will have to pick up a later copy of that letter on the right. left and right each move at most n times, and missing lets you test coverage in O(1).

## Walkthrough

s = "KABCKA", t = "KA". need = {K:1, A:1}, missing = 2. K enters: have K=1, missing=1. A enters: have A=1, missing=0. Window 'KA' length 2 is recorded. A is about to stay; K leaves, have K=0, missing=1. Window is now invalid. B and C enter; they are not in need. K enters: have K=1, missing=0. Window 'ABCK' length 4 is worse. Shrink: A leaves (missing=1). A enters at the end: missing=0 again. Shrink B then C (neither is required) until the window is 'KA' length 2. Answer 'KA'.

## Complexity

Time: O(n + m)

Space: O(n + m)

## Alternative Approaches

Filter s down to (index, char) pairs that appear in t before sliding; the window logic is unchanged but skips letters that can never affect coverage. Helpful when t is tiny and s is huge.

## Edge Cases

- t longer than s, or a letter in t that never appears in s: ''.
- t is already a prefix or suffix of s: that short slice should win if nothing smaller covers.
- Duplicate letters in t: covering one copy is not enough.
- Several covering windows of the same length: any shortest is accepted; this code keeps the first.

## Common Mistakes

- Decrementing missing on every extra copy of a letter instead of only when have first hits need.
- Shrinking past the last letter that still keeps the window valid and then forgetting to restore missing.
- Building the answer string on every shrink instead of storing indices (slow and easy to get wrong).
- Treating t as a set and ignoring required counts greater than one.

## Interview Takeaway

Minimum covering window: expand until have meets need, then shrink left until it doesn't.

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
