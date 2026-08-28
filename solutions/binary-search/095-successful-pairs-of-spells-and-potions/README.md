# 095. Successful Pairs of Spells and Potions

LeetCode: https://leetcode.com/problems/successful-pairs-of-spells-and-potions/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Each spell has an integer strength. A potion pairs successfully with a spell when spell * potion >= success. For every spell, count how many potions succeed with it.

## Pattern Recognition

Sort the potions once. For each spell, binary search the first potion that is strong enough: the smallest potion[j] with spell * potion[j] >= success. Search space is potion indices [0, n]. Predicate: spell * potions[mid] >= success, which becomes true and stays true after potions are sorted. The successful count is n minus that lower bound.

## Brute Force Approach

For every spell, scan every potion and count products that meet the threshold. O(len(spells) * len(potions)).

### Complexity

Time: O(n*m)

Space: O(1)

## Optimal Approach

Sort potions ascending. For each spell run a lower-bound search on the product predicate. Everything from that index to the end succeeds. Do not precompute ceil(success / spell) in integers without care — comparing the product directly avoids overflow-prone ceiling math in languages with fixed ints; in Python either is fine, and the product test is clearer.

## Why It Works

After sorting, success vs a fixed spell is a suffix of the potion array. One bound search finds the start of that suffix. Sorting is paid once; each spell then costs a log factor.

## Walkthrough

spells = [3, 10, 4], potions = [2, 8, 5, 1], success = 20. Sorted potions [1, 2, 5, 8]. Spell 3: 3*1=3, 3*2=6, 3*5=15, 3*8=24 — lower bound index 3, count 1. Spell 10: 10*1=10 < 20, 10*2=20 >= 20, index 1, count 3. Spell 4: 4*5=20, index 2, count 2. Result [1, 3, 2].

## Complexity

Time: O((n + m) log n) where n = len(potions), m = len(spells)

Space: O(n)

## Edge Cases

- No potion works for a spell (count 0)
- Every potion works (count n)
- success = 1 so almost everything pairs
- Very large spell and potion values; use the product compare as written

## Common Mistakes

- Sorting spells instead of potions, then losing the original spell order in the answer
- Using a strict > success when the requirement is >=
- Computing the bound with integer division that floors when you needed a ceiling

## Interview Takeaway

Sort one side of a product threshold, then lower-bound the first partner that makes the product large enough.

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
