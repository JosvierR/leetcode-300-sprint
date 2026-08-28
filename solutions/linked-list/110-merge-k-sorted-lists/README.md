# 110. Merge k Sorted Lists

LeetCode: https://leetcode.com/problems/merge-k-sorted-lists/

Difficulty: Hard

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Merge k already-sorted linked lists into one sorted list. Some entries in the input array may be None. Reuse existing nodes. k can be large, so repeatedly scanning all k heads would be too slow.

## Pattern Recognition

Min-heap of the current head of each list. Each popped node is appended to the result, and if it has a successor that successor is pushed. Store (val, unique_id, node) so Python never compares ListNode objects when values tie.

## Brute Force Approach

Merge lists one by one with the linear two-list merge. Cost is O(k n) if each merge walks a growing result: first merge 2n, then 3n, ... Pairwise divide-and-conquer merge is already O(n log k) and a strong alternative; a full sort of all values is O(n log n) extra memory.

### Complexity

Time: O(k n)

Space: O(1)

## Optimal Approach

Push every nonempty list head as (val, unique, node) onto a heap, bumping unique each push. Dummy/tail for the output. Pop the smallest, attach it, and if node.next exists push (node.next.val, unique, node.next). The heap never holds more than k nodes. unique is a monotonic int so tied values compare ids, not nodes.

## Why It Works

At every moment the next global minimum must be one of the k current heads. A heap extracts that minimum in O(log k). The unique id is required because heapq tuple-compares left to right and ListNode does not define <. Reusing list indices as the id also works while each list contributes at most one heap entry; a global counter also works if you push successors with a fresh id.

## Walkthrough

Lists: 1 -> 4, 2 -> 3, 0 -> 5. Heap starts with (1,a), (2,b), (0,c). Pop 0, push 5. Pop 1, push 4. Pop 2, push 3. Then 3, 4, 5. Result 0 -> 1 -> 2 -> 3 -> 4 -> 5. Empty input or all-None lists leave the heap empty and return dummy.next which is None.

## Complexity

Time: O(n log k)

Space: O(k)

## Alternative Approaches

Divide and conquer: merge lists[i] with lists[j] in pairs until one list remains. Same O(n log k) time, O(log k) recursion (or iterative pairing) and no heap. Mention both.

## Edge Cases

- lists is empty or every head is None.
- k = 1: the heap just replays that one list.
- A list is a single node; after popping it nothing is pushed back.
- Equal values across lists: unique ids keep the heap comparison total.

## Common Mistakes

- Pushing (val, node) so heapq tries to order nodes and raises TypeError.
- Pushing all nodes up front, which still works but uses O(n) heap space instead of O(k).
- Forgetting to skip None heads at the start.

## Interview Takeaway

k-way merge is a size-k min-heap of list heads; tie-break with an id so nodes are never compared.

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
