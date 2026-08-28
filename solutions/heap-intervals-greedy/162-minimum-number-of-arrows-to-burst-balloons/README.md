# 162. Minimum Number of Arrows to Burst Balloons

LeetCode: https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Balloons occupy closed segments on a number line. One arrow at position x bursts every balloon whose segment contains x. Return the fewest arrows that burst all balloons. Balloons that only touch at an endpoint still share that point, so one arrow there bursts both.

## Pattern Recognition

Greedy hit of the earliest-ending balloon: sort by end, shoot at that end, and skip every later balloon whose start is still <= that shot. A new arrow is needed only when a balloon starts strictly after the current shot.

## Brute Force Approach

Try every subset of shot positions taken from the 2n endpoints, check coverage. Intractable.

### Complexity

Time: O(2^{2n} * n)

Space: O(n)

## Optimal Approach

Sort balloons by end. limit is the position of the last arrow, initially -inf. For each balloon, if start > limit it missed the last shot: fire a new arrow at this balloon's end and set limit = end. Otherwise the current arrow already pierces it. The arrow count is the answer.

## Why It Works

The balloon that finishes first must be hit somewhere in its range. Shooting at its end point also hits every balloon that overlaps it and extends further right; shooting earlier cannot hit more of those later balloons. When a balloon starts after that end, it is disjoint from every previously shot balloon's forced point, so a new arrow is required. Touching uses start > limit, not >=, because the shared endpoint is a legal shared shot.

## Walkthrough

points = [[1, 6], [2, 8], [7, 12], [10, 16]]. Sort by end: [1, 6], [2, 8], [7, 12], [10, 16].
[1, 6]: 1 > -inf, arrow 1 at 6.
[2, 8]: 2 <= 6, already burst.
[7, 12]: 7 > 6, arrow 2 at 12.
[10, 16]: 10 <= 12, already burst.
Two arrows. Contrast with non-overlapping removals: there a touch was compatible; here a touch is a shared hit.

## Complexity

Time: O(n log n)

Space: O(1)

## Edge Cases

- One balloon: one arrow.
- All balloons share a common point: one arrow.
- Pairwise touching [1, 2], [2, 3], [3, 4]: one arrow is not enough for a chain of touches that do not share a single x, but each adjacent pair shares a point. Greedy: shoot at 2, bursts first two; [3, 4] starts at 3 > 2, second arrow. Two arrows.
- Negative coordinates; sorting by end still works.

## Common Mistakes

- Copying the eraseOverlapIntervals comparison (start < limit) so a touching balloon is treated as already burst when the shot was at a strictly earlier end.
- Sorting by start: a long balloon processed first can place a shot too far left.
- Counting balloons instead of shots, or returning the number of skipped balloons.
- Using a strict end sort but updating limit to min(limit, end) on a skip; the shot position is already fixed.

## Interview Takeaway

Min arrows: sort by end, shoot at that end, and only fire again when a balloon starts strictly after the last shot.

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
