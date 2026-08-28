# 120. Remove Duplicates from Sorted List II

LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

The list is sorted. Delete every value that appears more than once, so only values that occurred exactly once remain. If a value is duplicated, none of its nodes stay — unlike the easier 'keep one copy' variant. Return the new head.

## Pattern Recognition

Dummy predecessor plus a scan that, on seeing a duplicate run, advances past the entire run and hooks prev.next to the first node after it. prev only moves onto a node that has been proven unique (its next is different or None). Sorted order guarantees duplicates are adjacent.

## Brute Force Approach

Count frequencies in a map, then build a new list of values whose count is 1. Extra memory and new nodes. Because the list is sorted you never need a map: adjacency is enough.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

dummy.next = head, prev = dummy, current = head. While current: if current.next exists and shares current.val, remember duplicate_val and walk current until it is None or a different val, then prev.next = current (do not move prev; the new current might itself start another duplicate run). Else the node is unique: prev = current, current = current.next. Return dummy.next. Dummy covers deleting a duplicate prefix, including the original head.

## Why It Works

In a sorted list a duplicate group is a maximal consecutive equal run. Skipping the whole run implements 'keep zero copies.' prev must remain the last confirmed-unique node (or dummy) so several consecutive duplicate groups can be dropped in a row. Moving prev onto a duplicate, then unlinking, would leave one copy — that is the other problem (LC 83).

## Walkthrough

1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5. Unique 1, prev=1; unique 2, prev=2; 3==3, skip all 3s, prev.next=4; 4==4, skip all 4s, prev.next=5; unique 5. Result 1 -> 2 -> 5. All-duplicates 7 -> 7 -> 7: prev stays dummy, current becomes None, dummy.next is None. Prefix duplicates 1 -> 1 -> 2: dummy.next becomes 2.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Empty list.
- No duplicates: the list is unchanged; prev walks every node.
- Entire list is one duplicate value: return None.
- Duplicates at head, middle, and tail, including adjacent groups like 1,1,2,2.
- A unique node sitting between two duplicate groups.

## Common Mistakes

- Leaving one node from a duplicate group (solving 'sorted list I' by accident).
- Advancing prev after skipping a run, which can park prev on a node that is the start of the next duplicate group.
- Omitting dummy, then struggling when the head's value is duplicated.
- Comparing only current.val == current.next.val once and deleting a single node, which fails for triples (1,1,1).

## Interview Takeaway

Sorted-list unique-only: dummy predecessor, skip entire equal runs, and do not advance prev onto a run.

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
