# 117. Rotate List

LeetCode: https://leetcode.com/problems/rotate-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Rotate a list right by k places: the last k nodes move to the front, in the same order. k may be larger than the length. Empty, single-node, and k=0 lists stay the same.

## Pattern Recognition

Measure length, reduce k modulo n, close the list into a ring, then break the ring after n-k nodes so the new head is the old (n-k+1)th node. Closing then breaking avoids a second full scan to find the tail later.

## Brute Force Approach

For each of k steps, walk to the second-to-last node, move the tail to the front. O(k n) which is ugly when k is huge; always take k modulo n first even in a brute rotation.

### Complexity

Time: O(k n)

Space: O(1)

## Optimal Approach

If the list has 0/1 nodes or k is 0, return head. Count n while finding the real tail. k %= n; if k is 0 return head. Set tail.next = head (ring). Walk n-k-1 steps from head to land on the new tail (the node that will sit just before the rotated prefix). new_head = new_tail.next, new_tail.next = None, return new_head.

## Why It Works

Right rotate by k is the same as moving the split point n-k from the start: prefix of n-k nodes becomes the new suffix. A ring lets you treat that cut as 'open after this node' without stitching two sublists manually. k % n handles k=0 and k multiple of n, both of which must not close-and-break or you would drop a link incorrectly if you still broke.

## Walkthrough

1 -> 2 -> 3 -> 4 -> 5, k=12. n=5, k%=2. Ring 5->1. n-k=3, new_tail is 3, new_head is 4. Break 3.next. Result 4 -> 5 -> 1 -> 2 -> 3. For k=5 or k=0 after modulo, return the original head without forming a ring.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- k is 0 or a multiple of n: no rotation.
- k larger than n: reduce modulo n.
- Two nodes, k odd: they swap roles as head/tail.
- Empty list.

## Common Mistakes

- Forgetting k %= n, then walking off the list.
- Closing the ring even when k % n == 0 and then breaking in the wrong place.
- Walking n-k steps instead of n-k-1 from head, so new_tail is actually the new head and you null the wrong link.
- Leaving the ring closed (tail still points at head).

## Interview Takeaway

Rotate right by k: n, k%=n, make a ring, break after n-k nodes.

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
