# 272. Counting Bits

LeetCode: https://leetcode.com/problems/counting-bits/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

For every integer i from 0 through n, compute how many 1-bits i has, and return those counts as a list of length n + 1.

## Pattern Recognition

Linear DP on integers using a bit recurrence. State: bits[i] = popcount(i). Transition: dropping the least bit is a right shift, so bits[i] = bits[i >> 1] + (i & 1). The recurrence is valid in increasing order because i >> 1 is strictly smaller than i for i >= 1. Filling 0..n in one pass reuses every smaller answer.

## Brute Force Approach

For each i in 0..n, run the Kernighan loop (or 32 shifts) to count 1s independently. Correct but repeats work across related integers.

### Complexity

Time: O(n * k)

Space: O(n)

## Optimal Approach

Allocate bits[0..n] with bits[0] = 0. For i from 1 to n, write bits[i] = bits[i >> 1] + (i & 1). The shift looks up the popcount of i without its last bit; the AND adds 1 when i is odd.

## Why It Works

Integer i is either 2*(i//2) or 2*(i//2)+1. Doubling only appends a zero bit, so popcount is unchanged; adding one when odd appends a one. Therefore the answer at i is completely determined by the already-computed answer at i >> 1.

## Walkthrough

n = 5. bits[0]=0. i=1: 1>>1=0, 1&1=1 → 1. i=2: 2>>1=1, 2&1=0 → 1. i=3: 3>>1=1, 1 → 2. i=4: 4>>1=2, 0 → 1. i=5: 5>>1=2, 1 → 2. Result [0, 1, 1, 2, 1, 2].

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

bits[i] = bits[i & (i - 1)] + 1 also works: i & (i - 1) is i with its lowest 1 cleared, already computed for a smaller integer.

## Edge Cases

- n = 0, the list is just [0]
- n = 1, [0, 1]
- n just below and at a power of two, where the popcount drops back to 1

## Common Mistakes

- Indexing bits[i >> 1] before allocating n+1 slots
- Using bits[i & (i - 1)] without adding 1 (that variant needs +1, not +(i&1))
- Returning popcounts only for 1..n and dropping index 0

## Interview Takeaway

Popcount of i is popcount of i without the last bit, plus that last bit — a one-line DP over 0..n.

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
