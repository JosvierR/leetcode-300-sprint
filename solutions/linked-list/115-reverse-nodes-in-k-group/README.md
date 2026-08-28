# 115. Reverse Nodes in k Group

LeetCode: https://leetcode.com/problems/reverse-nodes-in-k-group/

Difficulty: Hard

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Reverse the list in contiguous groups of exactly k nodes. If a trailing run has fewer than k nodes, leave that run in original order. Relink nodes; do not only swap values. k is at least 1.

## Pattern Recognition

Dummy-headed iteration: count k nodes from the node before the group; if you cannot, stop without reversing. Reverse that run by iterating until the node after the group (standard reverse with prev initialized to group_next). Then connect the previous group's tail to the new head (the old kth node) and slide the boundary to the new tail (the old group head).

## Brute Force Approach

Dump nodes into an array, reverse each complete slice of length k, relink. Extra O(n) space. The in-place version is the interview target and is the general form of swap-pairs.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

dummy -> head, group_prev = dummy. Loop: walk k steps from group_prev to find kth; if any step is None, return dummy.next (leftover stays). group_next = kth.next. Reverse the open interval [group_prev.next, group_next) with prev starting at group_next so the new tail already points at the leftover. After reverse, the node that group_prev.next still references is the new tail; kth is the new head. Set group_prev.next = kth and group_prev = new_tail.

## Why It Works

Reversing exactly k nodes is ordinary pointer reversal once you know the stop sentinel (group_next) and the predecessor of the group. Initializing prev to group_next — not None — is what attaches the reversed group to the unreversed suffix in the same pass. Not reversing a short tail is the only extra rule; it is implemented by bailing out when the k-count fails, before any mutation of that tail.

## Walkthrough

1 -> 2 -> 3 -> 4 -> 5, k=2. Dummy, group_prev=dummy. kth=2, group_next=3. Reverse 1,2 with prev=3: 2 -> 1 -> 3 -> 4 -> 5. new_tail=1, group_prev=1. Next kth=4, reverse 3,4: 2 -> 1 -> 4 -> 3 -> 5. Next k-count from 3 reaches None after one step; return. Leftover 5 is untouched. For k=3 the first group becomes 3 -> 2 -> 1 -> 4 -> 5 and 4 -> 5 stays.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Recurse: if fewer than k nodes remain, return head; otherwise reverse the first k and set the old head's next to reverseKGroup(rest, k). O(n/k) stack frames.

## Edge Cases

- k == 1: every group-count succeeds with no visible change (reverse of one node).
- k equals the length: the whole list reverses.
- n not divisible by k: last remainder stays in order.
- k greater than n: return the list unchanged.

## Common Mistakes

- Reversing the leftover short group.
- Setting prev = None when reversing a group, which detaches it from the suffix until a later fix-up (easy to forget).
- Advancing group_prev to kth (the new head) instead of the new tail, which then tries to reverse already-reversed nodes.
- Off-by-one when counting k from group_prev (must take k next-steps, not k-1).

## Interview Takeaway

k-group reverse: only reverse when k nodes exist; reverse toward the next group's start; dummy + group_prev stitches groups.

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
