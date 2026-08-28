# 154. Task Scheduler

LeetCode: https://leetcode.com/problems/task-scheduler/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

You must run a list of CPU tasks. The same letter may not run again until n other slots have passed (idle or a different letter). Return the fewest slots needed to finish every task, including idles.

## Pattern Recognition

The bottleneck is the most frequent letter: it forces (max_f - 1) gaps of width n, plus a final run of every letter that shares that frequency. If other tasks fill those gaps, idle time collapses and the answer is just the number of tasks.

## Brute Force Approach

Simulate slot by slot with a max-heap of remaining counts and a cooldown queue of (ready_time, task). Each slot pick the currently available highest count. Correct but easy to get the cooldown off by one.

### Complexity

Time: O(slots * u log u)

Space: O(u)

## Optimal Approach

Count frequencies. Let max_f be the highest count and n_max how many letters share it. A tight layout is (max_f - 1) frames of size (n + 1), then n_max tasks in the last frame: (max_f - 1) * (n + 1) + n_max. If that is smaller than len(tasks), other tasks already filled every idle, so return len(tasks).

## Why It Works

Place A, the most frequent task, at positions 0, n+1, 2(n+1), ... . Between two A's there are exactly n slots that must not be A. Other tasks (and leftover copies of the second-most-frequent letters) occupy those slots. When several letters share max_f they all sit in every frame including the last, which is why n_max is added. You cannot do better than this skeleton, and you cannot do worse than 'no idle at all', hence the max with len(tasks).

## Walkthrough

tasks = ['A', 'A', 'A', 'B', 'B', 'C'], n = 2. max_f = 3, n_max = 1. Formula (3-1)*(2+1)+1 = 7, len = 6, answer 7.
Skeleton: A _ _ A _ _ A. Fill B then C: A B C A B _ A. One idle remains.
If the input were six distinct letters, formula would undershoot and max(len, ...) would return 6 with zero idle.

## Complexity

Time: O(u)

Space: O(u)

## Alternative Approaches

Greedy simulation: max-heap of counts, each round pop up to n+1 distinct tasks, decrement, push leftovers back. The number of rounds times (n+1), minus unused slots in the last round, matches the formula.

## Edge Cases

- n = 0: no cooling, answer is len(tasks).
- All tasks the same letter: answer is (count-1)*(n+1)+1.
- Two letters tied for max frequency: n_max = 2 fills the last frame with both.
- More filler tasks than idle holes: formula < len(tasks), return len(tasks).

## Common Mistakes

- Forgetting n_max and using (max_f-1)*(n+1)+1 even when two letters share the max count.
- Returning the formula without max(..., len(tasks)), which undercounts when idles are fully filled.
- Using n instead of n+1 as the frame width.
- Heap simulation that cools for n slots including the task's own slot, off by one.

## Interview Takeaway

Task scheduler is max(len(tasks), (max_f-1)*(n+1)+how-many-hit-max_f).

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
