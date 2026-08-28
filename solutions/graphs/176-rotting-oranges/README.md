# 176. Rotting Oranges

LeetCode: https://leetcode.com/problems/rotting-oranges/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Grid cells are empty (0), a fresh orange (1), or a rotten orange (2). Every minute, every rotten orange simultaneously rots adjacent fresh ones (4-dir). Return the minutes until no fresh orange remains, or -1 if some fresh orange is unreachable.

## Pattern Recognition

Multi-source BFS. All initially rotten oranges are sources at time 0. Distance from the nearest source is the minute that cell rots. A queue seeded with every 2, plus a remaining-fresh counter, is the whole algorithm. Level-order or (cell, time) tuples both encode minutes.

## Brute Force Approach

Repeatedly scan the whole grid, rot any fresh neighbor of a rotten cell, and count rounds until a scan changes nothing. Each round is O(mn) and you may need O(mn) rounds, so quadratic. It also mishandles simultaneity if you rot in-place in the same scan (a newly rotten orange might spread in the same minute).

### Complexity

Time: O((mn)^2)

Space: O(1)

## Optimal Approach

Enqueue every rotten cell with time 0 and count fresh. BFS: pop (r,c,t), set minutes=t, and for each fresh neighbor mark it rotten immediately (so it is not enqueued twice), decrement fresh, enqueue with t+1. When the queue is empty, if fresh is still positive return -1, else minutes. No fresh and no rotten yields 0 because the loop never runs and fresh is 0.

## Why It Works

Rot spreads one step per minute from every current rotten cell at once, which is exactly BFS layers from multiple sources. Marking on enqueue is the visit rule: the first time a fresh cell is reached is by a closest rotten source, so that time is minimal and final. Unreachable fresh cells never enter the queue, leaving a positive leftover count.

## Walkthrough

Grid: row0 = 2 1 1, row1 = 1 0 1, row2 = 0 1 1. Queue starts at (0,0,t=0), fresh=6. Pop t=0, rot (0,1) and (1,0) at t=1, fresh=4. Pop those: (0,1) rots (0,2) at t=2; (1,0) has no fresh neighbor (bottom is 0). (0,2) rots (1,2) at t=3. (1,2) rots (2,2) at t=4. (2,2) rots (2,1) at t=5. Queue drains, fresh=0, minutes=5. The hole at (1,1) forced the long path around the right side.

## Complexity

Time: O(mn)

Space: O(mn)

## Alternative Approaches

Level-size BFS: for _ in range(len(queue)) per minute, increment a counter once per level. Same idea, no time field on the tuple.

## Edge Cases

- No fresh oranges: 0 even if the grid has rotten or is empty of fruit
- Fresh orange walled off by empties: -1
- Already all rotten: 0
- Single fresh orange and no rotten: -1

## Common Mistakes

- Seeding the queue with only one rotten orange when several should tick in parallel
- Returning the number of BFS pops instead of the last timestamp
- Forgetting to return -1 when leftover fresh > 0
- Rotting empty cells (0) or re-processing already rotten cells and inflating time

## Interview Takeaway

Rotting oranges is multi-source BFS: all 2's start at minute 0; leftover fresh means -1.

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
