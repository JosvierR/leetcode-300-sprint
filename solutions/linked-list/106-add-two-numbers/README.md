# 106. Add Two Numbers

LeetCode: https://leetcode.com/problems/add-two-numbers/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Two numbers are stored digit-by-digit in reverse (least significant digit at the head). Add them and return the sum in the same reversed-digit list form. Digits are 0-9; the lists may have different lengths; a final carry can create an extra node.

## Pattern Recognition

Schoolbook addition on linked lists: one pass, a running carry, and a dummy tail for the result. Continue while either input or the carry remains so a trailing 1 is not dropped.

## Brute Force Approach

Convert each list to an integer (or a string), add, then emit a new reversed list. Hidden overflow if you use fixed-width ints in other languages, and you walk the data three times. The digit-wise loop is simpler and portable.

### Complexity

Time: O(n+m)

Space: O(n+m)

## Optimal Approach

Dummy + tail, carry starts at 0. Each step: total = carry plus l1.val if l1 else 0 plus l2.val if l2 else 0. Emit total % 10, set carry = total // 10, advance whichever inputs were used. Loop until both lists are exhausted and carry is 0. Return dummy.next. Never mutate the inputs.

## Why It Works

Because digits are already least-significant-first, addition aligns naturally from the heads. The carry is at most 1 + 9 + 9 = 19, so a single digit plus a 0/1 carry always represents the next place. The loop condition includes carry so a sum like 5 + 5 produces 0 -> 1 rather than a lone 0.

## Walkthrough

Add 5 -> 6 (65) and 7 -> 4 -> 9 (947). Step: 5+7+0=12, emit 2, carry 1. Step: 6+4+1=11, emit 1, carry 1. Step: 0+9+1=10, emit 0, carry 1. Step: carry 1, emit 1. Result 2 -> 1 -> 0 -> 1, which is 1012.

## Complexity

Time: O(max(n, m))

Space: O(max(n, m))

## Edge Cases

- Different lengths: treat a missing digit as 0.
- Final carry after both lists end (5 + 5, or 9 -> 9 + 1).
- One list empty: the result is the other list plus possible carry (though LeetCode usually gives at least one node each).
- Leading zeros in the numeric sense are just high-order digits at the tail; do not strip them except the dummy.

## Common Mistakes

- Stopping when both lists end even if carry is still 1.
- Mutating l1 in place and returning it, which fails when l2 is longer or a new carry node is needed.
- Using total / 10 in Python 3 (float) instead of //.

## Interview Takeaway

List addition is digit + digit + carry, looped until inputs and carry are gone.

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
