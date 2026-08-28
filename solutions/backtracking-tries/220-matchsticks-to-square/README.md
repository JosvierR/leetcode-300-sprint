# 220. Matchsticks to Square

LeetCode: https://leetcode.com/problems/matchsticks-to-square/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Given stick lengths, decide whether they can form a square: four sides, same length, each stick used once, sticks laid end to end along a side (no breaking).

## Pattern Recognition

Partition to k equal subsets with k = 4. Same decision tree: choice of unused stick, constraint remain and used, recurse, undo. Target side is sum/4.

## Brute Force Approach

Assign each stick to one of four sides and check equality. 4^n with n up to 15 is too slow without pruning.

### Complexity

Time: O(4^n)

Space: O(n)

## Optimal Approach

If sum is not divisible by 4 or a stick is longer than sum/4, reject. Sort descending. DFS that completes four sides the same way as k-subset partition: fill current remain, then start the next side. Duplicate skip and 'failed first stick of a side' prune keep it fast enough.

## Why It Works

A square is four partitions of equal sum. Geometry other than the perimeter split (angles, 2D packing) is not part of this problem: only the four equal length groups matter.

## Walkthrough

sticks = [1, 1, 1, 1, 2, 2, 2, 2]. Sum 12, side 3.

Sorted [2,2,2,2,1,1,1,1]. First side 2+1. Second 2+1. Third 2+1. Fourth 2+1. True.

sticks = [2, 2, 2, 2, 2, 2]. Sum 12, side 3. Every stick is 2. 2 < 3 but 2+2 = 4 > 3, so no side can be completed. DFS fails after trying 2 as the first stick of side 1 (remain stays 1, nothing fits) and the first-pick prune returns False.

## Complexity

Time: O(4^n)

Space: O(n)

## Edge Cases

- Fewer than 4 sticks cannot form 4 nonempty sides if zeros are forbidden; zeros are rare in constraints.
- One stick longer than the side.
- Sum not divisible by 4.
- All sticks equal to the side: four sticks of the same length is True; six sticks of that length is False.

## Common Mistakes

- Checking only that the total is divisible by 4.
- Reusing a stick on two sides.
- Allowing a side to exceed `side` and hoping a later negative remain check saves you without a used flag.

## Interview Takeaway

Matchsticks to square is k=4 subset partition: four equal sides, same DFS and pruning.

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
