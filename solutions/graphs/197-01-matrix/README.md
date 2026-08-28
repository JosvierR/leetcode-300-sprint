# 197. 01 Matrix

LeetCode: https://leetcode.com/problems/01-matrix/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A matrix of 0s and 1s. For every cell, write the Manhattan distance to the nearest 0. Zeros stay 0. You need a distance for every 1, not a path between two particular cells.

## Pattern Recognition

Multi-source BFS. All zeros are sources at distance 0. Expanding a 4-direction ring from every zero at once assigns each one the distance to the closest zero, because the first time BFS touches that one it came from the nearest source.

## Brute Force Approach

For each 1, BFS until you hit a 0. Correct, O((mn)^2) on a sea of ones with few zeros.

### Complexity

Time: O((mn)^2)

Space: O(mn)

## Optimal Approach

Enqueue every 0, mark them seen, dist 0. BFS: each unseen neighbor gets dist = parent+1 and is marked seen. Ones never start in the queue, so they receive a positive distance. You can also reuse mat in place if the interviewer allows mutating the input; a separate dist array is clearer.

## Why It Works

The nearest-zero problem is shortest path on a grid with every zero as a simultaneous source. Super-source thinking: imagine a fictional node linked to all zeros with edge 0; BFS from that super-source is exactly 'queue all zeros first'. First visit is optimal for unit edges, so you never need a second pass or a min() against another zero.

## Walkthrough

mat = [[0,1,1],[1,1,1],[1,1,1]]. Queue starts with (0,0). First ring: (0,1) and (1,0) get 1. Second ring: (0,2), (1,1), (2,0) get 2. Third: (1,2), (2,1) get 3. Last (2,2) gets 4. If there were a zero at (2,2) as well, (2,2) would start at 0 and the far ones would take min from both corners automatically by whichever source reached them first.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

Two-pass DP: sweep top-left to bottom-right offering top/left neighbors, then bottom-right to top-left offering bottom/right. O(mn) time, O(1) extra if you overwrite mat. Worth mentioning; BFS is easier to get right under pressure.

## Edge Cases

- All zeros: answer is the same matrix of zeros
- A single 0 in a corner and the rest 1s: distances are r+c from that corner
- 1x1 matrix [[0]] or [[1]] (the latter still has a 0 somewhere per constraints usually; if a 1 had no zero the problem guarantees at least one 0)
- Long thin corridor of ones

## Common Mistakes

- BFS from each 1 separately and TLE
- Using 8 directions; distance is 4-neighbor Manhattan
- Starting the queue from ones instead of zeros
- Forgetting to mark seen and revisiting cells with larger distances

## Interview Takeaway

Distance to the nearest 0 is one multi-source BFS started from every zero.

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
