# 116. Sort List

LeetCode: https://leetcode.com/problems/sort-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Sort a singly linked list into nondecreasing order and return the new head. Aim for O(n log n) time. Interviewers often accept O(log n) recursion depth from top-down merge sort; bottom-up merge sort is the strict O(1)-extra variant.

## Pattern Recognition

Merge sort on lists: split at the middle (slow starts at head, fast at head.next so the cut is balanced), recursively sort each half, then merge two sorted lists with a dummy. Cutting slow.next before the recursive calls is mandatory so the halves are independent.

## Brute Force Approach

Copy values to an array, sort, write them back. O(n) extra memory and you are sorting values, not nodes. Insertion sort on the list is O(n^2) and rarely asked except as a contrast.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Base case: 0 or 1 node. Split: slow = head, fast = head.next, then the usual double step; mid = slow.next; slow.next = None. Recurse on head and mid. Merge like mergeTwoLists (dummy, take the smaller head each time, splice leftover). Top-down uses O(log n) stack; mention bottom-up (iterating merge width 1, 2, 4, ...) if they insist on O(1) extra.

## Why It Works

Merge sort's divide-and-conquer is pointer-friendly: splitting is a middle find, combining is the already-known two-list merge, and neither step needs random access. Starting fast one node ahead makes even-length lists split in half rather than n-1 vs 1, which keeps depth logarithmic. Stability follows from <= in the merge.

## Walkthrough

4 -> 1 -> 3 -> 2. Split after slow on 1, halves 4 -> 1 and 3 -> 2. Left splits into 4 and 1, merges to 1 -> 4. Right merges to 2 -> 3. Final merge: 1 -> 2 -> 3 -> 4. Single node and empty lists return immediately.

## Complexity

Time: O(n log n)

Space: O(log n)

## Alternative Approaches

Bottom-up merge sort with a dummy and increasing run width is O(n log n) time and O(1) extra memory besides a few pointers. Quicksort is a poor fit without tail pointers and random access.

## Edge Cases

- Empty or one node.
- Already sorted or reverse sorted.
- Duplicate values; <= keeps them stable.
- Even vs odd length splits (fast starts at head.next).

## Common Mistakes

- Forgetting to null slow.next, so the left half still reaches the right and recursion never bottoms out.
- Using the second-middle split (both pointers at head with while fast and fast.next) which unbalances even lists.
- Merging by creating new nodes instead of relinking, which blows the space budget.

## Interview Takeaway

List sort is merge sort: balanced split, recurse, dummy-merge; cut the middle link.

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
