# 062. Min Stack

LeetCode: https://leetcode.com/problems/min-stack/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Design a stack that supports the usual push, pop, and top, plus retrieving the minimum value among current elements, all in constant time. Values can repeat, and the minimum can change when the current min is popped.

## Pattern Recognition

Each element needs to know the minimum of the prefix of the stack that includes itself. Storing that running min beside the value turns getMin into a peek.

## Brute Force Approach

Keep a plain stack. For getMin, scan every element. That is O(n) per query, which fails the constant-time requirement.

### Complexity

Time: O(n) per getMin

Space: O(n)

## Optimal Approach

Store pairs (value, min_of_stack_after_this_push). On push, the new min is min(val, previous pair's min), or val if the stack is empty. pop, top, and getMin all read or discard the last pair.

## Why It Works

The minimum of a stack is determined only by the values still present. After a push, the new minimum is a function of the previous minimum and the new value. After a pop, the previous pair already recorded the minimum of the remaining prefix, so we never recompute.

## Walkthrough

push(4) -> stack [(4, 4)]
push(2) -> min(2, 4) = 2, stack [(4, 4), (2, 2)]
push(3) -> min(3, 2) = 2, stack [(4, 4), (2, 2), (3, 2)]
getMin() -> 2
pop()    -> remove (3, 2); getMin still 2
pop()    -> remove (2, 2); getMin now 4 from (4, 4)

The min rides along with each snapshot of the stack, so popping restores the previous min automatically.

## Complexity

Time: O(1) per operation

Space: O(n)

## Alternative Approaches

A second stack that only pushes when the new value is <= the current min (and pops when the popped value equals that min) uses less extra space in the best case, but pairs are simpler to get right with duplicates.

## Edge Cases

- The first push is the min by definition.
- Duplicate mins: popping one copy must leave the other.
- Negative values; min is not always a small positive.
- top and getMin after a sequence of pops that change the min.

## Common Mistakes

- Keeping a single min variable and not restoring the previous min on pop.
- Using a heap for getMin, which makes pop no longer O(1) unless you also delete by value.
- Returning the pair instead of splitting value and min in top vs getMin.

## Interview Takeaway

Pair each value with the min of the stack at that depth so getMin is a peek, not a scan.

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
