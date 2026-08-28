# 111. Middle of the Linked List

LeetCode: https://leetcode.com/problems/middle-of-the-linked-list/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Return the middle node of a nonempty singly linked list. If the length is even, return the second of the two middle nodes (the start of the back half).

## Pattern Recognition

Same slow/fast pairing as cycle detection, but the goal is position, not a meeting. Fast jumping two nodes for each slow step lands slow on the middle when fast can no longer move. Starting both at head yields the second middle on even length.

## Brute Force Approach

Count n in one pass, then walk n//2 steps from the head (integer division gives the second middle when n is even). Two passes, still O(1) space. Slow/fast is the one-pass form.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

slow = fast = head. While fast is not None and fast.next is not None, slow = slow.next and fast = fast.next.next. Return slow. Empty head is not given; if it were, returning head is correct. No dummy needed.

## Why It Works

Let n be the length. After k double-steps fast has taken 2k node hops. The loop stops when 2k >= n (fast is None) or 2k+1 >= n (fast.next is None). Then k = n//2, so slow has moved n//2 steps from the head — exactly the second middle when n is even (0-based index n//2).

## Walkthrough

1 -> 2 -> 3 -> 4 -> 5. Steps: slow2/fast3, slow3/fast5, then fast.next is None. Return 3. Even list 1 -> 2 -> 3 -> 4: slow2/fast3, slow3/fast None. Return 3, the second middle.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Single node: loop never runs, return head.
- Two nodes: one iteration, return the second node.
- Even vs odd length: this exact loop condition selects the second middle when even.

## Common Mistakes

- Starting fast at head.next to get the first middle on even length — that is a different problem (for example the split in merge sort).
- Using while fast.next and fast.next.next, which returns the first middle on even length.
- Returning slow.next by accident on odd lists.

## Interview Takeaway

slow/fast from the same start returns the second middle when length is even.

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
