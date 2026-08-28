# 011. Find All Numbers Disappeared in an Array

LeetCode: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

The array has length n and every entry is an integer between 1 and n. Some values are repeated, so some numbers in 1..n never appear. Return every missing number. The order of the answer does not matter.

## Pattern Recognition

In-place presence marking by sign. Index i is the slot for the number i+1. When you see a value v, flip nums[v-1] negative (using abs because that slot may already have been flipped). After one pass, any index whose value is still positive never had its number appear.

## Brute Force Approach

Put every array value in a set, then collect each k in 1..n that is not in the set. Clear and correct, but it allocates a linear set. You could also sort and then walk 1..n against the sorted unique values.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

First loop: for each raw value, take abs(value)-1 as an index and, if that slot is still positive, negate it. Second loop: for each index i, if nums[i] is positive, i+1 was never marked, so it is missing. Use abs when reading values because earlier marks may have negated the number you need as an index. Only negate once so you do not flip back to positive on duplicates.

## Why It Works

The array is already n slots long, and the domain is exactly 1..n, so the array can be a boolean presence map if you can store a bit without destroying the original values you still need to read. The sign bit is that extra channel: magnitude still encodes a later index, sign records 'this number was seen'. A duplicate tries to mark the same index twice; the positivity check keeps the sign stable. Numbers that never occur leave their slot positive. This is why the method is O(1) extra space aside from the answer list.

## Walkthrough

nums = [2, 2, 1, 4], n = 4, so 3 is missing. Value 2 -> index 1, negate nums[1]: [2, -2, 1, 4]. Second 2 -> index 1, already negative, leave it. Value 1 -> index 0, negate: [-2, -2, 1, 4]. Value 4 -> index 3, negate: [-2, -2, 1, -4]. Index 2 is still positive, so 3 disappeared. Return [3].

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

A hash set of the input, then a scan of 1..n for membership, is the non-mutating O(n) extra-space version. Boolean `seen = [False] * n` is the same idea with explicit extra memory. Cyclic sort (swap each v into index v-1) then collect indices that do not hold i+1 also works.

## Edge Cases

- No missing numbers: the input is a permutation of 1..n, every slot ends negative, answer is empty.
- All entries equal to 1: missing 2..n, only index 0 is marked.
- Missing several numbers, not just one; the second pass collects all positive slots.
- n = 1: [1] -> []; there is no [0] case because values are in 1..n.

## Common Mistakes

- Forgetting abs when using a value as an index after earlier negations, which yields a negative index.
- Negating on every visit so a duplicate flips the sign back to positive and hides a seen number.
- Marking nums[value] instead of nums[value - 1], an off-by-one on 1-based values.
- Returning the negative markers or the indices instead of index+1.

## Interview Takeaway

When values are in 1..n and you may mutate the array, the sign of nums[v-1] is a free presence bit.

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
