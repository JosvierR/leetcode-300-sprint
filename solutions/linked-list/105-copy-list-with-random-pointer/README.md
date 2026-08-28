# 105. Copy List with Random Pointer

LeetCode: https://leetcode.com/problems/copy-list-with-random-pointer/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Deep-copy a list where each node has a next pointer and a random pointer that may land on any node or None. The clone must be a new graph of nodes with the same val, next shape, and random shape, sharing no objects with the original.

## Pattern Recognition

Interleave each copy immediately after its original (A -> A' -> B -> B'), wire randoms using the identity A'.random = A.random.next, then unweave the two lists. A hashmap original->copy is the extra-space alternative; interleaving keeps extra memory to the new nodes themselves.

## Brute Force Approach

First pass: create every copy and store original -> copy in a dictionary. Second pass: for each original, set copy.next = map[original.next] and copy.random = map[original.random]. Clear and O(n) extra space besides the output. Perfectly acceptable; the interleave method is the O(1)-extra-space follow-up.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Pass 1: for each original node, insert a clone with the same val right after it. Pass 2: if original.random exists, original.next.random = original.random.next (the clone sitting beside the random target). Pass 3: walk originals, peel off each clone onto a dummy-headed result list, and restore original.next to skip the clone. After pass 3 both lists are independent.

## Why It Works

Inserting the clone next to its source turns 'the clone of X' into the constant-time expression X.next while the lists are still woven. Random wiring then does not need a map. Unweaving must restore originals first (`current.next = copy.next`) before advancing, and attaching copies through a separate tail so copy.next becomes the next clone on the following iteration.

## Walkthrough

Original: A(7) -> B(13), with A.random=B and B.random=A. After interleave: A -> A' -> B -> B'. Random pass: A'.random = B' and B'.random = A'. Unweave restores A -> B and yields A' -> B' with the same randoms. Empty input returns None before any allocation.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Hash map original -> copy in two passes. Same time, O(n) extra space, fewer pointer-mutation bugs. Lead with the map if you want a clean first solution, then mention weaving.

## Edge Cases

- Empty list.
- Single node whose random is itself: after interleave, node.next.random = node.next.
- Random pointers that are None must stay None; skip the assignment.
- Random can skip ahead or point backward; the weave still finds the clone as target.next.

## Common Mistakes

- Forgetting to restore original.next, mutating the caller's list.
- Setting copy.random = original.random (aliasing the old node) instead of original.random.next.
- Advancing current by one during the random pass instead of two, which lands on a clone and reads the wrong random.

## Interview Takeaway

Weave clones beside originals so 'the copy of X' is X.next, wire randoms, then split.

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
