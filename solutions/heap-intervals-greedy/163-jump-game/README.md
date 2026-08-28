# 163. Jump Game

LeetCode: https://leetcode.com/problems/jump-game/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

You stand at index 0 of an array. From i you may jump to any index in (i, i+nums[i]]. Decide whether you can reach the last index. Landing exactly on the last index counts; overshooting past it also counts as success.

## Pattern Recognition

Greedy farthest-reach. The reachable prefix is [0, farthest]. When you visit i inside that prefix you may extend farthest to i+nums[i]. If some i is beyond farthest, a gap has opened and the end is impossible.

## Brute Force Approach

DFS/BFS from 0, trying every legal jump. Memoizing 'can reach from i' is O(n^2) in the worst case when nums[i] is large.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

farthest starts at 0. For each index i, if i > farthest return False (you cannot even stand here). Else farthest = max(farthest, i + nums[i]). If farthest reaches or passes n-1, return True. If the loop finishes, you stood on every index, including the last.

## Why It Works

Reachability from 0 is a single growing interval: if i is reachable then every j in [i, i+nums[i]] is reachable, so the union of those intervals is [0, max_i (i+nums[i])] over reachable i. Tracking only that max is enough. A gap appears iff some index is visited with i > farthest; then every later index is also cut off.

## Walkthrough

nums = [2, 3, 1, 1, 4]. i=0, farthest = 2. i=1, farthest = max(2, 4) = 4 which is the last index, True.
nums = [3, 2, 1, 0, 4]. i=0 farthest=3; i=1,2,3 stay at 3; i=3 is still reachable but adds 0; i=4 > 3, False. The 0 opened a gap before the 4.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Single element: already at the end, True even if nums[0] is 0.
- nums[0] = 0 and n > 1: False immediately on i = 1.
- A 0 in the middle that is still bypassed by an earlier long jump: True.
- Last value is 0: irrelevant, you only need to reach that index, not jump from it.

## Common Mistakes

- Stopping at i == farthest without extending, missing a jump that starts exactly at the old frontier.
- Requiring an exact landing on n-1 rather than farthest >= n-1.
- Jumping only the full nums[i] instead of any distance up to it; the farthest greedy already covers the 'any distance' rule.
- O(n^2) nested loops that TLE on large jump lengths.

## Interview Takeaway

Jump Game is a running farthest index; a gap (i > farthest) means the end is unreachable.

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
