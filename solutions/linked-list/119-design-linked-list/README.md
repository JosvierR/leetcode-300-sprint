# 119. Design Linked List

LeetCode: https://leetcode.com/problems/design-linked-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Implement a 0-indexed linked list with get, addAtHead, addAtTail, addAtIndex, and deleteAtIndex. get returns the value at index or -1 if the index is out of range. addAtIndex inserts before the current indexth node, or appends when index equals the length, and no-ops when index is past the length. deleteAtIndex no-ops on an invalid index.

## Pattern Recognition

Doubly linked list with sentinel head and tail plus an explicit size. Sentinels make empty-list insert and delete-at-ends the same pointer rewiring as the middle. Walk from the nearer end when locating an index. Size is the source of truth for bounds checks.

## Brute Force Approach

Back the structure with a Python list: get, insert, and pop are straightforward but insert/delete at head are O(n). That misses the point of the exercise, which is to practice pointer updates and invalid-index handling.

### Complexity

Time: O(n) per mutating index op

Space: O(n)

## Optimal Approach

Dummy head <-> dummy tail, size 0. _node_at(i) walks from head.next if i is in the front half, else from tail.prev. get: bounds [0, size), return val. addAtIndex: reject index < 0 or index > size; successor is tail when index == size else the current indexth node; splice a new node between successor.prev and successor; size += 1. deleteAtIndex: reject index < 0 or index >= size; unlink that node via its neighbors; size -= 1. addAtHead/Tail delegate to addAtIndex(0) and addAtIndex(size).

## Why It Works

Sentinels guarantee every real node has both neighbors, so splice/unlink is four assignments with no None branches. Storing size avoids counting on every call and makes 'append when index == length' a cheap comparison. Walking from the closer end is optional micro-optimization; correctness only needs a consistent 0-based walk. Invalid indices must not mutate size or pointers.

## Walkthrough

Start empty. addAtHead(7): sentinels sandwich 7, size=1. addAtTail(9): 7 <-> 9, size=2. addAtIndex(1, 8): insert before 9, list 7 <-> 8 <-> 9. get(1) is 8. deleteAtIndex(0) unlinks 7, list 8 <-> 9. get(0) is 8. addAtIndex(3, 1) is a no-op (index > size). deleteAtIndex(2) is a no-op. get(-1) and get(2) return -1.

## Complexity

Time: O(n) per index walk, O(1) splice

Space: O(n)

## Alternative Approaches

Singly linked with a dummy head is enough if you always stop on the predecessor. Tail pointer makes addAtTail O(1) but deleteAtTail is still O(n) without a prev link.

## Edge Cases

- get/delete on an empty list: -1 / no-op.
- addAtIndex(0, val) on empty: becomes the sole node.
- addAtIndex(size, val): append (including size 0).
- addAtIndex(size+1, val) and negative index: no-op.
- deleteAtIndex(size-1): remove tail without touching sentinels incorrectly.
- deleteAtIndex(0): remove head; sentinels still linked through the new first node or to each other.

## Common Mistakes

- Using size as a walk bound but forgetting to update it, so later get hits a sentinel or None.
- Treating index == size as invalid for add (it must append).
- Deleting by walking size steps onto the tail sentinel.
- Singly linked deleteAtIndex without a predecessor pointer, which cannot unlink the target.
- Returning the sentinel's dummy val (0) on a bad get instead of -1.

## Interview Takeaway

A designed list is sentinels + size + strict index checks; splice between predecessor and successor.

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
