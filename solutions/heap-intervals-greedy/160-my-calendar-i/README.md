# 160. My Calendar I

LeetCode: https://leetcode.com/problems/my-calendar-i/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

A calendar stores half-open bookings [start, end). book(start, end) succeeds and records the range only when it does not overlap any existing booking. Touching is allowed: a meeting that ends at 10 and one that starts at 10 can both exist. Return True on a successful insert, False otherwise (and do not insert).

## Pattern Recognition

Maintain the accepted intervals and reject a candidate when the open-interval overlap test start < other_end and other_start < end holds against any of them. Linear scan is enough for the usual interview constraints; a sorted list plus binary search is the same idea with faster queries.

## Brute Force Approach

The linear scan is already the straightforward approach. A slower variant would rebuild a timeline array if the time domain were tiny, which it is not.

### Complexity

Time: O(n) per book

Space: O(n)

## Optimal Approach

Store accepted [start, end) pairs in a list. On book, loop: if the new range overlaps any stored range, return False without appending. Otherwise append and return True. Overlap for half-open intervals is start < booked_end and booked_start < end.

## Why It Works

Two half-open ranges overlap iff each starts before the other ends. Equality of start with the other's end is a touch, not an overlap, which matches the calendar rule. Rejecting before append keeps the stored set equal to the successfully booked set, so later checks stay sound.

## Walkthrough

book(10, 20) -> empty, store [10, 20], True.
book(15, 25) -> 15 < 20 and 10 < 25, overlap, False, storage unchanged.
book(20, 30) -> 20 < 20 is false, so no overlap, store [10, 20] and [20, 30], True.
book(18, 20) -> 18 < 20 and 10 < 20, overlap with the first, False.

## Complexity

Time: O(n) per book

Space: O(n)

## Alternative Approaches

Keep booked sorted by start and bisect for the insertion point; check only the neighbor on the left and the neighbor on the right. Same overlap rule, O(n) insert because of list shift, O(log n) to find the neighbors. A balanced tree of intervals is the data-structure follow-up.

## Edge Cases

- First booking always succeeds.
- Touching at an endpoint succeeds.
- A new interval nested inside an existing one fails.
- A new interval that strictly contains an existing one also fails.
- Repeated identical booking: second call overlaps and returns False.

## Common Mistakes

- Using <= in the overlap test, which rejects legal back-to-back meetings.
- Appending before the overlap check, so a rejected booking still blocks later ones.
- Treating the ranges as closed [start, end] and then being surprised that end==next start is an overlap.
- Assuming bookings arrive in order; they do not, so you cannot only compare against the last insert.

## Interview Takeaway

MyCalendar stores accepted half-open ranges and rejects any candidate that starts before another ends and vice versa.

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
