# 157. Merge Intervals

LeetCode: https://leetcode.com/problems/merge-intervals/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

You are given closed intervals [start, end]. Overlapping or touching intervals should become one interval covering their union. Return the minimal list of disjoint intervals that covers exactly the same points, sorted by start.

## Pattern Recognition

Sort by start time, then scan once. The only interval that can overlap the next one is the last interval already emitted, because every earlier interval ended before that last start.

## Brute Force Approach

Repeatedly scan the whole list for any overlapping pair and replace them with their union until nothing changes. Correct, quadratic, painful to implement without missing a pair.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Sort by start. Seed merged with a copy of the first interval. For each following [start, end], if start <= merged[-1][end], extend that end to max(old end, end). Otherwise append a new interval. Copying the first interval avoids mutating the input.

## Why It Works

After sorting by start, overlaps are nested or chained along a line: if A starts before B and A does not reach B, nothing later that starts after B can reach back into A. So a single running tail is a sufficient merge target. Using <= treats touching endpoints as one interval, which is the closed-interval union.

## Walkthrough

intervals = [[1, 3], [8, 10], [2, 6], [9, 11], [15, 18]]. After sort: [1, 3], [2, 6], [8, 10], [9, 11], [15, 18].
Seed [1, 3]. [2, 6] overlaps, extend to [1, 6]. [8, 10] starts after 6, append. [9, 11] overlaps, extend to [8, 11]. [15, 18] appends.
Result [[1, 6], [8, 11], [15, 18]].

## Complexity

Time: O(n log n)

Space: O(n)

## Edge Cases

- A single interval: return it unchanged.
- One interval containing all others: result is that one span.
- Touching endpoints [1, 4] and [4, 5] merge to [1, 5].
- Already disjoint and sorted: each interval is appended as-is.

## Common Mistakes

- Sorting by end instead of start, which can miss a late-starting interval that still overlaps.
- Using start < last_end so touching intervals stay split.
- Extending with the new end only, forgetting max with the old end when the new interval is nested.
- Mutating intervals[0] in place so the caller's list changes.

## Interview Takeaway

Merge intervals: sort by start, then only the running tail can absorb the next interval.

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
