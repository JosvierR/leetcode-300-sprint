# 083. Koko Eating Bananas

LeetCode: https://leetcode.com/problems/koko-eating-bananas/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

There are several piles of bananas and a fixed number of hours. In one hour you may eat from only one pile, at a chosen integer speed of k bananas per hour (a leftover pile still costs a full hour). Find the smallest k that finishes every pile within the hour budget.

## Pattern Recognition

Binary search on the answer. Search space is eating speed in [1, max(piles)] — anything faster than the largest pile cannot help. Predicate: hours_needed(k) = sum(ceil(pile / k)) <= h. This predicate is monotonic: raising k never increases hours, so the feasible speeds form a suffix of the range. Find the leftmost feasible k.

## Brute Force Approach

Try every speed from 1 up to the largest pile, compute hours each time, and return the first speed that fits. Correct but linear in the value range.

### Complexity

Time: O(n * max(piles))

Space: O(1)

## Optimal Approach

Binary search speed. For a candidate mid, add ceil(pile / mid) across piles using integer arithmetic (pile + mid - 1) // mid. If that total is at most h, mid is feasible and you can try slower (hi = mid). Otherwise mid is too slow (lo = mid + 1). Return lo when the window collapses.

## Why It Works

Hours as a function of speed is nonincreasing. Once a speed works, every larger speed also works. Binary search therefore finds the boundary between 'too slow' and 'fast enough' in logarithmic probes, and each probe is a linear scan of the piles.

## Walkthrough

piles = [4, 11, 20], h = 6. Speeds 1..20. mid=10 needs ceil(4/10)+ceil(11/10)+ceil(20/10) = 1+2+2 = 5 <= 6, so hi=10. mid=5 needs 1+3+4 = 8 > 6, so lo=6. mid=8 needs 1+2+3 = 6, hi=8. mid=7 needs 1+2+3 = 6, hi=7. mid=6 needs 1+2+4 = 7 > 6, lo=7. Answer 7.

## Complexity

Time: O(n log M) where M = max(piles)

Space: O(1)

## Edge Cases

- h equals the number of piles, so you must eat at max(piles) (one pile per hour)
- A single pile
- h far larger than n, so a small speed still works

## Common Mistakes

- Using float division and math.ceil in a way that overflows or drifts
- Setting the high bound to sum(piles) instead of max(piles) (harmless but slower)
- Returning mid from an infeasible probe instead of shrinking toward the first feasible speed

## Interview Takeaway

When cost decreases as the candidate answer grows, binary search the numeric range and test feasibility with a linear scan.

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
