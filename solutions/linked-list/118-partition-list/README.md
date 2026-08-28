# 118. Partition List

LeetCode: https://leetcode.com/problems/partition-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Stable-partition a list around a value x: every node with val < x comes before every node with val >= x, and relative order inside each group is unchanged. Nodes with val == x belong in the second group.

## Pattern Recognition

Two dummy lists (less-than, and greater-or-equal). One scan appends each node onto the matching tail. Join the less tail to the first greater node, and null the greater tail to avoid a cycle from old next pointers.

## Brute Force Approach

Collect values into two arrays, then rebuild nodes. Extra memory and new objects. Relinking the original nodes with two tails is the expected O(1)-extra solution.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

less_dummy/greater_dummy with tails less/greater. For each current, attach it to less if val < x else to greater, and advance that tail. After the scan: greater.next = None (critical), less.next = greater_dummy.next, return less_dummy.next. If nothing was less than x, less_dummy.next is None until you join, and the result is just the greater chain. If nothing was >= x, you join None and the less chain is the full result.

## Why It Works

Stability is automatic if you append in encounter order onto two queues. The two-dummy pattern avoids a special case for the first node of each bucket. greater.next = None is required because the last greater node may still point into a node that was later moved onto the less list, which would cycle or reorder. less.next overwrite is always safe because that tail should now point at the greater head rather than its old successor.

## Walkthrough

1 -> 4 -> 3 -> 2 -> 5 -> 2, x=3. Less collects 1,2,2. Greater collects 4,3,5. Null 5.next. Join 2 -> 4. Result 1 -> 2 -> 2 -> 4 -> 3 -> 5. Equals (3) stayed in the greater bucket, and 4 remained before 3.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- All nodes < x or all >= x.
- x smaller or larger than every value.
- Duplicates of x sit in the >= bucket.
- Empty list returns None.
- Single node: ends up on one dummy list; joining still works.

## Common Mistakes

- Forgetting greater.next = None, creating a cycle.
- Using <= for the less bucket, which pulls equals to the front against the usual spec.
- Returning greater_dummy.next when the less list is nonempty, dropping the small prefix.

## Interview Takeaway

Stable list partition is two dummy chains plus a mandatory null on the greater tail.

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
