# 240. Delete and Earn

LeetCode: https://leetcode.com/problems/delete-and-earn/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

You may pick a number v, score v, and then every copy of v is taken, but every copy of v-1 and v+1 is deleted and cannot be scored. Repeat until the array is empty. Maximize the total score.

## Pattern Recognition

Reduce to house robber. Bucket the total points of each value, then values become houses on a line: taking value v forbids taking v-1, which is exactly the adjacent-house constraint.

## Brute Force Approach

At each step choose a remaining value, add points, delete neighbors, recurse. Exponential in the number of distinct values, with overlapping subproblems on the remaining set.

### Complexity

Time: O(2^d)

Space: O(d)

## Optimal Approach

Build points[v] = v * (count of v). Missing values stay 0, which the robber will skip for free. State: same as house robber on the points array, dp[v] = max score using values <= v. Transition: skip v (dp[v-1]) or take all copies of v (dp[v-2] + points[v]). Base: dp before 0 is 0. Traversal: v from 0 to max(nums), left to right. Space: two rollers on top of the O(max_val) points table.

## Why It Works

If you ever take one copy of v you might as well take every copy: they all score, and the neighbor penalty is the same. After collapsing copies, the only remaining conflict is between neighboring integers, so the house-robber recurrence is exact. Zero buckets for missing integers keep the index alignment with the numeric line.

## Walkthrough

nums = [2, 2, 3, 3, 3, 4]. points[2]=4, points[3]=9, points[4]=4. Rob [0, 0, 4, 9, 4]: 0, 0, 4, max(4, 0+9)=9, max(9, 4+4)=9. Return 9 (take the three 3s, delete 2s and 4s). Taking 2s and 4s instead is 8.

## Complexity

Time: O(n + max(nums))

Space: O(max(nums))

## Alternative Approaches

If max(nums) is huge, walk sorted unique keys and apply the same take/skip using the previous key only when it equals current-1; otherwise taking both is legal. O(n log n) from the sort.

## Edge Cases

- All numbers equal: take them all (no neighbor exists)
- A pair of adjacent values only: take the side with more total points
- Sparse large max with few elements: the points array is still sized by max, which is fine under typical limits

## Common Mistakes

- Storing counts instead of value*count, then forgetting to multiply back when taking
- Sorting unique values and skipping the numeric gap (2 then 5 are not adjacent houses)
- Not collapsing duplicates, so two 3s look like adjacent houses of equal value

## Interview Takeaway

Delete and earn: bucket points by value, then house-robber along the number line.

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
