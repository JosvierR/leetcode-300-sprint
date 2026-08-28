# 066. Car Fleet

LeetCode: https://leetcode.com/problems/car-fleet/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Cars drive toward a finish line on a single lane. A faster car that catches a slower one in front must match its speed from then on, forming a fleet. Fleets cannot pass. Count how many fleets arrive at the target.

## Pattern Recognition

Process cars from closest to the target backward. The stack of arrival times is monotonic increasing: a new car is a new fleet only when it would arrive strictly later than the fleet immediately ahead.

## Brute Force Approach

Simulate time until every car reaches the target, merging whenever a rear car's position meets the one in front. Fine-grained simulation is messy with fractional times.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Sort by position descending (nearest to target first). Each car's solo arrival time is (target - position) / speed. Scan that order. If this car's time is <= the arrival time of the fleet ahead (stack top), it catches that fleet before the target and disappears into it. If its time is strictly greater, it never catches, so push a new fleet time. The stack length is the fleet count.

## Why It Works

A car can only collide with someone in front. After sorting, 'in front' means already processed. Catching is equivalent to arriving no later than that front fleet. Pop is not even needed: joining means we simply do not push. Invariant: stack times are strictly increasing, each entry a fleet that the cars behind still have not swallowed.

## Walkthrough

target = 10, cars (pos, speed) = (0, 2), (4, 1), (6, 3)

Sort by pos descending: (6, 3), (4, 1), (0, 2)
times: (10-6)/3 = 1.333, (10-4)/1 = 6, (10-0)/2 = 5

- time 1.333: stack empty, push. stack=[1.333]
- time 6: 6 > 1.333, never catches, push. stack=[1.333, 6]
- time 5: 5 > 6? no. Catches the pos-4 fleet, do not push.

Two fleets. The back car arrives at t=5, the middle at t=6, so the back car meets the middle before the line and they merge.

## Complexity

Time: O(n log n)

Space: O(n)

## Edge Cases

- One car is one fleet.
- Equal arrival times count as one fleet.
- A slow car nearest the target blocks everyone behind who would arrive later.
- A fast car that still arrives later than the front remains a separate fleet.

## Common Mistakes

- Sorting by speed instead of position.
- Processing from the start of the road instead of from the target.
- Using integer division for arrival time and merging the wrong cars.
- Pushing even when time <= stack top, which double-counts a merged fleet.

## Interview Takeaway

From the finish line backward, a car is a new fleet only if it is strictly slower to arrive than the fleet in front of it.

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
