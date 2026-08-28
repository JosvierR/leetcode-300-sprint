# 180. Find Center of Star Graph

LeetCode: https://leetcode.com/problems/find-center-of-star-graph/

Difficulty: Easy

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

You get the edge list of a star: n nodes, n-1 edges, every edge incident to one common center. Return that center. The list is unlabeled besides node ids; you do not need n explicitly.

## Pattern Recognition

A star's center is the unique node of degree n-1; every other node has degree 1. You do not need to count degrees. In a star, the two endpoints of the first edge are {center, leaf}. Exactly one of those two also appears in the second edge. That node is the center.

## Brute Force Approach

Build a degree map over all edges and return the node whose degree is n-1 (or simply the max degree). Correct, O(n) time and space, but it reads the whole input when two edges already decide the answer.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Look at edges[0] = [a,b] and edges[1] = [c,d]. If a equals c or d, a is the center; otherwise b is (it must equal c or d). Constant time, no graph built.

## Why It Works

Every edge shares the center. Two distinct edges therefore share exactly one vertex, the center. The other two vertices are distinct leaves. Comparing the first edge's two candidates against the second edge's two endpoints identifies that unique intersection.

## Walkthrough

Edges [2,4], [1,2], [2,3]. First edge {2,4}, second {1,2}. 2 appears in the second edge, 4 does not. Return 2. If the list had started [4,2] then [3,2], a=4 is not in {3,2}, so we return b=2. Same center.

## Complexity

Time: O(1)

Space: O(1)

## Alternative Approaches

Count degrees in a dict and pick the max. Use if the interviewer withholds the star guarantee.

## Edge Cases

- n=3, two edges: still decided by those two
- Center labeled 1 vs labeled n: labels do not matter, only overlap
- First edge written leaf-first: the `return b` branch

## Common Mistakes

- Building the full adjacency list in an interview when the star property makes two edges enough
- Assuming the center is always edges[0][0]
- Confusing this with a path (a path of length n-1 is not a star for n>3)

## Interview Takeaway

Star center is the node that shows up in both of the first two edges.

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
