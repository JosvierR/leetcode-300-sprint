# 065. Daily Temperatures

LeetCode: https://leetcode.com/problems/daily-temperatures/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

For each day, how many days until a strictly warmer temperature appears? If none exists, that day is 0. You need the wait, not the warmer value itself.

## Pattern Recognition

Next-greater-element on indices. A monotonic decreasing stack of unresolved days: temperatures from bottom to top never increase. The current day is the first warmer day for everyone you can pop.

## Brute Force Approach

For each day i, scan i+1, i+2, ... until you find a larger temperature. Worst case O(n^2) on a strictly falling series.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Walk left to right holding indices of days still waiting for a warmer day. Invariant: stack temperatures are strictly decreasing. When today's temp is greater than the top, pop: today is that day's next warmer, so answer = today - popped_index. Then push today. Days left on the stack at the end never warm up; they already have 0.

## Why It Works

A pop discovers the nearest strictly greater temperature to the right. Anyone skipped between the popped day and today was colder than the popped day, so they could not have been a warmer day for it. Each index is pushed once and popped at most once.

## Walkthrough

temperatures = [70, 72, 68, 75]

day 0, 70: stack empty, push 0. stack=[0]
day 1, 72: 70 < 72, pop 0, answer[0]=1. push 1. stack=[1], answer=[1,0,0,0]
day 2, 68: 72 < 68? no. push 2. stack=[1,2]
day 3, 75: 68 < 75, pop 2, answer[2]=1; 72 < 75, pop 1, answer[1]=2. push 3.

answer = [1, 2, 1, 0]. Day 3 never pops, so it stays 0.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Strictly decreasing array: all zeros.
- Strictly increasing array: all ones except the last zero.
- Equal temperatures do not count as warmer; do not pop on ties.
- Single day: [0].

## Common Mistakes

- Storing temperatures instead of indices, then you cannot compute the day gap.
- Using <= and popping on equal days, which is the wrong next-greater.
- Writing the warmer temperature into the answer instead of the wait.

## Interview Takeaway

A decreasing index stack turns 'next warmer day' into: the current day is the answer for every index you pop.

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
