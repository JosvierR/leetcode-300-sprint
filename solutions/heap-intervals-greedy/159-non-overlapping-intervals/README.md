# 159. Non overlapping Intervals

LeetCode: https://leetcode.com/problems/non-overlapping-intervals/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Delete the fewest closed intervals so that the rest do not overlap. Touching endpoints (one ends where the next starts) do not count as overlap. Return the deletion count, not the kept intervals.

## Pattern Recognition

Classic interval scheduling: sort by end time and keep an interval when it starts at or after the last kept end. Every skipped interval is a deletion. Keeping the earliest-finishing compatible interval leaves the most room for later ones.

## Brute Force Approach

Try every subset, check pairwise disjointness, maximize kept size, return n minus that. Exponential.

### Complexity

Time: O(2^n * n^2)

Space: O(n)

## Optimal Approach

Sort by end. prev_end starts at -inf. For each interval, if start < prev_end it overlaps the last kept interval: count a removal (throw this one away, keep the earlier-ending one already chosen). Otherwise keep it and set prev_end = end. The removal count is the answer.

## Why It Works

Among overlapping candidates, the one that finishes first can never be a worse choice: any later interval that would fit after a longer one also fits after a shorter one. Sorting by end plus a single scan implements that greedy choice. Overlap uses start < prev_end so a start equal to the previous end is compatible.

## Walkthrough

intervals = [[1, 3], [2, 4], [3, 5], [6, 8]]. Sort by end is already that order.
Keep [1, 3], prev_end = 3.
[2, 4] has 2 < 3: remove (removed = 1).
[3, 5] has 3 == 3: keep, prev_end = 5.
[6, 8] keep.
One removal. Kept [1, 3], [3, 5], [6, 8].

## Complexity

Time: O(n log n)

Space: O(1)

## Edge Cases

- Already disjoint: removed = 0.
- All intervals share a common point: keep the one that ends first, remove the rest.
- Touching [1, 2] and [2, 3]: start == prev_end, keep both.
- Identical intervals: each later copy overlaps, so n-1 removals.

## Common Mistakes

- Sorting by start instead of end; a long early interval then blocks many short later ones.
- Using start <= prev_end, which treats touching intervals as overlapping and over-deletes.
- Returning the number kept instead of the number removed.
- Updating prev_end even when you remove, which replaces a short interval with a longer overlapping one.

## Interview Takeaway

Non-overlapping deletions: sort by end, keep if start >= last kept end, count the rest as removals.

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
