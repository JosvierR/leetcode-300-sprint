# 152. K Closest Points to Origin

LeetCode: https://leetcode.com/problems/k-closest-points-to-origin/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

From a list of 2D points, return k of them whose Euclidean distance to the origin is smallest. Ties may be broken arbitrarily. You only need the points, not the distances.

## Pattern Recognition

Same size-k heap as k-th largest, but the key is squared distance. Python's heapq is a min-heap, so store -dist to evict the farthest point when the heap overflows. Squaring avoids sqrt and preserves order.

## Brute Force Approach

Sort every point by x^2+y^2 and slice the first k. Correct, O(n log n), extra work if k is much smaller than n.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Walk the points. Push (-(x*x+y*y), x, y) onto a heap. If size exceeds k, pop; the pop removes the current farthest because -dist is smallest for the largest dist. The heap's k surviving tuples are a valid answer in any order. heapq.nsmallest(k, points, key=lambda p: p[0]*p[0]+p[1]*p[1]) is the same bound with less code.

## Why It Works

Among n points, the k closest are the complement of the n-k farthest. A max-heap of size k on distance keeps 'the closest k so far' and drops a point the moment a closer one appears that pushes size past k. Squared Euclidean is monotonic in Euclidean, so the ranking is identical.

## Walkthrough

points = [[1, 3], [-2, 2], [2, 2], [0, 1]], k = 2. Distances: 10, 8, 8, 1.
Push (-10, 1, 3).
Push (-8, -2, 2). Heap size 2.
Push (-8, 2, 2), size 3, pop (-10, 1, 3) — (1, 3) was farthest.
Push (-1, 0, 1), size 3, pop one of the dist-8 points.
Survivors: (0, 1) and one of (-2, 2) or (2, 2), which are exactly the two closest.

## Complexity

Time: O(n log k)

Space: O(k)

## Alternative Approaches

Quickselect on squared distance is average O(n) and worth mentioning. Sorting is the clean fallback. A min-heap of all n points popped k times is O(n + k log n) after heapify and uses more memory.

## Edge Cases

- k = 1: return the single nearest point.
- k = n: return every point; the heap never evicts.
- A point on the origin [0, 0] is always among the closest.
- Two points the same distance: either may occupy the last heap slot.

## Common Mistakes

- Comparing with sqrt or with abs(x)+abs(y) (Manhattan) instead of squared Euclidean.
- Storing +dist on a min-heap of size k, which keeps the farthest k instead of the closest k.
- Returning the heap tuples including the distance key.
- Mutating the input list's order as if the answer had to stay sorted by distance; any order is accepted.

## Interview Takeaway

K closest points is a size-k max-heap on squared distance, or nsmallest with that key.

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
