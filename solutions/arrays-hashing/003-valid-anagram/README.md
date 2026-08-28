# 003. Valid Anagram

LeetCode: https://leetcode.com/problems/valid-anagram/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Two strings are valid anagrams when they contain exactly the same characters with the same frequencies, just possibly in a different order. The inputs here are lowercase English letters.

## Pattern Recognition

Fixed-size frequency array of length 26. One string increments counts and the other decrements. If the two strings are anagrams, every bucket ends at zero. A length mismatch is an immediate reject because frequencies cannot match if the totals differ.

## Brute Force Approach

Sort both strings and compare the sorted results. Equal sorted forms mean equal character bags. This is easy to explain but pays an n log n sort even though the alphabet has only 26 letters.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

If the lengths differ, return false. Allocate 26 integers. Walk both strings in lockstep: increment the bucket for s's character and decrement the bucket for t's character. After the walk, every bucket must be zero. Any leftover positive means s had extra copies of that letter; any negative means t did.

## Why It Works

Anagrams are equality of character histograms. With a 26-letter alphabet the histogram is a 26-tuple. Adding s and subtracting t yields the zero vector exactly when the two histograms are identical. Length is a cheap filter: a histogram on n characters cannot equal one on m characters if n != m. Indexing by `ord(ch) - ord('a')` maps letters onto 0..25 without a hash table.

## Walkthrough

s = 'book', t = 'koob'. Lengths both 4. counts starts as 26 zeros. Pair (b, k): index 1 goes to 1, index 10 goes to -1. Pair (o, o): index 14 goes +1 then -1, net still 0. Pair (o, o): same, stays 0. Pair (k, b): index 10 goes from -1 to 0, index 1 goes from 1 to 0. All zeros, so true. For 'book' vs 'boot' the last pair would leave o at -1 and k at +1, so false.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Sorting both strings and comparing is the usual fallback: O(n log n) time, simple, and it works even if the alphabet is huge. `Counter(s) == Counter(t)` is the same histogram idea with a hash map; it is cleaner if the character set is not known to be 26 letters, at the cost of hash overhead and extra space proportional to distinct characters.

## Edge Cases

- Different lengths: false immediately, including empty vs nonempty.
- Both empty: true (two empty bags match).
- Same letters but different counts, e.g. 'aab' vs 'abb'.
- Already identical strings: still an anagram of each other.

## Common Mistakes

- Skipping the length check and then iterating only to min(len(s), len(t)), which can miss leftover characters.
- Using a set of characters, which ignores multiplicity ('aab' vs 'abb').
- Assuming Unicode and still using 26 buckets; this solution is for lowercase a-z only.
- Comparing Counter objects after only counting s, or mutating one Counter incorrectly.

## Interview Takeaway

Anagrams are histogram equality. With a tiny alphabet, a 26-count array is O(n) time and O(1) space.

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
