# 195. Possible Bipartition

LeetCode: https://leetcode.com/problems/possible-bipartition/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

n people, labeled 1 through n, and a list of dislike pairs. Split everyone into two groups so that nobody sits with someone they dislike. People with no dislikes can go in either group. This is bipartite coloring on the dislike graph, not on a friendship graph.

## Pattern Recognition

Same 2-coloring as isBipartite. Build an undirected graph of dislikes, then BFS-color each component. An odd cycle of dislikes means three (or more) people who cannot be split into two mutual-dislike-free groups.

## Brute Force Approach

Assign each person to group 1 or 2 and check every dislike pair crosses groups. 2^n.

### Complexity

Time: O(2^n * D)

Space: O(n)

## Optimal Approach

Adjacency lists of size n+1 because labels are 1-based. color[0] unused. For each uncolored person 1..n, paint 1 and BFS, painting disliked neighbors the opposite color. Same-color dislike edge -> false. People never mentioned in dislikes stay color 0 until their trivial component starts, then they paint with no neighbors and succeed.

## Why It Works

A dislike is an edge that must cross the cut. Two groups exist iff the dislike graph is bipartite. Friendship is irrelevant; only the forbidden pairs constrain the coloring. Odd cycles of mutual dislike are the obstruction (a,b), (b,c), (c,a) cannot sit in two groups without one pair together.

## Walkthrough

n=4, dislikes [1,2],[1,3],[2,4]. Color 1 as +1, so 2 and 3 as -1, then 4 opposite 2 so +1. 3 and 4 never dislike each other. True: groups {1,4} and {2,3}. Add [3,4]: 3 is -1 and 4 is +1, still ok. Add [2,3]: both -1, false (triangle 1-2-3).

## Complexity

Time: O(n + D)

Space: O(n + D)

## Edge Cases

- No dislikes: always true
- n people, one dislike pair: true
- Self-dislikes do not appear; people are 1-indexed
- Several disjoint dislike components

## Common Mistakes

- Allocating color of length n and then indexing person n (off-by-one)
- Building a directed dislike graph so a-b is walked only one way
- Confusing this with grouping friends; the edges are conflicts

## Interview Takeaway

Possible bipartition is isBipartite on the dislike graph with 1-based people.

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
