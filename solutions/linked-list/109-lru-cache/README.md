# 109. LRU Cache

LeetCode: https://leetcode.com/problems/lru-cache/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Design a cache with a fixed capacity that supports get(key) and put(key, value) in average O(1). get returns the value or -1 on a miss. Both get and put count as a use: the least recently used key is the eviction victim when put would exceed capacity. Updating an existing key changes its value and marks it most recently used.

## Pattern Recognition

Hash map plus doubly linked list. The map gives O(1) lookup by key. The list stores recency: dummy head's next is LRU, dummy tail's prev is MRU. Move-to-end on every hit or update; evict from the front when over capacity. Store key inside the list node so eviction can delete from the map without a reverse lookup.

## Brute Force Approach

Keep a list or array of (key, value, timestamp) pairs. get and put scan for the key, then scan again to find the oldest timestamp on eviction. Every operation is O(capacity). Fine for tiny caches, not for the O(1) requirement.

### Complexity

Time: O(capacity) per operation

Space: O(capacity)

## Optimal Approach

Sentinel head and tail so insert/remove never special-case empty edges. get: miss returns -1; hit splices the node out and appends it before tail, then returns val. put: if the key exists, update val and move to tail; else create a node, map it, append to tail, and if len(map) > capacity remove head.next and delete that node's key from the map. Never use a mutable default. Capacity is at least 1 in typical prompts, but the eviction check is still written as a simple length compare.

## Why It Works

O(1) recency updates need splice in the middle of a list, which a doubly linked list supports if you already hold the node (from the map). Dummies mean every real node has both neighbors, so _remove is four pointer writes with no branches. Keys live on nodes because the LRU victim is identified by list position, not by a map iteration.

## Walkthrough

capacity=2. put(1,10): list [1]. put(2,20): list [1,2] (2 is MRU). get(1) returns 10 and moves 1 to MRU: [2,1]. put(3,30) exceeds capacity, evicts LRU key 2, list [1,3]. get(2) is -1. get(1) returns 10 and list becomes [3,1].

## Complexity

Time: O(1) per get/put

Space: O(capacity)

## Alternative Approaches

`collections.OrderedDict`: `move_to_end` on get/put, `popitem(last=False)` to evict. Cleaner in production Python; implement the DLL in an interview so you can talk through the pointers.

## Edge Cases

- get of a missing key returns -1 and must not change recency.
- put on an existing key updates the value and refreshes recency without growing size.
- capacity 1: every new key evicts the only resident.
- Repeated get of the same key keeps that key MRU and never evicts it in favor of a colder key.

## Common Mistakes

- Using a singly linked list, which cannot splice out a middle node in O(1).
- Forgetting to store key on the node, then being unable to delete the map entry on eviction.
- Evicting before inserting when the key already exists, which can drop the wrong entry or shrink below capacity.
- Leaving the evicted node in the map, so later get returns a detached node.

## Interview Takeaway

LRU is a hash map for lookup and a dummy-headed DLL for recency; move-to-tail on use, drop head.next on overflow.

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
