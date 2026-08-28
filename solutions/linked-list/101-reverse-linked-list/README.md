# 101. Reverse Linked List

LeetCode: https://leetcode.com/problems/reverse-linked-list/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Given the head of a singly linked list, reverse every next pointer so the original tail becomes the new head and the original head points at None. Return the new head. The list may be empty or a single node.

## Pattern Recognition

In-place pointer reversal. Hold three references — previous, current, and the saved successor — so you can flip one node's next without losing the remainder of the chain. This is the building block for reorder, palindrome, k-group reverse, and several other list problems.

## Brute Force Approach

Walk the list once, push every node onto a stack or collect values in an array, then rewrite next pointers (or rebuild nodes) in reverse order. Correct, but it uses linear extra memory and hides the pointer-rewiring skill an interviewer wants to see.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Start with prev = None and current = head. While current is not None: snapshot nxt = current.next, point current.next at prev, then slide prev to current and current to nxt. When current falls off the end, prev sits on the new head. No dummy node is required because the empty-list and single-node cases fall out of the loop naturally.

## Why It Works

Each iteration permanently plants the current node behind the already-reversed prefix. The snapshot of nxt is the only thing that keeps the unreversed suffix reachable. When the loop ends, every node except the new head has been pointed at by a later node, and the original head's next is None.

## Walkthrough

Reverse 7 -> 9 -> 2. Start prev=None, current=7. Snapshot nxt=9, set 7.next=None, then prev=7, current=9. Snapshot nxt=2, set 9.next=7, then prev=9, current=2. Snapshot nxt=None, set 2.next=9, then prev=2, current=None. Return 2. The chain is 2 -> 9 -> 7.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

A recursive reverse (`head.next.next = head; head.next = None`) is elegant but uses O(n) stack space. Mention it; implement the iterative version in an interview unless asked otherwise.

## Edge Cases

- Empty list: return None immediately.
- Single node: the loop runs once and that node points at None.
- Two nodes: the classic swap; original head becomes the tail.

## Common Mistakes

- Forgetting to save current.next before rewiring, which orphans the rest of the list.
- Returning current (always None) instead of prev.
- Using a recursive reverse without noting the O(n) call-stack cost.

## Interview Takeaway

Reverse a list with three pointers: save next, flip current, then advance prev and current.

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
