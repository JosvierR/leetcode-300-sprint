# 035. Trapping Rain Water

LeetCode: https://leetcode.com/problems/trapping-rain-water/

Difficulty: Hard

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

An elevation map is given as non-negative bar heights of width 1. Rain falls and fills every unit that is trapped between taller bars to the left and right. Water on a bar cannot rise above the lower of the highest wall on its left and the highest wall on its right. Return the total trapped units. Bars themselves occupy space, so a bar of height h at a location that could hold m only traps m - h (or zero).

## Pattern Recognition

Each index i traps max(0, min(max_left[i], max_right[i]) - height[i]). Computing those two running maxima in arrays is linear extra memory. Two pointers collapse it to O(1) space: the side whose current height is smaller is limited by its own running max, because the other side already offers a wall at least as tall.

## Brute Force Approach

For every index, scan left for the max wall and scan right for the max wall, then add the trapped units. O(n^2) and the usual way to derive the formula before you cache the maxima.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

left and right start at the ends with left_max = right_max = 0. While they have not crossed, compare height[left] and height[right]. If the left bar is shorter or equal, the water at left is bounded by left_max: either raise left_max when this bar is a new left wall, or add left_max - height[left]. Then left += 1. Otherwise do the symmetric update on the right. Sum as you go.

## Why It Works

Water at an index is min(highest wall to its left, highest wall to its right) minus its own height. When height[left] <= height[right], some bar at or right of right is at least height[right], which is already >= height[left] and >= every left_max we have stored. So the min of the two walls for the left index is exactly left_max. That lets us settle the left index without knowing the true global right max. The symmetric claim settles the right index.

## Walkthrough

height = [3, 0, 2, 0, 4]. left=0, right=4, both maxes 0. 3 <= 4, so left_max becomes 3, left moves to 1. Now 0 <= 4 and 0 < left_max, water += 3 (total 3), left to 2. 2 <= 4 and 2 < 3, water += 1 (total 4), left to 3. 0 <= 4, water += 3 (total 7), left to 4. Pointers meet. Check: bar 1 traps 3, bar 2 traps 1, bar 3 traps 3, total 7.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Precompute left_max[i] and right_max[i] in two linear passes, then a third pass adds min(left_max[i], right_max[i]) - height[i]. Same time, O(n) space, easier to prove. A monotonic stack of indices also works: when a taller bar arrives, pop the valley and add width * bounded height. The stack is the version to mention if the interviewer asks for another O(n) approach.

## Edge Cases

- Empty or single-bar map: zero water
- Strictly increasing or strictly decreasing: nothing trapped
- A valley of zeros between two equal walls
- Plateaus: several bars at the same height in the middle of a basin
- Leading or trailing zeros that never form a left or right wall

## Common Mistakes

- Using max(left_max, right_max) instead of min as the water ceiling
- Updating left_max after adding water, which double-counts the current bar as a wall
- Moving both pointers in one step and skipping a valley
- Forgetting that water at a bar that equals its bounding max is zero, not negative

## Interview Takeaway

Trapped water at i is min(left wall, right wall) - height[i]; two pointers let the shorter current side trust its own running max as that min.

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
