# 021. Longest Common Prefix

LeetCode: https://leetcode.com/problems/longest-common-prefix/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Given a list of strings, find the longest prefix that every string begins with. If they share nothing at the start, the answer is the empty string. The prefix cannot be longer than the shortest input.

## Pattern Recognition

Vertical scan: compare column i across all strings before moving to column i+1. The first mismatch or a string that runs out of characters is the cut. Equivalently, start from the first word and shrink that candidate whenever a later word disagrees.

## Brute Force Approach

The brute check tests every possible prefix of the first string against every other string. There are up to L candidate lengths and n strings, so you rescan prefixes over and over. A trie of all strings also works but is extra structure for a linear scan.

### Complexity

Time: O(n * L^2)

Space: O(1)

## Optimal Approach

Treat strs[0] as the reference. For each character index i, look at that index in every other word. If some word is shorter than i+1 or disagrees, return the reference sliced to i. If the reference is exhausted with no mismatch, the whole first string is a common prefix.

## Why It Works

A common prefix is a property of columns: position i is in the answer iff every string has an ith character and those characters are equal. The first failing column is therefore the exact length of the LCP. Scanning vertically finds that column without revisiting earlier agreements. Returning the reference slice reuses memory of the first string instead of building a new buffer character by character.

## Walkthrough

strs = ['interview', 'integer', 'internal']. Column 0-3 are i,n,t,e in every word. Column 4 is r vs g vs r. The g in 'integer' breaks the column, so return 'interview'[:4] = 'inte'. If the list were ['car', 'cart', 'carbon'], columns c,a,r all match and 'car' ends, so the answer is 'car'.

## Complexity

Time: O(S)

Space: O(1)

## Alternative Approaches

Horizontal scanning: set prefix = strs[0], then for each later word while not word.startswith(prefix): prefix = prefix[:-1]. Same asymptotic cost if you are careful, but the inner shrink can re-compare the same head many times. Divide-and-conquer LCP of halves is neat on paper and slower in practice.

## Edge Cases

- A single string, whose LCP is itself
- One empty string in the list, which forces an empty prefix
- No shared first character
- All strings identical
- The shortest string is a prefix of every other string

## Common Mistakes

- Comparing full strings for equality instead of prefixes
- Assuming the first string is the shortest
- Horizontal shrinking that forgets to cut when a later word is shorter
- Returning the first string when the list is empty (guard it)

## Interview Takeaway

Longest common prefix is the first vertical mismatch: scan columns, slice at the failure.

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
