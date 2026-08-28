# 038. Move Zeroes

LeetCode: https://leetcode.com/problems/move-zeroes/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Reorder an array in place so every zero slides to the end while the relative order of the nonzero values stays exactly the same. Do not return a new list; mutate the input. Stability of the nonzeros is required, not just 'zeros last.'

## Pattern Recognition

Partition with a write pointer that only accepts nonzeros. After the first pass the prefix is the stable nonzero sequence; the second pass fills the tail with zeros. Same fast/slow shape as compacting duplicates, except the predicate is 'not zero' instead of 'not equal to previous.'

## Brute Force Approach

Build a list of nonzeros, then pad with zeros to length n and copy back. Extra O(n) memory. Sorting with a custom key also works but destroys relative order unless the sort is stable and you key only on zeroness — still extra memory and slower.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

write = 0. Scan read from 0 to n-1. Whenever nums[read] is nonzero, copy it to nums[write] and increment write. After the scan, write is the count of nonzeros. Fill nums[write:] with zeros. Overlapping copies are safe because write never runs ahead of read: you only copy a value onto an already-consumed slot or onto itself.

## Why It Works

The write index is the next position that should hold a nonzero in the final stable order. Copying each nonzero in the order it appears preserves that order. Zeros are fully determined once the nonzeros are placed, so they can be painted on in a second linear fill instead of being swapped around one by one.

## Walkthrough

nums = [4, 0, 5, 0, 0, 6]. write=0. read=0 copies 4 onto index 0, write=1. read=1 is zero, skip. read=2 copies 5 onto index 1, write=2. read=3 and 4 skip. read=5 copies 6 onto index 2, write=3. Fill indices 3, 4, 5 with 0. Result [4, 5, 6, 0, 0, 0].

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Swap nums[write] with nums[read] whenever a nonzero is found, then increment write. Also O(n)/O(1) and does the zero-fill implicitly. Slightly more writes when a nonzero is already in place, but one pass.

## Edge Cases

- Already no zeros: first pass copies every element onto itself, second pass is a no-op
- All zeros: write stays 0, the whole array is rewritten as zeros
- Zeros only at the front or only at the back
- Single-element array

## Common Mistakes

- Swapping a zero with the next nonzero in a way that reorders two nonzeros
- Collecting nonzeros with a list comprehension and forgetting the in-place requirement
- Filling zeros before moving nonzeros, which overwrites values you still need
- Returning the array; the LeetCode signature is -> None

## Interview Takeaway

Stable 'push zeros to the end' is compact the keepers leftward, then fill the tail; do not sort.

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
