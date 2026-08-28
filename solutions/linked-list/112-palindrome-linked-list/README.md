# 112. Palindrome Linked List

LeetCode: https://leetcode.com/problems/palindrome-linked-list/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Decide whether a linked list of values reads the same forward and backward. Typical follow-up: do it in O(n) time and O(1) extra memory, which means you may reverse part of the list in place.

## Pattern Recognition

Find the start of the second half (slow stops on the first-half tail), reverse that half, then compare values pairwise from the two heads. Odd length leaves a middle node that is skipped automatically because the reversed half is shorter.

## Brute Force Approach

Copy every value into an array and check palindrome with two indices. O(n) extra space, trivial logic. The in-place reverse is what interviews ask after you mention the array.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Slow/fast with while fast.next and fast.next.next so slow is the last node of the front half. Reverse slow.next iteratively. Compare head vs the reversed head until the reversed half is exhausted. Optional (not required): reverse the second half again to restore the list. Mismatch on any pair is False; finishing the loop is True.

## Why It Works

A palindrome's second half is the reverse of its first half (ignoring a middle node). Reversing the back half makes that comparison a forward walk. Stopping fast one step earlier than the 'second middle' finder keeps the first half at least as long as the second, so the compare loop is driven by the reversed side and never reads past the middle.

## Walkthrough

1 -> 8 -> 8 -> 1. Slow stops on the first 8. Reverse 8 -> 1 into 1 -> 8. Compare 1 vs 1, then 8 vs 8. True. Odd list 1 -> 4 -> 1: slow on 4, reverse 1, compare 1 vs 1, right ends, middle 4 is never compared. True. 1 -> 4 -> 2: compare 1 vs 2, False.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Length 0 or 1: True without reversing.
- Length 2: equal values True, otherwise False.
- Entire list equal values: True.
- Mismatch only at the center pair on even length.

## Common Mistakes

- Using the second-middle split so the first half is shorter and the compare loop needs extra guards.
- Comparing nodes with `is` instead of vals.
- Forgetting that reversing mutates the input; mention restoration if the interviewer cares.

## Interview Takeaway

Palindrome list: reverse the back half and compare; O(1) space besides the nodes themselves.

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
