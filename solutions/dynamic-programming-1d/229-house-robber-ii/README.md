# 229. House Robber II

LeetCode: https://leetcode.com/problems/house-robber-ii/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Same adjacency rule as house robber, except the houses stand in a circle: the first and the last are neighbors too. Maximize cash without robbing any two adjacent houses, including that wrap-around pair.

## Pattern Recognition

Circular constraint reduced to two linear robber runs. Because the first and last cannot both be taken, the global answer is the better of 'rob the line that drops the last house' and 'rob the line that drops the first house'.

## Brute Force Approach

Try every subset that respects both linear adjacency and the wrap-around pair. Exponential. Memoized recursion that tracks whether house 0 was taken is the same idea as the two-range split, with more state.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

Reuse the linear house-robber DP (state / transition / base / left-to-right / two rollers) on two ranges. Range A is nums[0..n-2] (may take the first, never the last). Range B is nums[1..n-1] (may take the last, never the first). Answer max(rob(A), rob(B)). Base of the circle: if n == 1 the two ranges would both be empty, so return nums[0] directly.

## Why It Works

In any feasible circular plan, at least one of house 0 and house n-1 is skipped. Conditioning on which end is forbidden turns the circle into a line, where the linear recurrence is already optimal. Taking the max of the two conditioned problems recovers the best plan that could have existed on the circle. Plans that skip both ends are feasible in both ranges and are therefore not missed, only duplicated.

## Walkthrough

nums = [4, 8, 2, 9, 3]. n=5, so compare rob([4, 8, 2, 9]) and rob([8, 2, 9, 3]). First range: 4; max(4,8)=8; max(8,4+2)=8; max(8,8+9)=17. Second range: 8; max(8,2)=8; max(8,8+9)=17; max(17,8+3)=17. Answer 17 (houses 8 and 9). Taking 4 with 9 is only 13; taking 4 with 2 and 3 is 9; the wrap 4+3 is illegal with nothing in between that beats 17.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

One pass that tracks four rolling values: best-with-first-forced-skip vs best-with-first-taken, then reject a taken-first plan that also took the last. The two-call split is easier to get right.

## Edge Cases

- One house: must return that house, not zero
- Two houses: answer is the larger; each linear run is a singleton
- All houses equal: skip every other, and the circle just forbids taking both ends

## Common Mistakes

- Running linear rob on the whole array and hoping the wrap takes care of itself
- Forgetting the n == 1 guard, which makes both slices empty and returns 0
- Excluding both ends always (nums[1:-1]) and missing a plan that uses exactly one end

## Interview Takeaway

Circular house robber is max(linear rob without the last, linear rob without the first).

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
