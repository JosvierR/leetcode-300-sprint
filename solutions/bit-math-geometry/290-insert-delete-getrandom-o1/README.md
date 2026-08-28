# 290. Insert Delete GetRandom O(1)

LeetCode: https://leetcode.com/problems/insert-delete-getrandom-o1/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Implement a set that inserts a value, removes a value, and returns a uniformly random current element, each in average O(1). Insert and remove report whether the value was absent (insert) or present (remove).

## Pattern Recognition

Array plus hash map. The array gives O(1) uniform random access; the map stores each value's index so insert/lookup/delete can find it in O(1) average. Deletion is swap-with-last then pop, the standard O(1) array remove when order does not matter.

## Brute Force Approach

A Python set inserts and removes in average O(1) but cannot pick a random element without converting to a list in O(n). A list alone can pick randomly in O(1) but needs a linear scan to insert-if-absent or remove.

### Complexity

Time: O(n) for getRandom or for remove

Space: O(n)

## Optimal Approach

Store values in a list and a dict from value to index. insert: if already in the dict, return False; else append and record the new index. remove: if missing, return False; else overwrite the hole with the last element, update that element's index, pop the tail, and delete the removed key. getRandom: random.choice on the list. When the removed value is already last, the overwrite is a no-op and the subsequent delete still drops it.

## Why It Works

Uniformity needs equal-probability access to every live element; a compact array of size n is exactly that. The map restores O(1) location of an arbitrary value. Swap-remove keeps the array compact without shifting: the last element moves into the gap, so every index stays valid except the one being deleted. Update the moved element's map entry before deleting the old key so a self-move (removing the last element) does not resurrect a deleted key.

## Walkthrough

insert 10 -> list [10], map {10:0}. insert 20 -> [10, 20], {10:0, 20:1}. insert 30 -> [10, 20, 30]. remove 10: idx 0, last is 30, list becomes [30, 20, 30] then pop -> [30, 20], map {20:1, 30:0} after assigning 30 to index 0 and deleting 10. getRandom chooses uniformly from [30, 20]. Removing 20 next: swap 30 into index 1 (already there), pop, delete 20 -> [30].

## Complexity

Time: O(1) average per operation

Space: O(n)

## Alternative Approaches

A dict from value to True plus `random.choice(list(dict))` is simpler but getRandom becomes O(n). Not acceptable under the complexity constraint.

## Edge Cases

- insert of a duplicate must return False and not grow the list
- remove of a missing value must return False
- remove of the last remaining element
- remove of the last index vs an interior index (swap-remove)
- getRandom on a singleton set

## Common Mistakes

- Deleting the map entry before updating the swapped element's index when they are the same value, or updating after delete in the wrong order
- Using list.remove, which is O(n)
- Leaving a hole in the array so getRandom can return a deleted value
- Forgetting to update the swapped element's index, so a later remove of that element hits the wrong slot

## Interview Takeaway

O(1) insert/delete/random on a set is a list for sampling plus a dict of indices, with swap-remove to delete.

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
