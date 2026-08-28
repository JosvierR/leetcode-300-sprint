# 161. Divide Intervals Into Minimum Number of Groups

LeetCode: https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Split closed intervals into as few groups as possible so that intervals inside one group do not overlap. Intervals that share an endpoint overlap and cannot share a group. Return the size of that partition (the number of groups), not the groups themselves.

## Pattern Recognition

This is 'minimum number of concurrent rooms' / greedy coloring of interval graphs. Sort by start. A min-heap of group end times tells you the earliest a group frees. If the earliest end is strictly before the next start, reuse that group; otherwise open a new one. The heap size at the end is the number of groups.

## Brute Force Approach

Assign each interval to the first compatible group, scanning all groups each time. Correct but O(n^2), and group order needs care.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Sort intervals by start (end as a tie-break is automatic with a two-field sort). Heap holds the end time of each live group. For an interval, if heap[0] < start the earliest group is free: pop it. Always push this interval's end. Return len(heap). The comparison is strict because closed intervals that meet at an endpoint still collide.

## Why It Works

The minimum groups equals the maximum number of intervals covering any single point. The heap simulation never uses more groups than that peak: a new group is opened only when every existing group is still occupied, which is exactly when the new start lies under that peak. Reusing the earliest-finishing group is safe because any later-finishing group would only be busier.

## Walkthrough

intervals = [[1, 5], [2, 3], [5, 7]]. Sort is already that order.
[1, 5]: heap [5], one group.
[2, 3]: 5 < 2 is false, push 3, heap [3, 5], two groups.
[5, 7]: 3 < 5, pop 3, push 7, heap [5, 7], still two groups.
Answer 2. [1, 5] and [5, 7] share time 5, so they needed distinct groups; [2, 3] reused nothing but later freed a slot that [5, 7] could not take from [1, 5].

## Complexity

Time: O(n log n)

Space: O(n)

## Alternative Approaches

Sweep line: emit (start, +1) and (end+1, -1) because intervals are closed, sort events by time then by delta so a leave at t is processed before a join at t, and track the running sum's maximum. Same O(n log n).

## Edge Cases

- All intervals disjoint: one group, the heap pops before every push after the first.
- All intervals share a point: n groups.
- Two intervals touching at an endpoint: two groups (closed intervals).
- A chain of nested intervals: depth equals the heap's peak size.

## Common Mistakes

- Using heap[0] <= start, which would reuse a group that still occupies the shared endpoint.
- Sorting by end instead of start, so a late-starting short interval is processed too late to reuse.
- Popping without pushing when a group frees, which drops a group from the pool instead of reusing it.
- Sweep-line events that process a start before an end at the same time without using end+1, so a closed-interval touch is missed or double-counted.

## Interview Takeaway

Minimum interval groups = max concurrency: sort by start, reuse the group with the earliest end when that end is strictly before the next start.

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
