# 107. Linked List Cycle

LeetCode: https://leetcode.com/problems/linked-list-cycle/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Return whether a singly linked list contains a cycle — some node whose next chain can reach itself again. You do not need the cycle's start, only a yes/no. The list may be empty.

## Pattern Recognition

Floyd's tortoise and hare: two pointers on the same list, one moving one step and the other two. If there is a cycle they must meet; if the fast pointer hits None there is no cycle. Identity comparison (`is`), not value comparison.

## Brute Force Approach

Walk the list with a set of seen node identities. If you try to insert a node already in the set, there is a cycle. O(n) extra memory. Floyd's algorithm answers the same question in constant space.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

slow and fast both start at head. While fast and fast.next exist, advance slow by one and fast by two, then check whether they refer to the same object. Meeting means a cycle. If fast cannot take a double step, the list is acyclic. Do not move before the first check on the initial head-equals-head; that would false-positive on every nonempty list. The check belongs after the advances.

## Why It Works

On an acyclic list, fast reaches the end. On a cyclic list, once both are inside the loop of length C, the gap between them changes by one each iteration modulo C, so it becomes 0 in at most C steps. Starting together is fine because you only compare after they have moved. Object identity is required because two different nodes can share a val.

## Walkthrough

List 3 -> 8 -> 1 -> 8 (cycle back to the second node). Iteration 1: slow=8, fast=1. Iteration 2: slow=1, fast=8. Iteration 3: slow=8, fast=8. They meet, return True. Acyclic 3 -> 8 -> 1: fast becomes None after the second double-step, return False.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Hash set of node ids. Simpler to write, linear space. Floyd is the expected constant-space answer.

## Edge Cases

- Empty list or single node with next None: False.
- Single node pointing to itself: True after one iteration.
- Cycle that does not include the head (tail links to a middle node).

## Common Mistakes

- Comparing slow.val == fast.val instead of identity.
- Checking slow is fast before moving, which is always true at the start.
- Advancing fast with fast.next without guarding fast itself.

## Interview Takeaway

Cycle detection is two speeds and an identity check after each move.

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
