# 294. Bitwise AND of Numbers Range

LeetCode: https://leetcode.com/problems/bitwise-and-of-numbers-range/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Given two non-negative integers left <= right, compute the bitwise AND of every integer in the closed range [left, right]. The range can be long, so you cannot loop from left to right.

## Pattern Recognition

Common binary prefix. AND across a range zeros any bit that flips at least once inside the range. Bits that never flip are the shared prefix of left and right. Shift both right until they become equal; the discarded bits were the ones that differed. Shift that common value back.

## Brute Force Approach

Initialize answer = left and AND every integer through right. Correct but linear in (right - left), which can be 2^31.

### Complexity

Time: O(right - left)

Space: O(1)

## Optimal Approach

While left != right, right-shift both and count the shifts. When they match, they are the common prefix. Left-shift that value by the same count, filling the discarded positions with zeros (those bits cannot survive a full-range AND).

## Why It Works

If left and right differ, there is some bit position where they disagree; every bit to the right of the highest differing bit takes on both 0 and 1 across the range (the range is a contiguous block of integers). Those lower bits AND to 0. Shifting until left == right peels exactly those unstable bits. The remaining prefix is constant on [left, right], so it survives the AND. Equivalently, as long as left < right, n & (n-1) on the high end clears the lowest set bit of right and jumps toward left; repeating until right <= left yields the same common prefix.

## Walkthrough

left = 5 (0101), right = 7 (0111). Shift once: 0010 and 0011. Shift again: 0001 and 0001. Two shifts, result 0001 << 2 = 4. Check: 5 & 6 & 7 = 4. If left == right, the loop never runs and the answer is that number.

## Complexity

Time: O(bit width)

Space: O(1)

## Alternative Approaches

Brian Kernighan on the right endpoint: while left < right, right &= right - 1. When the loop ends, right is the AND of the range. Same idea, clears trailing ones of the high end until it sits inside the common prefix.

## Edge Cases

- left == right, answer is left
- Range that crosses a power of two, such as [7, 8], whose AND is 0
- left = 0, any right, AND is 0
- Full 32-bit span

## Common Mistakes

- Looping the range, which TLE on large gaps
- ANDing only left and right, missing that numbers in the middle can still zero extra bits (5 & 7 is 5, but 5 & 6 & 7 is 4)
- Shifting back the wrong count or using arithmetic shift ideas from signed languages

## Interview Takeaway

Range AND is the common prefix of the endpoints: shift until the two numbers match, then shift zeros back in.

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
