# 202. Minimum Height Trees

LeetCode: https://leetcode.com/problems/minimum-height-trees/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A tree on n nodes (connected, n-1 undirected edges). Root it at some node; the height is the longest downward distance to a leaf. Find every root that produces the smallest possible height. There are one or two such roots; they sit in the 'middle' of the tree.

## Pattern Recognition

Layer-peel / topological trim. Repeatedly delete current leaves (degree 1). The last one or two nodes left are the centroids: the only places a minimum-height root can be. Equivalent to finding the middle of a longest path, but peeling all leaves in parallel is simpler than computing diameters.

## Brute Force Approach

For each of n possible roots, BFS to compute height, track the minimum and the roots that achieve it. O(n^2).

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

If n==1 return [0]. Build adjacency and degree. Queue every degree-1 node. While more than two nodes remain, pop the current leaf layer, decrement neighbors' degrees, and enqueue neighbors that just became degree 1. When one or two nodes remain, those are the answer. A tree always ends with 1 node (odd-length 'spine') or 2 nodes (the central edge).

## Why It Works

Height as a root is the distance to the farthest leaf. The best roots are the center(s) of the tree: peel the unique farthest leaves in waves, like burning the tree from the outside, and the fire meets at the center. You cannot have three centers; a tree's centroid set has size 1 or 2. Stopping at remaining <= 2 is that fact as a loop condition.

## Walkthrough

Line 0-1-2-3-4-5. Leaves {0,5}, remaining 6. Peel to remaining 4, new leaves {1,4}. Peel to remaining 2, leaves {2,3}. Stop, answer [2,3]. Star with center 1 and leaves 0,2,3: remaining 4, one peel removes three leaves, remaining 1, queue holds [1]. n=2, remaining is already 2, return both nodes without peeling.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- n = 1: [0]
- n = 2: both nodes
- A star: only the hub
- A long even path: two central nodes; odd path: one

## Common Mistakes

- Returning all original leaves instead of the final remaining nodes
- Stopping when the queue is empty rather than when two nodes remain, which peels the centers too
- Treating the input as a general graph; the algorithm assumes a tree
- Forgetting the n==1 special case (no degree-1 node)

## Interview Takeaway

Minimum-height roots are the tree centroids: peel leaves in layers until one or two nodes remain.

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
