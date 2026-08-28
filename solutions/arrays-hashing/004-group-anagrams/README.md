# 004. Group Anagrams

LeetCode: https://leetcode.com/problems/group-anagrams/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Partition a list of lowercase words so that each group contains every word that is an anagram of the others. Words that are not anagrams of each other go in different groups. Group order and order inside a group do not matter.

## Pattern Recognition

Hash map keyed by an anagram-invariant. Two words belong together exactly when they share the same character histogram. Encode that histogram as a 26-tuple (a hashable key), and append each word to the list stored under its key.

## Brute Force Approach

For each word, compare it against every group already started by testing anagram-ness (sort both or count). If a group matches, append; otherwise start a new group. Each anagram test costs work in the word length, and you may compare against many groups, so this is roughly quadratic in the number of words.

### Complexity

Time: O(n^2 * k)

Space: O(n * k)

## Optimal Approach

Create an empty map from 26-tuples to lists. For each word, build a length-26 count of its letters, freeze the counts as a tuple, and append the original word to that key's list. After one pass, the map values are the groups. Using the raw word as the key would split anagrams; using a sorted string also works but sorts every word.

## Why It Works

Anagrams are the equivalence classes of the relation 'same letter multiset'. The 26-count tuple is a complete invariant of that multiset: equal tuples iff same letters with same frequencies, independent of order. Hashing the tuple therefore buckets exactly the equivalence classes. Each word is processed once, and counting it is linear in its length, so total time is linear in the total number of characters.

## Walkthrough

strs = ['dog', 'god', 'cat', 'tac', 'odg']. 'dog' counts d=1, g=1, o=1; start a group [dog]. 'god' produces the same 26-tuple, so the group becomes [dog, god]. 'cat' is c=1, a=1, t=1; a new group [cat]. 'tac' matches that second key: [cat, tac]. 'odg' matches the first key: [dog, god, odg]. The map yields two groups.

## Complexity

Time: O(n * k)

Space: O(n * k)

## Alternative Approaches

A common key is `tuple(sorted(word))` (or `''.join(sorted(word))`). It is shorter to write and works for any comparable characters, but it costs O(k log k) per word instead of O(k). `Counter` is not hashable, so you would have to freeze it (`tuple(sorted(counter.items()))`) which is messier than a 26-tuple.

## Edge Cases

- A single word, or an empty input list: one group or no groups.
- Empty string among the words: all empty strings share the all-zero key and group together.
- Every word unique up to anagram: n singleton groups.
- All words are anagrams of each other: a single group of size n.

## Common Mistakes

- Using a sorted list as a dict key (unhashable); it must be a tuple or a joined string.
- Sorting characters in place on the original strings if the caller still needs the originals in the output groups.
- Counting with a mutable list as the key without converting to a tuple.
- Treating 'ab' and 'aabb' as the same because they use the same letters; the counts differ.

## Interview Takeaway

Group by a canonical key. For lowercase anagrams, the 26-count tuple is that key and avoids sorting each word.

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
