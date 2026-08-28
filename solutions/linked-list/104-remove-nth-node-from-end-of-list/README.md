# 104. Remove Nth Node From End of List

LeetCode: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Delete the node that sits n positions from the end of a singly linked list (n is at least 1 and at most the length). Return the new head, which may change if you delete the original first node.

## Pattern Recognition

Dummy node plus two pointers with a fixed gap of n+1. After fast walks off the end, slow sits on the predecessor of the victim, so deletion is one next-pointer assignment. The dummy makes deleting the head the same as deleting any other node.

## Brute Force Approach

Count the length in one pass, then walk length-n steps from the head (or from a dummy) and unlink. Two passes, still linear, but the gap trick is the one-pass version interviews prefer once you already know the length-count solution.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Hang a dummy in front of head. Advance fast n+1 steps from dummy so the gap between fast and slow is n+1 nodes. Then walk both until fast is None. Slow is now immediately before the nth-from-end node. Set slow.next = slow.next.next. Return dummy.next. Constraints guarantee n is valid, so fast never falls off during the initial gap setup.

## Why It Works

If the list has L nodes, the node to delete is at 1-based index L-n+1, so its predecessor is at L-n. Starting slow at dummy (index 0 in a 1-based dummy numbering) and keeping fast n+1 ahead means when fast has taken L+1 steps and is None, slow has taken L-n steps and sits on the predecessor. Dummy is required so that predecessor exists even when n equals L.

## Walkthrough

Remove n=2 from 6 -> 1 -> 4 -> 8. Dummy -> 6 -> 1 -> 4 -> 8. Fast jumps n+1=3 steps onto 4. Then both walk: fast=8/slow=6, fast=None/slow=1. Unlink 1.next (the node 4). Result: 6 -> 1 -> 8. If n=4, fast's gap walk lands on 8; the second loop does not run; slow stays on dummy and dummy.next skips 6, deleting the head.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- n equals the length: delete the head via dummy.
- n is 1: delete the tail; slow ends on the second-to-last real node.
- Single node with n=1: dummy.next becomes None.

## Common Mistakes

- Gapping by n instead of n+1, so slow lands on the victim instead of its predecessor and you cannot unlink it cleanly.
- Omitting the dummy, then special-casing head deletion.
- Assuming n is 1-based from the tail but walking off the list when n is invalid (the problem guarantees it is valid).

## Interview Takeaway

To delete from the end in one pass, park a predecessor pointer n+1 behind a leader, using a dummy so the head is not special.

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
