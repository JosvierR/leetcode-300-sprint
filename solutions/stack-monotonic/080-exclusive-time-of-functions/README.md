# 080. Exclusive Time of Functions

LeetCode: https://leetcode.com/problems/exclusive-time-of-functions/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

n functions run on a single-threaded CPU. Logs are chronological start/end events of the form 'id:start:t' or 'id:end:t' with integer timestamps. Exclusive time of a function is the number of time units it actually runs, not counting time spent in callees it invoked. Nested and even recursive calls of the same id are allowed. Return exclusive time for ids 0..n-1.

## Pattern Recognition

The call stack of function ids. Only the top of the stack owns the CPU. A start pauses the parent; an end finishes the top and resumes the parent. The trick is that timestamps are inclusive integer instants, so start and end credit different half-open ranges.

## Brute Force Approach

Expand each log into a timeline array of length last_timestamp+1 and mark which function owns each unit. Fine for tiny times, wasteful and awkward when timestamps are large.

### Complexity

Time: O(T + L)

Space: O(T)

## Optimal Approach

Parse logs in order. `stack` holds the active call chain (function ids). `prev_time` is the first timestamp not yet credited.

On start at t:
- The current top (if any) ran through [prev_time, t): add t - prev_time to that id. It does not run at t; the child starts at t.
- Push the new id.
- Set prev_time = t.

On end at t:
- The current top ran through [prev_time, t], inclusive: add t - prev_time + 1 to that id, then pop.
- The next unit after t is free for the parent, so prev_time = t + 1.

Because the job is single-threaded, there is always at most one running function, and ends match starts in LIFO order.

## Why It Works

Exclusive time is wall-clock while a function is the stack top. Switching on start gives the parent the half-open interval before t. Ending is inclusive because the end event occupies timestamp t. Moving prev_time to t+1 after an end prevents double-counting that instant when the parent resumes. Recursion is just the same id appearing twice on the stack; pops still charge the correct frame.

A pop (end) discovers how long the finishing frame ran since it last gained the CPU. A start does not pop; it only charges the paused parent.

## Walkthrough

n = 3, logs =
  0:start:0
  1:start:2
  2:start:3
  2:end:4
  1:end:6
  0:end:7

Timeline units 0..7: 0,0,1,2,2,1,1,0

start 0 @0: stack=[0], prev=0
start 1 @2: exclusive[0] += 2-0=2. stack=[0,1], prev=2
start 2 @3: exclusive[1] += 3-2=1. stack=[0,1,2], prev=3
end   2 @4: exclusive[2] += 4-3+1=2. stack=[0,1], prev=5
end   1 @6: exclusive[1] += 6-5+1=2. stack=[0], prev=7   (f1 total 1+2=3)
end   0 @7: exclusive[0] += 7-7+1=1. stack=[], prev=8   (f0 total 2+1=3)

Answer [3, 3, 2]. Note prev_time jumped to 5 after f2 ended, so f1 did not receive timestamp 4 (that belonged to f2) and did receive 5 and 6.

## Complexity

Time: O(L)

Space: O(n + depth)

## Edge Cases

- A function that starts and ends with no children: duration is end-start+1.
- Sequential functions (one fully ends before the next starts): prev_time after end is t+1, which equals the next start, so the parent (none) is not credited a gap.
- Recursive calls with the same id on the stack twice.
- A child that occupies the entire remaining window of its parent.
- n functions where some ids never appear: those stay 0.

## Common Mistakes

- Using t - prev_time for both start and end, dropping the inclusive end unit.
- Setting prev_time = t after an end, which double-counts timestamp t for the parent.
- Storing timestamps on the stack instead of ids, then losing which function to charge.
- Assuming ids on the stack are unique and using a set.
- Parsing 'id:start:t' by splitting on ':' and forgetting that kind is the middle token.
- Adding n as the length of logs instead of the number of function ids.

## Interview Takeaway

Charge the stack top on every event: start credits [prev, t) to the parent; end credits [prev, t] to the child and resumes at t+1.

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
