# 102. Merge Two Sorted Lists

LeetCode: https://leetcode.com/problems/merge-two-sorted-lists/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

You are given two lists that are already sorted in nondecreasing order. Splice their nodes into one sorted list and return its head. Reuse the existing nodes; do not allocate a fresh node per value.

## Pattern Recognition

Two-pointer merge with a dummy head. The dummy lets you append without a special case for the first node. After one list is exhausted, hang the leftover suffix on the tail in one assignment.

## Brute Force Approach

Copy every value into an array, sort, and rebuild a list. That ignores the given sorted order, costs O((n+m) log(n+m)), and allocates new nodes. Interviewers expect you to merge in linear time using the existing links.

### Complexity

Time: O((n+m) log(n+m))

Space: O(n+m)

## Optimal Approach

Create a dummy node and a tail pointer sitting on it. While both lists still have nodes, attach the smaller head to tail.next, advance that list, then move tail forward. When one list empties, set tail.next to whichever list remains. Return dummy.next. Tie-break with <= so equal values stay stable from list1.

## Why It Works

Because both inputs are sorted, the global next value is always the min of the two current heads. The dummy isolates the caller from whether the first chosen node came from list1 or list2. The final splice is valid because the leftover chain is already sorted and already greater than or equal to everything already merged.

## Walkthrough

Merge 2 -> 5 -> 8 and 3 -> 4 -> 9. Dummy tail picks 2, then 3, then 4, then 5, then 8. list1 is empty, so tail.next becomes 9. Result: 2 -> 3 -> 4 -> 5 -> 8 -> 9. After each pick, tail sits on the node just attached.

## Complexity

Time: O(n+m)

Space: O(1)

## Alternative Approaches

A recursive merge (`if list1.val <= list2.val: list1.next = merge(list1.next, list2); return list1`) is shorter but uses O(n+m) stack space.

## Edge Cases

- One list is None: the result is the other list (possibly also None).
- All values in one list are smaller than the other: one inner-loop phase then a single splice.
- Duplicate values across lists: <= keeps the merge deterministic.

## Common Mistakes

- Forgetting to advance tail after attaching a node, which overwrites the same next pointer.
- Allocating new nodes instead of relinking, which wastes time and memory.
- Returning dummy instead of dummy.next.

## Interview Takeaway

Dummy plus tail turns a merge into a loop that always attaches the smaller remaining head.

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
