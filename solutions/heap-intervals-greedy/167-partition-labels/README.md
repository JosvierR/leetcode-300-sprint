# 167. Partition Labels

LeetCode: https://leetcode.com/problems/partition-labels/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Split a string into as many contiguous pieces as possible so that each letter appears in at most one piece. Return the lengths of those pieces in order. Pieces cannot be empty, and every character of s belongs to exactly one piece.

## Pattern Recognition

Greedy interval covering keyed by each character's last index. As you scan, the current piece must extend to the last occurrence of every character seen so far. When the scan index catches that running end, the piece is closed.

## Brute Force Approach

Try every cut position and check that the left piece's alphabet is disjoint from the right remainder, recurse. Exponential.

### Complexity

Time: O(2^n * n)

Space: O(n)

## Optimal Approach

Record last[ch] = rightmost index of ch. start = 0, end = 0. For i, ch in s: end = max(end, last[ch]). If i == end, append (end - start + 1) and set start = i + 1. The list of lengths is the partition.

## Why It Works

A piece that contains a character c must contain every occurrence of c, hence must reach last[c]. Extending end to the max last[] among characters already inside the piece is the smallest legal close point. Closing earlier would split some character; waiting longer would merge two independent pieces and violate 'as many pieces as possible'. When i hits end, no unfinished character remains in the piece.

## Walkthrough

s = 'abcabxyyzz'. last: a=3, b=4, c=2, x=5, y=7, z=9.
i=0 a, end=3; i=1 b, end=4; i=2 c, end=4; i=3 a, end=4; i=4 b, end=4 = i, piece length 5, start=5.
i=5 x, end=5 = i, piece length 1, start=6.
i=6 y, end=7; i=7 y, end=7 = i, piece length 2, start=8.
i=8 z, end=9; i=9 z, piece length 2.
Lengths [5, 1, 2, 2]. Letters {a,b,c}, {x}, {y}, {z} are disjoint.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- All unique letters: n pieces of length 1.
- One letter repeated: one piece of length n.
- A letter whose last index is the end of the string: it glues everything from its first occurrence to the end into one piece.
- Two letters interleaved (abab): one piece covering the whole span.

## Common Mistakes

- Using the first index instead of the last, which closes too early and splits a letter.
- Appending i - start without +1 (off-by-one length).
- Resetting end to 0 instead of to the next character's last, or forgetting to move start.
- Trying to mutate the string or build the pieces themselves; only lengths are required.

## Interview Takeaway

Partition labels: stretch the current piece to the farthest last-index of its letters, and cut when the scan catches that far end.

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
