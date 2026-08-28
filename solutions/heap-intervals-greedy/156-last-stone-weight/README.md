# 156. Last Stone Weight

LeetCode: https://leetcode.com/problems/last-stone-weight/

Difficulty: Easy

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Smash the two currently heaviest stones repeatedly. Equal weights both vanish; otherwise a stone of weight |a-b| is thrown back. Return the last remaining weight, or 0 if nothing is left.

## Pattern Recognition

Repeated 'take the two largest' is a max-heap. Python only ships a min-heap, so negate every weight. Each smash is two pops and at most one push.

## Brute Force Approach

At every step scan for the two largest, remove them, maybe append the difference. O(n) per smash, O(n) smashes.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Negate, heapify, then while two or more stones exist pop the two smallest negated values (the two heaviest). If they differ, push -(first-second). A leftover heap of one is the answer (negate back); an empty heap means 0.

## Why It Works

The process is defined in terms of current maxima, so a heap maintains the only order the problem cares about. Equal stones disappear because the difference is zero and we do not push. The sign flip is purely an API adapter; comparisons on negated values reverse correctly.

## Walkthrough

stones = [6, 4, 3, 2]. Heap [-6, -4, -3, -2].
Pop 6 and 4, push -2. Heap [-3, -2, -2].
Pop 3 and 2, push -1. Heap [-2, -1].
Pop 2 and 1, push -1. Heap [-1].
Last weight 1. If the last smash had been 2 and 2, the heap would be empty and the answer 0.

## Complexity

Time: O(n log n)

Space: O(n)

## Edge Cases

- One stone: no smash, return its weight.
- Two equal stones: both vanish, return 0.
- All stones equal: pairwise annihilation down to 0 or 1 stone of that weight depending on parity of the count.
- Already sorted vs unsorted: heapify does not need a prior sort.

## Common Mistakes

- Using a min-heap of raw weights, so you smash the lightest pair.
- Pushing a zero-difference stone, which pollutes later pops.
- Forgetting to negate on the way out: returning heap[0] which is negative.
- Sorting once and then smashing from the end of a list without re-establishing order after a push.

## Interview Takeaway

Last stone weight is a max-heap (via negation): always smash the two current maxima.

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
