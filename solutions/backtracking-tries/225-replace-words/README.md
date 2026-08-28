# 225. Replace Words

LeetCode: https://leetcode.com/problems/replace-words/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

A sentence of space-separated words, plus a list of roots. Replace each word with the shortest root that is a prefix of it. If no root matches, leave the word alone.

## Pattern Recognition

Trie of roots with is_end marking a complete root. For each sentence token, walk character by character and stop at the first is_end: that path is the shortest matching root because any other root prefix would have ended earlier.

## Brute Force Approach

For each token, test every dictionary word as a prefix and keep the shortest match. O(tokens * dict * length). Fine for tiny tests, not the intended structure.

### Complexity

Time: O(T * D * L)

Space: O(1)

## Optimal Approach

Insert every root into a trie. Split the sentence. For a token, walk the trie; if a child is missing, return the original token; if is_end fires, return the prefix built so far. Join tokens with spaces.

## Why It Works

The shortest root prefix is the first terminal you hit on the unique path that spells the word. Longer roots sit deeper, so continuing past the first is_end would pick a longer replacement, which the problem forbids.

## Walkthrough

dictionary = ['un', 'unit'], sentence = 'the unused units'.

Trie: u-n (is_end) -i-t (is_end).

'the': no child t from root, stays 'the'.
'unused': u-n hits is_end, replace with 'un' (do not continue to 'unit').
'units': same, 'un'.

Result: 'the un un'.

## Complexity

Time: O(total dict characters + sentence length)

Space: O(total dict characters)

## Edge Cases

- A word that equals a root: replaced by itself.
- Two roots where one is a prefix of the other: always take the shorter.
- No root matches: original word.
- Single-letter roots that swallow many words.

## Common Mistakes

- Continuing the walk to the longest root instead of stopping at the first is_end.
- Matching a root that is not a prefix (substring in the middle).
- Joining with the wrong separator or dropping words.

## Interview Takeaway

Replace words: trie the roots, walk each token, stop at the first terminal so you get the shortest root.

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
