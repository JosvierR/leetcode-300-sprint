# 165. Gas Station

LeetCode: https://leetcode.com/problems/gas-station/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Stations sit on a circle. Station i gives gas[i] and the drive to i+1 costs cost[i]. Start with an empty tank at some station and complete one full loop without going negative. Return a valid starting index, or -1 if none exists. If a solution exists it is unique.

## Pattern Recognition

First check total gas versus total cost; if the net is negative, no start works. Otherwise a single scan finds the unique start: whenever the running tank dips below 0, every start inside the failed prefix is impossible, so reset the candidate to i+1 and the tank to 0.

## Brute Force Approach

For each start, simulate a full circle. O(n^2).

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

If sum(gas) < sum(cost) return -1. tank = 0, start = 0. For i in 0..n-1: tank += gas[i]-cost[i]; if tank < 0, set start = i+1 and tank = 0. After the loop, because the total is non-negative, start is a valid unique answer (it will be < n).

## Why It Works

If a prefix starting at s goes negative at i, then every start in [s, i] also fails: each of those starts has even less leftover when it reaches i. So s jumps to i+1. The leftover after a full pass of the remaining suffix plus the skipped prefix is the global surplus, which is non-negative by the total check, so the suffix start can finish the circle. Uniqueness follows from the same cut: two valid starts would imply a failed dip that contradicts both being valid.

## Walkthrough

gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2]. Diffs: -2, -2, -2, +3, +3. Total 0, so a start exists.
i=0 tank=-2 < 0, start=1, tank=0.
i=1 tank=-2, start=2, tank=0.
i=2 tank=-2, start=3, tank=0.
i=3 tank=3; i=4 tank=6. Return 3.
From 3: tank 4-1=3, then 5-2=6, then 1-3=4, 2-4=2, 3-5=0, never negative.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- n = 1: either gas[0] >= cost[0] and start 0, or -1.
- Total gas == total cost: a start exists; tank ends at 0 on a successful loop.
- Every prefix of diffs is negative until the last station: start is the last index.
- All diffs non-negative: start stays 0.

## Common Mistakes

- Skipping the total-sum check and returning start even when the whole circle is impossible (start would be n).
- Resetting start without resetting tank, so a leftover deficit poisons the next candidate.
- Using <= 0 and discarding a start that arrives empty at the next station, which is still legal.
- Simulating modulo indexing in the greedy scan; the reset proof already handles the wrap.

## Interview Takeaway

Gas station: if total gas is enough, the unique start is just after the lowest point of the running deficit.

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
