# 286. Rectangle Area

LeetCode: https://leetcode.com/problems/rectangle-area/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Two axis-aligned rectangles are given by opposite corners: bottom-left and top-right. Return the area of their union, counting overlapping region only once. Disjoint rectangles simply add; if they overlap, the intersection rectangle must be subtracted so that patch is not billed twice.

## Pattern Recognition

Inclusion-exclusion on areas: |A union B| = |A| + |B| - |A intersect B|. For axis-aligned boxes the intersection is another box whose width is the overlap of the x-intervals and whose height is the overlap of the y-intervals. A negative projected overlap means the intervals miss, so clamp each dimension with max(0, ...).

## Brute Force Approach

Rasterize both rectangles onto a grid of unit squares and mark occupied cells, then count. Coordinates can span billions, so the grid is impossible. Sweeping all four vertical edges and integrating horizontal coverage also works but is heavy machinery for two rectangles.

### Complexity

Time: O((X span) * (Y span))

Space: O(1)

## Optimal Approach

Compute each rectangle's area from (right - left) * (top - bottom). The overlap width is min(right edges) - max(left edges); the overlap height is min(top edges) - max(bottom edges). Clamp both with max(0, ...) so a miss contributes zero instead of a negative 'area'. Subtract the product from the sum of the two areas.

## Why It Works

On the real line, two closed intervals [p, q] and [r, s] overlap in a segment of length max(0, min(q, s) - max(p, r)). An axis-aligned rectangle is a product of an x-interval and a y-interval, so the intersection is the product of those two 1D overlaps. Inclusion-exclusion then converts two areas and one intersection into the union without double-counting. Clamping is the geometric statement 'no overlap in this axis means empty intersection'.

## Walkthrough

A is (0, 0) to (3, 2), area 6. B is (1, -1) to (4, 1), area 6. Overlap x: min(3, 4) - max(0, 1) = 2. Overlap y: min(2, 1) - max(0, -1) = 1. Union 6 + 6 - 2 = 10. If B were (5, 0) to (6, 1), overlap width is min(3, 6) - max(0, 5) = -2, clamped to 0, so the union is just 6 + 1 = 7.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

A line sweep with a segment tree is the n-rectangle generalization. For n = 2 the closed-form overlap is the interview answer.

## Edge Cases

- Rectangles that miss on x, on y, or on both
- One rectangle completely inside the other
- Shared edge or corner (overlap area 0, which is correct)
- Negative coordinates and rectangles that cross the origin
- Identical rectangles, union equals one copy

## Common Mistakes

- Forgetting to clamp, so a miss subtracts a negative product and inflates the answer
- Using max of the rights minus min of the lefts, which is a bounding box, not an intersection
- Subtracting overlap only from one rectangle instead of from the sum
- Assuming the first pair of coordinates is always bottom-left without using min/max on each axis

## Interview Takeaway

Union of two axis-aligned rectangles is inclusion-exclusion: add both areas, subtract overlap whose width and height are each max(0, interval overlap).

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
