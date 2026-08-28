# 252. Unique Paths II

LeetCode: https://leetcode.com/problems/unique-paths-ii/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Same robot, same only-right-or-down rule, but some cells are blocked. Blocked cells cannot be entered. Return how many paths still reach the finish.

## Pattern Recognition

Grid DP with a kill switch. The unique-paths recurrence still holds, except a blocked cell contributes zero ways and cuts off anything that would have come through it.

## Brute Force Approach

DFS from the start, skip blocked cells and out-of-bounds, count arrivals at the finish. Memoizing by cell is the 2-D DP.

### Complexity

Time: O(2^{m+n})

Space: O(m+n)

## Optimal Approach

State: ways[c] after processing row r is paths to (r, c). Transition: if the cell is an obstacle, ways[c] = 0; else ways[c] += ways[c-1] (above is the old ways[c], left is the new ways[c-1]). Base: ways[0] starts at 1, then the start cell itself zeros it if blocked. Order: rows top-down, columns left-right so left is current row and 'above' is previous. Space: one row.

## Why It Works

A blocked cell is a node with out-degree zero in the path DAG. Setting its count to 0 propagates the cut: every later cell that had only that incoming route also becomes 0. Unblocked cells still sum two disjoint incoming streams.

## Walkthrough

Grid [[0, 0, 0], [0, 1, 0], [0, 0, 0]]. Start ways=[1, 0, 0]. Row 0: [1, 1, 1]. Row 1 hits the middle obstacle: [1, 0, 1] (right cell gets 0 from left plus 1 from above). Row 2: col0 stays 1, col1 = 0+1=1, col2 = 1+1=2. Answer 2 (around the block, two sides).

## Complexity

Time: O(m*n)

Space: O(n)

## Edge Cases

- Start cell blocked: answer 0.
- Finish cell blocked: answer 0.
- A whole first row or column blocked mid-way zeros the rest of that line.

## Common Mistakes

- Forgetting to zero the rolling cell on an obstacle, so leftover 'above' ways leak through.
- Treating obstacle as 0 and empty as 1, the opposite of the grid encoding.

## Interview Takeaway

Obstacles set a DP cell to zero; the rest is the same two-incoming-path addition.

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
