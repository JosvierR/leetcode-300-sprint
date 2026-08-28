# 086. Time Based Key Value Store

LeetCode: https://leetcode.com/problems/time-based-key-value-store/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Build a key-value map where each write also stores a timestamp. Reads ask for a key at a time t and should return the value from the latest write to that key whose timestamp is at most t, or an empty string if no such write exists. Timestamps on writes for a given key arrive in increasing order.

## Pattern Recognition

Per-key append-only lists of (timestamp, value). set is O(1) append. get binary searches that list for the rightmost timestamp <= t. Search space: indices of that key's history. Predicate: entries[mid].timestamp <= t. Monotonic because timestamps are strictly increasing, so the feasible prefix is contiguous and we want its last entry.

## Brute Force Approach

On get, scan the key's list from the end (or the start) until you find a timestamp <= t. Correct, linear in the number of writes to that key.

### Complexity

Time: O(1) set / O(n) get

Space: O(n)

## Optimal Approach

Keep a dictionary from key to a list of pairs. set appends. get runs a closed binary search that, whenever mid is still early enough, records that value and looks further right for a later admissible timestamp. If every stamp is after t, the recorded answer stays empty.

## Why It Works

Writes for one key are chronological, so the list is sorted by timestamp without an extra sort. The predicate 'stamp <= t' is true for a prefix and false after, so binary search finds the boundary in log time.

## Walkthrough

set('load', 'v1', 2), set('load', 'v2', 5), set('load', 'v3', 9). get('load', 5): list stamps [2, 5, 9]. mid=1 stamp 5 <= 5, record v2, lo=2. mid=2 stamp 9 > 5, hi=1. Done, v2. get('load', 1) never records, returns ''. get('load', 20) keeps moving right and finishes on v3.

## Complexity

Time: O(1) set / O(log n) get

Space: O(n)

## Alternative Approaches

bisect_right on a parallel timestamps array. Same search, slightly less code if you keep values in a second list.

## Edge Cases

- get for a key that was never set
- get at a time earlier than the first write
- Multiple keys whose timestamp sequences are independent

## Common Mistakes

- Sorting on every get even though timestamps already increase
- Returning the first stamp <= t instead of the latest
- Storing one value per key and overwriting history

## Interview Takeaway

When events arrive in time order, store them in a list and binary search for the latest event at or before the query time.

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
