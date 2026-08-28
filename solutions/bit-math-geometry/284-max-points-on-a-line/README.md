# 284. Max Points on a Line

LeetCode: https://leetcode.com/problems/max-points-on-a-line/

Difficulty: Hard

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Given distinct-or-not points on the plane as integer coordinates, return the size of the largest subset that all lie on a single straight line.

## Pattern Recognition

Fix an origin point i. Every other point determines a slope from i. Group those points by slope; the largest group plus i (and plus duplicates of i) is the best line through i. Represent a slope as a gcd-reduced pair (dx, dy) with a canonical sign — never as a float. Search space is all pairs (i, j) with j > i. After reducing by gcd, (2, 4) and (-1, -2) become the same key (1, 2). Vertical lines are (0, 1), horizontal (1, 0).

## Brute Force Approach

For every pair of points, count how many others lie on that line by checking the collinearity cross product (x2-x1)*(y-y1) == (y2-y1)*(x-x1). O(n^3), and you must still skip coincident pairs.

### Complexity

Time: O(n^3)

Space: O(1)

## Optimal Approach

If n <= 2 return n. For each origin i, map reduced slopes of points j > i. Coincident points increment duplicates and do not enter the map. Reduce (dx, dy) by gcd, then flip the pair so dx > 0, or dx == 0 and dy > 0. The best line through i is local_max + duplicates + 1. Take the max over origins. Starting from i and looking only rightward still sees a full line: the leftmost origin on that line counts every later point.

## Why It Works

Two points besides the origin are collinear with it iff their direction vectors are scalar multiples. Integer vectors are scalar multiples iff they share the same reduced (dx, dy). Float division (dy/dx) fails because distinct reduced fractions can round to the same double, and vertical lines have undefined slope. gcd plus sign normalization is an exact equivalence class for directions. Duplicates of the origin lie on every line through it, so they add to every candidate rather than forming their own slope.

## Walkthrough

points = [[0,0],[1,1],[2,2],[2,0],[0,2]]. Origin (0,0): (1,1)→(1,1); (2,2)→(1,1); (2,0)→(1,0); (0,2)→(0,1). Slope (1,1) has 2 others → 3 points on y=x. Origin (1,1): (2,2)→(1,1); (2,0)→(1,-1); (0,2)→(-1,1) which canonicalizes to (1,-1). Two directions of size 1, plus the earlier origin already recorded the 3-point line. Best stays 3. No four points are collinear here.

## Complexity

Time: O(n^2)

Space: O(n)

## Edge Cases

- Fewer than three points
- All points coincident, answer is n
- Vertical or horizontal line as the unique maximum
- Two segments with nearly equal float slopes that integers still distinguish

## Common Mistakes

- Using dy/dx as a float key — collisions and vertical-division-by-zero
- Skipping gcd, so (1,2) and (2,4) look like different lines
- Not canonicalizing sign, so (1,1) and (-1,-1) split one line in two
- Forgetting coincident points, which belong on every line through the origin

## Interview Takeaway

For each origin, bucket other points by a gcd-reduced, sign-canonical (dx, dy); never hash a floating-point slope.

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
