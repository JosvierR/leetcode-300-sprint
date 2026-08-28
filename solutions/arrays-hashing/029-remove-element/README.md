# 029. Remove Element

LeetCode: https://leetcode.com/problems/remove-element/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Delete every occurrence of val from nums in place and return the new logical length k. The first k slots must hold the kept values; order among them may change, and anything past k is ignored.

## Pattern Recognition

Two pointers, one reader and one writer. The writer is the next free slot in the compacted prefix. Scan once; copy keepers forward and skip matches. The writer at the end is k.

## Brute Force Approach

Build a new list of non-val elements and copy it back. Extra space. Or pop matching indices from the right so you do not skip after a deletion, which is still quadratic if you pop from the middle.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

write starts at 0. For each value in nums, if it is not val, assign nums[write] = value and increment write. Return write. Values equal to val are never copied, so they are overwritten by later keepers or left in the dirty suffix.

## Why It Works

The invariant is that nums[0:write] contains exactly the kept elements seen so far, in their original relative order. Each step either extends that prefix (when the current value is a keeper) or leaves it unchanged (when it equals val). After n steps the prefix is the full answer. Relative order is preserved even though the problem does not require it; that is a free property of the copy-forward scan.

## Walkthrough

nums = [4, 1, 4, 2, 4, 3], val = 4. write=0. 4 skip. 1 copied to index 0, write=1. 4 skip. 2 copied to index 1, write=2. 4 skip. 3 copied to index 2, write=3. Return 3. Prefix is [1, 2, 3, ...].

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Swap-with-end: when nums[i] == val, swap with the last live element and shrink the live length, without incrementing i. That can reorder keepers, which this problem allows.

## Edge Cases

- val does not appear, so k equals the original length
- Every element is val, so k is 0
- val only at the front, only at the back, or alternating
- Single-element arrays
- Empty nums

## Common Mistakes

- Removing while iterating indices forward and skipping the element that slid into the current slot
- Returning the array instead of the new length
- Clearing the tail with zeros; the judge only reads the first k slots
- Using extra space after the problem asked for in-place

## Interview Takeaway

Remove element is compact-in-place: a write index that only advances on keepers.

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
