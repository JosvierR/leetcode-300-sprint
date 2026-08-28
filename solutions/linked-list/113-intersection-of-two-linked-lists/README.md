# 113. Intersection of Two Linked Lists

LeetCode: https://leetcode.com/problems/intersection-of-two-linked-lists/

Difficulty: Easy

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Two singly linked lists may share a suffix (the same node objects from some point to the tail). Return the first shared node, or None if they never join. Values may repeat; identity of nodes is what matters, not val.

## Pattern Recognition

Two pointers that switch heads when they fall off their list. After at most two passes, both have walked len(A)+len(B) steps and are aligned on the intersection, or both are None. No length precomputation, no set.

## Brute Force Approach

Put every node of A in a hash set of ids, then walk B until a node is in the set. O(n+m) time and O(n) space. Measuring both lengths, advancing the longer list by the difference, then walking together is the O(1)-space two-pass classic. The switch-head trick is that idea with the difference encoded in the extra walk.

### Complexity

Time: O(n+m)

Space: O(n)

## Optimal Approach

pointer_a, pointer_b start at the two heads. While they are not the same object, each steps to next, or to the other list's head when it is None. When they are equal, return that reference (possibly None). Use `is not`, never val equality. Do not splice the lists together.

## Why It Works

Let a, b be the unique prefixes and c the shared suffix. Pointer A walks a+c then b; pointer B walks b+c then a. Both reach the first shared node after a+b+c steps. If c is empty they both hit None at the same time after a+b steps. Switching to the other head (not wrapping the same list) is what equalizes the remaining distance.

## Walkthrough

A: 4 -> 1 -> 8 -> 7, B: 5 -> 6 -> 1 -> 8 -> 7, sharing the node 8. Unique prefixes length 2 and 3. After pointer_a finishes A it continues on B; pointer_b finishes B and continues on A. They meet at 8. Disjoint lists: both become None together and the loop stops with a None return.

## Complexity

Time: O(n+m)

Space: O(1)

## Edge Cases

- No intersection: both pointers become None.
- Intersection at the head of one list (that head is a node on the other list).
- One list is a suffix of the other.
- Either head is None.

## Common Mistakes

- Comparing vals, which false-positives on duplicate numbers in disjoint lists.
- Writing `pointer_a = pointer_a.next if pointer_a.next else headB`, which never uses the None state and skips the alignment.
- Connecting tail of A to B, which mutates input and can create a cycle if they already intersect.

## Interview Takeaway

Intersection is identity, not value; two pointers that swap lists cancel the prefix-length gap.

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
