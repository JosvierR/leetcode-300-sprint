# 164. Jump Game II

LeetCode: https://leetcode.com/problems/jump-game-ii/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Same jump rules as Jump Game, but now you must return the minimum number of jumps to reach the last index. The last index is always reachable, so you do not need a failure path.

## Pattern Recognition

Greedy BFS on the array: each jump is a level. end is the right edge of the current level (indices reachable with the jumps used so far). farthest is the farthest index you can see while scanning that level. When i hits end, you are forced to take one more jump and the new level ends at farthest.

## Brute Force Approach

DP: min_jumps[i] = 1 + min of min_jumps[j] over j that can reach i. O(n^2).

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

jumps = 0, end = 0, farthest = 0. Scan i from 0 to n-2 (you never jump from the last index). Update farthest with i+nums[i]. When i equals end, increment jumps and set end = farthest. After the scan, jumps is the shortest path length.

## Why It Works

All indices in (previous_end, end] are reachable in the same number of jumps. The best next jump is the one that maximizes the reach among those indices; that maximum is farthest. Closing a level at end and opening the next at farthest is exactly BFS without a queue. Stopping at n-2 avoids counting a phantom jump after you have already reached the end.

## Walkthrough

nums = [2, 3, 1, 1, 4], n-1 = 4.
i=0: farthest = 2, i == end 0, jumps = 1, end = 2. First jump covers up to index 2.
i=1: farthest = max(2, 4) = 4.
i=2: farthest = 4, i == end 2, jumps = 2, end = 4.
i=3: farthest stays 4, i != end.
Loop ends. Two jumps: 0 -> 1 -> 4.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Length 1: loop does not run, jumps stays 0.
- Every nums[i] = 1: jumps = n-1, each level is a single index.
- nums[0] already reaches the end: one jump, end becomes farthest on i=0.
- A later 0 that is still inside a previous farthest: you never stand on it as a required launch point.

## Common Mistakes

- Iterating through the last index, which adds an extra jump when end lands on n-1.
- Resetting farthest to 0 at each level instead of carrying the max already computed.
- Returning farthest or end instead of jumps.
- Mixing this with canJump's early False; here the end is guaranteed reachable.

## Interview Takeaway

Jump Game II is BFS levels on an array: when i hits the current end, take one jump and extend end to the farthest seen.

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
