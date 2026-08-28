# 149. Vertical Order Traversal of a Binary Tree

LeetCode: https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/

Difficulty: Hard

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Report node values grouped by vertical column, left column to right. Inside a column, higher rows come first. If two nodes share the same column and the same row, the smaller value comes first. That last tie-break is what makes this harder than a plain vertical BFS.

## Pattern Recognition

Annotate every node with (row, col) during BFS, collect triples, then sort by col, then row, then value. Group the sorted stream by column. Left child is (row+1, col-1), right child is (row+1, col+1).

## Brute Force Approach

BFS into a map of column to unsorted list, then for each column sort by (row, val). Same idea; sorting one global list of triples is simpler and equivalent.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Level-order walk recording (col, row, val) so a single Python sort uses exactly the required key order. Then scan the sorted triples and start a new output bucket whenever col changes. Root sits at (0, 0).

## Why It Works

Column is the primary grouping. Row is the geometric top-to-bottom order within a column. Value is the remaining tie: two nodes can land on the same (row, col) when they are not parent/child — typically a left-child's right descendant and a right-child's left descendant meeting in the middle. BFS order alone is not a substitute for that value sort.

## Walkthrough

Tree 4 / 2 6 / 1 3 5 7. Positions: 4 at (row0,col0); 2 at (1,-1), 6 at (1,1); 1 at (2,-2), 3 at (2,0), 5 at (2,0), 7 at (2,2). 3 and 5 share row 2 col 0. Sort by (col,row,val): col -2 -> [1]; -1 -> [2]; 0 -> 4 then 3 then 5 (3<5); 1 -> [6]; 2 -> [7]. Output [[1],[2],[4,3,5],[6],[7]]. If 3 and 5 were swapped as values, the same positions would still list the smaller number first.

## Complexity

Time: O(n log n)

Space: O(n)

## Alternative Approaches

DFS with the same (row, col) annotations, then the same global sort. A dict[col] of lists also works if you sort each bucket by (row, val) and iterate columns from min to max.

## Edge Cases

- Single node: [[val]]
- Left-only spine: one node per column, columns decreasing
- Two nodes at the same (row, col): must sort by value, not by BFS discovery
- Negative columns from a long left chain; still report left to right

## Common Mistakes

- Using LC 314 vertical order (BFS left-to-right per column) and skipping the value tie-break
- Sorting by value before row, which mixes different depths
- Putting the left child at col+1
- Grouping by row instead of column

## Interview Takeaway

Vertical traversal 987 is sort by column, then row, then value — BFS only assigns coordinates; it does not define the order.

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
