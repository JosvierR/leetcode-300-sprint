# 114. Swap Nodes in Pairs

LeetCode: https://leetcode.com/problems/swap-nodes-in-pairs/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Swap every two adjacent nodes in a linked list, by relinking nodes rather than copying values. A leftover last node when the length is odd stays in place. Return the new head.

## Pattern Recognition

Dummy plus a prev pointer sitting before each pair. Relink prev -> second -> first -> rest, then move prev to first (the new tail of the pair) for the next iteration. This is the k=2 case of reverse-in-k-group.

## Brute Force Approach

Store nodes in an array and swap index 0 with 1, 2 with 3, then rebuild next pointers. Extra space. Value-swapping (`first.val, second.val = second.val, first.val`) cheats the 'swap nodes' requirement if the interviewer forbids it.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

dummy.next = head, prev = dummy. While a pair exists: first = prev.next, second = first.next. Then first.next = second.next, second.next = first, prev.next = second, prev = first. The leftover odd node is naturally left attached. Return dummy.next so a swap of the first pair still returns the correct head.

## Why It Works

Three pointer writes invert a pair without a temporary list: the original first must point at what followed the pair, the original second must point at first, and the node before the pair must point at second. After the swap, first is the last node of the pair, so it is the prev for the next pair. Dummy makes the first pair identical to later ones.

## Walkthrough

1 -> 2 -> 3 -> 4. First pair: prev=dummy, first=1, second=2. Relink to dummy -> 2 -> 1 -> 3 -> 4, prev moves to 1. Second pair: first=3, second=4. Relink to dummy -> 2 -> 1 -> 4 -> 3. Odd leftover example 1 -> 2 -> 3 ends as 2 -> 1 -> 3 because the loop stops when prev.next.next is missing.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Recursion: swap the first pair and set first.next = swapPairs(rest). O(n) stack.

## Edge Cases

- Empty list or single node: return head unchanged.
- Exactly two nodes: dummy makes the new head the original second.
- Odd length: last node stays.

## Common Mistakes

- Moving prev to second after the swap; second is now the front, so the next search skips a node or cycles.
- Swapping values when asked to swap nodes.
- Losing second.next before first.next is reassigned.

## Interview Takeaway

Pairs swap with a dummy and three rewires; prev then sits on the original first, now the pair's tail.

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
