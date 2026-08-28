# 175. Surrounded Regions

LeetCode: https://leetcode.com/problems/surrounded-regions/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A board of 'X' and 'O'. Capture every 'O' region that is fully surrounded by 'X' by flipping those O's to X. Any 'O' that touches the border (or is connected to one that does) is unsurrounded and must stay 'O'. Mutate the board in place.

## Pattern Recognition

Invert the question. Surrounded regions are hard to identify from the inside. Unsurrounded O's are easy: they are the component of O's that touch a border. Flood fill from every border 'O', mark those cells as safe, then flip every remaining 'O' to 'X' and restore the safe marks.

## Brute Force Approach

For each interior 'O', DFS and see whether the component ever hits a border. If not, flip the whole component. You need a visited set per attempt or you re-explore. Correct but starts many searches and is easy to flip too early while the scan is still walking the region.

### Complexity

Time: O(mn)

Space: O(mn)

## Optimal Approach

DFS/BFS from each border cell that is 'O', painting those cells with a sentinel (here 'S'). After the border floods, a full scan: leftover 'O' cannot reach a border, so write 'X'; 'S' is unsurrounded, write 'O' back. Border cells themselves are never captured.

## Why It Works

A region is unsurrounded iff it has a path of O's to the border. That is exactly the set reachable by flood fill from border O's. Complement = surrounded. The sentinel keeps the two kinds of O distinct during the final rewrite. Connectivity is 4-directional, same as islands.

## Walkthrough

Board 4x4: row0 XXXX, row1 XOOX, row2 XXOX, row3 XOXX. Border O at (3,1): DFS marks (3,1) as S; its neighbors are X or out of bounds, so the interior blob at (1,1),(1,2),(2,2) is untouched. Flip pass: those three O's become X, S at (3,1) returns to O. Interior region was closed off by X's; the bottom O survived because it sat on the border.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

BFS from border O's. Union-Find: union all border O's to a dummy 'safe' node, union adjacent O's, then flip any O not in the safe component.

## Edge Cases

- No O's: board unchanged
- All O's: entire board is unsurrounded (every cell reaches a border)
- 1xn or nx1: every O is on the border, nothing flips
- A doughnut of X with O in the very center: center flips

## Common Mistakes

- Flipping border-connected O's
- Using 8-direction connectivity
- Marking visited but still flipping those cells because the final pass does not distinguish safe vs captured
- Returning a new board instead of mutating in place

## Interview Takeaway

Surrounded regions: mark unsurrounded O's from the borders, then flip whatever O remains.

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
