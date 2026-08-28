# 034. Container With Most Water

LeetCode: https://leetcode.com/problems/container-with-most-water/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Vertical lines stand at integer x-coordinates 0..n-1. Their heights are given. Choose two lines that, together with the x-axis, form a container. Water height is the shorter line; width is the distance between indices. Return the maximum area among all pairs. You cannot slant the container.

## Pattern Recognition

Area is min(height[i], height[j]) * (j - i). Width shrinks as indices move inward, so the only way a narrower pair can win is with a taller limiting side. That suggests starting at maximum width and discarding the shorter wall, which cannot improve any remaining pair that still uses it.

## Brute Force Approach

Evaluate every pair (i, j). Correct, quadratic, and what you mention first so the interviewer knows you understand the area formula before you optimize.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

left = 0, right = n-1. Compute area with the current pair and keep a running max. Then move the pointer at the shorter line inward (either pointer if they tie). Repeat until the pointers meet. You never move the taller line by itself, because that would only shrink width while the min height cannot increase past the shorter line you just abandoned.

## Why It Works

Suppose height[left] <= height[right]. Every container that still uses left with a right endpoint in (left, right] has width at most the current width and height at most height[left], so none of them beat the current area. Discarding left is therefore safe. The argument is symmetric. Ties can move either side; moving the right pointer is a fine convention.

## Walkthrough

height = [2, 1, 5, 3, 4, 2]. left=0 (2), right=5 (2), width=5, area=10, best=10. Equal heights, move right to 4 (4). Now min(2,4)*4=8, left is shorter so left becomes 1 (1). min(1,4)*3=3, move left to 2 (5). min(5,4)*2=8, right is shorter so right becomes 3 (3). min(5,3)*1=3, right becomes 2 and the loop ends. best stays 10, the full-width pair of two 2-height lines.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Exactly two lines: the answer is simply min * 1
- Strictly increasing heights: the best pair often includes the last line
- All heights equal: the answer is height * (n-1), found on the first iteration
- A very tall middle line that still loses to a wider shorter pair

## Common Mistakes

- Moving the taller pointer, which can skip the true maximum
- Using the taller height instead of min when computing area
- Off-by-one width (right - left + 1 instead of right - left)
- Assuming you must consider every pair that includes the global max height

## Interview Takeaway

When area is min(ends) times width, start at the widest pair and always drop the shorter end; that end is proven not to appear in a better pair.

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
