# 047. Longest Substring Without Repeating Characters

LeetCode: https://leetcode.com/problems/longest-substring-without-repeating-characters/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Find the longest contiguous slice of a string in which every character is unique. Return that length (zero if the string is empty).

## Pattern Recognition

A variable window [left, right] is valid when it contains no repeated character. The character at right enters. If it already lives inside the window, everything from left through its previous index must leave: jump left to last_seen[char] + 1. Invalid means 'this character appears twice in [left, right]'. After the jump, the window is unique again. last_seen stores the latest index of each character so the jump is O(1).

## Brute Force Approach

From every start index, grow an end index while a set stays unique, then restart. Each start can scan the rest of the string.

### Complexity

Time: O(n^2)

Space: O(min(n, alphabet))

## Optimal Approach

right walks once. On each step s[right] enters the window and last_seen is consulted. If the previous occurrence is still inside [left, right], slide left just past that occurrence so the duplicate leaves. Then record last_seen[char] = right and update best with the current width. Characters between the old left and the new left leave without being scanned one-by-one because the index map already knows where the clash is.

## Why It Works

Once a duplicate appears, any window that still includes the earlier copy is invalid, and any window that starts even further left is a subset of that invalid range. Jumping left to last_seen + 1 is therefore the leftmost still-valid start. Because left only moves forward, each index enters and leaves at most once.

## Walkthrough

s = "abacb". a enters: window 'a', last={a:0}, best=1. b enters: window 'ab', last={a:0,b:1}, best=2. a enters; last a is 0 which is still in the window, so left jumps to 1 and the first a leaves. Window is now 'ba', last a=2, best=2. c enters: window 'bac', best=3. b enters; last b is 1 which is still in [1,4], so left jumps to 2 and that b leaves. Window 'acb', best stays 3. Answer 3.

## Complexity

Time: O(n)

Space: O(min(n, alphabet))

## Alternative Approaches

A frequency map plus a while loop that decrements s[left] until the incoming char's count is 1 is equivalent; the index-jump version just collapses those left moves into one assignment.

## Edge Cases

- Empty string: length 0.
- All identical characters: answer 1.
- All unique: answer is the full length.
- A repeat that sits left of the current window must be ignored (stale last_seen).

## Common Mistakes

- Moving left to last_seen[char] + 1 even when that index is already left of the window, which can shrink left backwards.
- Using a set without recording indices, then sliding left one step at a time but forgetting to drop last_seen.
- Updating last_seen before checking the previous index, which hides the duplicate.

## Interview Takeaway

Unique-char windows jump left to one past the last sighting of the incoming duplicate.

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
