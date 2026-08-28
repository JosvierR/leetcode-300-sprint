# 285. Detect Squares

LeetCode: https://leetcode.com/problems/detect-squares/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Maintain a multiset of 2D points and answer queries: given a query point, how many axis-aligned squares exist that use the query as one vertex and three already-added points as the other vertices. The same coordinate may be added more than once; each copy is a distinct vertex choice.

## Pattern Recognition

Point-count map plus diagonal search. add increments counts[(x, y)]. count treats each stored point (x, y) as a candidate opposite corner of the query (qx, qy). For an axis-aligned square the opposite corner must satisfy |x-qx| == |y-qy| and not share an x or y (side length 0 is rejected). The remaining two corners are then forced: (x, qy) and (qx, y). Multiply the three frequencies (diagonal * those two sides).

## Brute Force Approach

On each query, try every triple of stored points and test whether they form an axis-aligned square with the query. Far too slow once many points exist.

### Complexity

Time: O(1) add / O(n^3) count

Space: O(n)

## Optimal Approach

Store frequencies in a dict. add is a O(1) increment. count scans every unique stored coordinate as a potential diagonal. Skip points on the same row or column as the query (those cannot be the opposite corner of a positive-area axis-aligned square). Skip pairs whose absolute deltas differ (rhombus that is not a square, or a non-square rectangle). Multiply frequencies of the diagonal and the two implied corners. Duplicate points at one coordinate contribute through the product of counts.

## Why It Works

An axis-aligned square is determined by two opposite corners that share neither coordinate and whose Chebyshev/manhattan pairing has equal |dx| and |dy|. Once those two are fixed, the other two vertices are the axis projections. Counting rather than listing points makes repeated locations multiply: if the diagonal cell was added twice there are two choices for that vertex.

## Walkthrough

add (3,10), add (11,2), add (3,2), query (11,10). Scan stored points. (3,2) vs query (11,10): |3-11|=8, |2-10|=8, not same row/col. Other corners (3,10) and (11,2) each have count 1. Product 1*1*1=1. One square. If (3,10) had been added twice, the product would be 2. A stored point (11,2) as 'diagonal' fails the equal-delta test against (11,10) because they share x, so it is skipped as a diagonal and only used as a side corner.

## Complexity

Time: O(1) add / O(u) count, u = unique points

Space: O(u)

## Edge Cases

- Query with no stored diagonal of matching side length, answer 0
- Multiple copies at one corner, counted by products
- Points that form a rectangle that is not a square (|dx| != |dy|)
- Query coinciding with a stored point; that point is not a diagonal of a positive-size square with itself

## Common Mistakes

- Allowing the opposite corner to share an x or y, which yields zero-area 'squares'
- Counting rotated (diamond) squares; this problem is axis-aligned only
- Iterating a list of raw adds without frequencies and overcounting or missing duplicates
- Using the query point as if it were already in the map when it was never added

## Interview Takeaway

Index points by frequency; for a query, every stored diagonal with equal |dx| and |dy| determines a unique axis-aligned square whose other two corners are the axis projections.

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
