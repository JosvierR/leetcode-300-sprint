# 108. Find the Duplicate Number

LeetCode: https://leetcode.com/problems/find-the-duplicate-number/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

You have an array of n+1 integers whose values all lie in 1..n. Exactly one value is repeated (it may appear more than twice). Find that repeated value without modifying the array and using only constant extra memory.

## Pattern Recognition

Treat the array as a functional graph: from index i there is an edge to nums[i]. Because values are in 1..n, index 0 has no incoming edge, and the duplicate value is the unique node with two incoming edges — the entrance of a cycle. Floyd's cycle-finding on this graph yields that entrance.

## Brute Force Approach

Sort a copy and scan for a run of equal neighbors, or put values in a set until an insert fails. Both violate the spirit of the constraints (linear extra space, or extra memory plus not in-place). Binary search on the value range ('how many nums <= mid') is a valid O(n log n) / O(1) alternative that does not use the cycle view.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Phase 1: slow = nums[slow], fast = nums[nums[fast]] from nums[0] until they equal; they meet inside the cycle. Phase 2: reset slow to nums[0] and walk both one step at a time until they equal; that value is the duplicate. Use a do-while-style loop (always move before comparing) so the start does not count as a meeting.

## Why It Works

Pigeonhole: n+1 entries, n possible values, at least one duplicate. In the next-index graph, the duplicate D is the only index pointed at twice, so a cycle starts at D. Floyd's second phase is the standard 'meeting point to cycle entrance' argument: distance from start to entrance equals distance from the first meeting point to the entrance around the cycle. Values, not indices, are what we return — and the entrance node is labeled with D.

## Walkthrough

nums = [2, 1, 3, 1] (n=3, duplicate 1). Graph: 0->2->3->1->1->... Cycle at 1. Phase 1: slow and fast start at 2; they walk until both sit on 1. Phase 2: slow resets to 2, fast stays at 1; next steps 2->3 and 1->1, then 3->1 and 1->1. They meet at 1, the duplicate.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Count how many values are <= mid in a binary search over [1, n]. O(n log n) time, O(1) space, no graph story. Bit marking or swapping into index positions mutates the array.

## Edge Cases

- Duplicate appears twice vs many times; Floyd still reports the cycle entrance.
- Duplicate is 1 or n, including nums like [1, 1].
- The cycle can be a self-loop (nums[d] == d) when the duplicate points at itself.

## Common Mistakes

- Starting Floyd at index 0 as the node rather than nums[0], mixing index space and value space inconsistently.
- Comparing before the first move, which always matches at the start.
- Sorting in place, which mutates the input against the usual interview constraint.

## Interview Takeaway

A duplicate in 1..n stored in n+1 slots is a linked-list cycle; Floyd's entrance is the answer.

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
