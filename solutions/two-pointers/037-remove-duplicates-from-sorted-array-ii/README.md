# 037. Remove Duplicates from Sorted Array II

LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Same in-place compact-the-prefix setting as the unique-sorted-array problem, except each value may appear up to twice. A run of five 7s should shrink to two 7s. Return the new length k; only the prefix of length k is judged.

## Pattern Recognition

Still sorted, still a write pointer, but the keep-or-skip rule looks two slots behind instead of one. If the candidate equals the value already sitting at write-2, a third copy would violate the cap of two.

## Brute Force Approach

Count frequencies, then write each key min(count, 2) times into a new array and copy back. Extra memory, and it ignores that runs are already contiguous.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

write starts at 0. For each value in order, keep it when the unique-plus-doubles prefix is still shorter than 2 (the first two elements are always legal) or when value != nums[write-2]. That second test says 'this would not be a third copy of the same number.' Copy, increment write, return write at the end.

## Why It Works

Invariant: nums[0:write] is a valid at-most-two prefix of the values seen so far. Because input runs are contiguous, the only way to grow a run past two is to append a value equal to nums[write-2]. Blocking that append, and no other, is necessary and sufficient. write < 2 covers the prefix before two slots exist to compare against.

## Walkthrough

nums = [1, 1, 1, 2, 2, 3]. write=0, keep 1 (write=1); keep 1 (write=2); next 1 equals nums[0], skip; 2 != nums[0], keep (write=3, prefix [1,1,2]); next 2 != nums[1] (which is 1), keep (write=4, [1,1,2,2]); 3 != nums[2] (2), keep (write=5). Return 5; prefix [1, 1, 2, 2, 3].

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Track `count` of the current run, reset when the value changes, and write while count <= 2. Same complexity; the write-2 comparison is shorter and generalizes cleanly to any k.

## Edge Cases

- Length 0, 1, or 2: already valid, return n
- A single run longer than 2
- Every run already length 1 or 2: array unchanged
- Alternating values after a long first run

## Common Mistakes

- Comparing to write-1, which enforces at most one copy instead of two
- Using a count variable that is not reset when the value changes
- Starting write at 2 without checking n < 2 first
- Treating the problem as 'remove all duplicates' from the previous sprint

## Interview Takeaway

To keep at most k copies in a sorted array, write a value only when it differs from the element k slots behind the write head (here k = 2).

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
