# 174. Pacific Atlantic Water Flow

LeetCode: https://leetcode.com/problems/pacific-atlantic-water-flow/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A height map sits between two oceans: Pacific touches the top and left borders, Atlantic the bottom and right. Rain at a cell can flow to a neighbor if that neighbor's height is less than or equal to the current cell. Return every cell from which water can reach both oceans.

## Pattern Recognition

Reverse the arrows. Flowing 'downhill to the ocean' from every cell is expensive. Instead DFS/BFS inland from each ocean, moving only to neighbors that are >= the current height (the reverse of downhill). A cell is a yes if both oceans' searches painted it.

## Brute Force Approach

From every cell, DFS downhill (to <= height) and see whether you hit a Pacific border and an Atlantic border. With memoization of (cell, which-ocean-reached) this can be made correct but still starts mn searches and is easy to get exponential without a cache. Interviewers expect the inward search.

### Complexity

Time: O((mn)^2)

Space: O(mn)

## Optimal Approach

Allocate two boolean grids. DFS from every Pacific-border cell into cells that are not yet marked and whose height is >= the cell you came from. Repeat from Atlantic borders into a second grid. Scan the map and emit [r,c] where both flags are true. Corners belong to both oceans and are seeded twice, which is fine.

## Why It Works

If water can flow from A down to B, then a reverse walk from B can climb to A. Starting from every ocean-adjacent cell, the reverse walk's reachable set is exactly the cells that can drain into that ocean. Intersection is both. Climbing only onto >= heights is the reverse of the downhill rule, so you never mark a cell that could not actually drain.

## Walkthrough

Heights 3x3: row0 = 1 2 3, row1 = 8 9 4, row2 = 7 6 5. Pacific DFS from top/left paints the whole grid because each step inland is non-decreasing toward the interior peak 9, then still reachable along the spiral. Atlantic from bottom/right also paints everything. Intersection is all nine cells. A blocking wall: replace 9 with 0. Pacific still reaches (1,0)=8 and (2,0)=7 and the top row; Atlantic reaches the right column and bottom row. Cell (1,1)=0 is a pit: reverse walk cannot climb out of 0 onto 8/4/6/2 unless those were already marked from the other direction — here (1,1) is marked only if a border search steps onto it from a <= neighbor. Walk the flags: Pacific from (0,1)=2 cannot step to (1,1)=0 because 0 < 2. No Pacific seed reaches (1,1), so it drops out of the intersection even though Atlantic might.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

Multi-source BFS from each ocean's border cells with the same >= rule. Same linear bound.

## Edge Cases

- 1x1: that cell touches both oceans, return [[0,0]]
- A strictly decreasing row from left to right: left cells may miss the Atlantic
- Plateau of equal heights: water can flow everywhere on the plateau
- Empty matrix: []

## Common Mistakes

- Searching downhill from every cell instead of inland from the oceans
- Using > instead of >=, which blocks plateaus
- Forgetting that top-right and bottom-left corners touch both oceans
- Mutating heights as a visit flag and mixing the two oceans' state

## Interview Takeaway

Pacific/Atlantic: DFS inland from both oceans on >= heights, then take the intersection.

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
