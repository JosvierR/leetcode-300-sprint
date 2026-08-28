# 158. Insert Interval

LeetCode: https://leetcode.com/problems/insert-interval/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

You already have a sorted list of disjoint closed intervals. Insert one more interval and return the list still sorted and merged, so any overlap with the newcomer is absorbed.

## Pattern Recognition

Three-way scan of an already-sorted list: copy intervals that end before the new start, merge everything that overlaps the newcomer, then copy the rest. No extra sort is needed.

## Brute Force Approach

Append newInterval onto the list and run the full merge-intervals algorithm. Correct, but you re-sort n+1 already-ordered intervals.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Walk left to right. While the current interval ends strictly before the new start, it cannot overlap: copy it. Then while the current interval starts at or before the new end, expand [start, end] to the running union. Append that union, then copy the remaining intervals which all start after the union.

## Why It Works

Because the input is sorted and disjoint, the overlapping region is a contiguous slice. Everything left of that slice is unchanged, everything right is unchanged, and the slice plus newInterval collapses to one interval. The two while-conditions (end < newStart, start <= newEnd) are the closed-interval overlap tests against the expanding newcomer.

## Walkthrough

intervals = [[1, 2], [3, 5], [8, 10], [12, 16]], newInterval = [4, 9].
[1, 2] ends at 2 < 4: copy.
[3, 5] starts 3 <= 9: union becomes [3, 9].
[8, 10] starts 8 <= 9: union becomes [3, 10].
[12, 16] starts 12 > 10: stop merging.
Append [3, 10], then copy [12, 16].
Result [[1, 2], [3, 10], [12, 16]].

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Empty intervals: the result is just [newInterval].
- newInterval sits entirely before the first, or entirely after the last: prepend/append with no merge.
- newInterval swallows every existing interval: one row remains.
- newInterval nested inside one interval: that interval is unchanged (union equals it).
- Touching endpoints merge because start <= end uses closed intervals.

## Common Mistakes

- Sorting again, throwing away the O(n) opportunity.
- Comparing with the original newInterval after already expanding start/end, so later overlaps are missed.
- Using strict < on both sides and leaving touching intervals split.
- Forgetting to append the merged interval when the overlap loop never runs (insert into a gap).

## Interview Takeaway

Insert interval is a linear three-phase scan: copy before, union the overlap slice, copy after.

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
