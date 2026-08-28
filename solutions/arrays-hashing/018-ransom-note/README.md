# 018. Ransom Note

LeetCode: https://leetcode.com/problems/ransom-note/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

You may cut letters out of a magazine to assemble a ransom note. Each magazine character can be used at most once, and leftover magazine letters are fine. The note is possible exactly when every letter in it appears in the magazine at least as many times.

## Pattern Recognition

Frequency counting with a tiny alphabet. Twenty-six buckets replace a hash map. Count the supply, then spend it; the first negative bucket means the note asked for a letter that was not there.

## Brute Force Approach

For each character in the note, scan the magazine for an unused copy and mark it consumed. That is quadratic and also mutates a copy of the magazine. Sorting both strings and scanning with two pointers works but pays an extra n log n.

### Complexity

Time: O(n * m)

Space: O(m)

## Optimal Approach

Allocate an array of 26 integers. Increment a bucket for every magazine character. Then walk the note, decrementing the matching bucket. If a bucket would go negative, the magazine cannot cover that letter. If the note is exhausted, every demand was paid.

## Why It Works

Construction is a multiset inclusion test: the note's character bag must be a sub-bag of the magazine's. Subtracting counts in place computes bag difference; a negative entry is the witness that inclusion failed. Alphabet size is constant, so the array is O(1) space and avoids hashing.

## Walkthrough

ransomNote = 'aabbc', magazine = 'abacabd'. After the magazine pass the buckets are a:3, b:2, c:1, d:1. Spend a -> 2, a -> 1, b -> 1, b -> 0, c -> 0. None went negative, so True. If the note were 'aabbcdz', the z decrement hits a zero bucket and returns False immediately.

## Complexity

Time: O(n + m)

Space: O(1)

## Alternative Approaches

`Counter(magazine)` minus the note, or `not Counter(ransomNote) - Counter(magazine)`. The array version makes the O(1) alphabet explicit.

## Edge Cases

- Empty note, which is always constructible
- Empty magazine with a nonempty note
- Note identical to the magazine
- Note that uses a letter more times than the magazine provides
- Magazine has extra letters the note never uses

## Common Mistakes

- Using a set, which collapses duplicate letters and wrongly accepts 'aa' from 'a'
- Counting the note first and comparing to magazine without allowing surplus magazine letters
- Assuming letters are unique or case-sensitive beyond lowercase a-z
- Building a full hash map when a 26-slot array is enough and clearer

## Interview Takeaway

Ransom note is multiset inclusion: count supply, spend demand, reject on a negative bucket.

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
