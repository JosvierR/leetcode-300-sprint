# 150. House Robber III

LeetCode: https://leetcode.com/problems/house-robber-iii/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Each tree node is a house with money. You may not rob two directly linked houses (parent and child). Maximize the total. Unlike the linear House Robber, the constraint is along tree edges, not along a line.

## Pattern Recognition

Tree DP returning a pair per node: the best total if you rob this node, and the best total if you skip it. Children are solved first (post-order).

## Brute Force Approach

At each node, branch on rob vs skip and recurse, overlapping the same subtrees exponentially. Memoizing (node, robbed_parent) also works but stores two states per node explicitly in a map.

### Complexity

Time: O(2^n)

Space: O(h)

## Optimal Approach

dfs returns (rob_this, skip_this). rob_this = node.val + skip of left + skip of right, because children cannot be robbed. skip_this = max(rob, skip) of left plus the same for right, because each child is chosen independently. The answer at the root is max of its two numbers. Null is (0, 0).

## Why It Works

The pair is a complete summary of the subtree: every ancestor only needs to know the best-with-this-node and best-without. Robbing the node forces both children into their skip state. Skipping the node does not force the children to be robbed; each child still picks its own better option. Computing both numbers in one visit makes the work linear.

## Walkthrough

Tree 8 / 4 9 / 1 7 null 2. Leaves: 1 -> (1,0), 7 -> (7,0), 2 -> (2,0). Node 4: rob=4+0+0=4, skip=max(1,0)+max(7,0)=8, pair (4,8). Node 9: rob=9+0=9, skip=max(2,0)=2, pair (9,2). Root 8: rob=8+8+2=18, skip=max(4,8)+max(9,2)=17. Answer max(18,17)=18, which is 8+1+7+2 (root plus grandchildren, skipping 4 and 9).

## Complexity

Time: O(n)

Space: O(h)

## Alternative Approaches

Memoized recursion with a (node, parent_robbed) boolean. Same O(n) after caching, two calls per node instead of a returned pair.

## Edge Cases

- Empty tree returns 0
- Single node returns its value
- A rich parent with richer children: skip_this at the parent should win
- Negative values are not used in this problem; all house values are non-negative

## Common Mistakes

- Adding max of children into rob_this, which can rob a child along with the parent
- Setting skip_this to left_skip + right_skip, which refuses profitable children
- Returning only rob_this at the root
- Running linear House Robber on a level-order array, which allows parent-child pairs that sit on different levels but are still adjacent

## Interview Takeaway

House Robber on a tree is a pair at each node: rob this (must skip children) vs skip this (take the max of each child's pair).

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
