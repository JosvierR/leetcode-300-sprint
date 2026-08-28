# 013. Intersection of Two Arrays

LeetCode: https://leetcode.com/problems/intersection-of-two-arrays/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Return the distinct integers that appear in both arrays. Multiplicity does not matter: if 4 appears twice in each array, 4 still appears once in the answer. Order does not matter.

## Pattern Recognition

Set membership. Build a set from the smaller array so lookups are O(1) and memory tracks the smaller input. Scan the other array; the first time a value hits the set, emit it and remove it so later duplicates of that value are not emitted again.

## Brute Force Approach

For each distinct value in nums1 (or every value, skipping those already listed), scan nums2 for a match. Nested scans are O(n*m). Sorting both and two-pointer merging also works but is O(n log n + m log m) and still needs a skip for duplicates.

### Complexity

Time: O(n * m)

Space: O(1)

## Optimal Approach

Swap so nums1 is the shorter. seen = set(nums1). Walk nums2; if value is in seen, append it and delete it from seen. Removal is what enforces uniqueness in the output without a second result set. Using the smaller array for the hash set keeps extra memory down when sizes differ a lot.

## Why It Works

Set intersection is exactly 'x is in A and x is in B'. Hashing A makes the test for each element of B average O(1). Deleting from the set after a hit means each x is output at most once even if B repeats it. You do not need to unique A separately because a set already collapsed A's duplicates. Swapping to hash the smaller side does not change the intersection, only the memory footprint.

## Walkthrough

nums1 = [4, 9, 4, 5], nums2 = [9, 4, 8]. nums2 is shorter, so after the swap we hash {9, 4, 8} and scan [4, 9, 4, 5]. 4 is in the set: emit 4 and remove 4. 9 is in the set: emit 9 and remove 9. The second 4 is not in the set anymore, and 5 never was. Result [4, 9]. Duplicates on either side cannot appear twice in the output.

## Complexity

Time: O(n + m)

Space: O(min(n, m))

## Alternative Approaches

`list(set(nums1) & set(nums2))` is the same algorithm with both sides hashed. Sorting both arrays and two-pointer advancing the smaller head also produces the intersection in O(n log n + m log m) without a hash table, which can matter if the interviewer forbids extra memory beyond a few pointers (aside from the output).

## Edge Cases

- One array empty: intersection is empty.
- Arrays equal as sets: the answer is that set in some order.
- No shared values: empty result.
- All duplicates on one side, a single copy on the other: still one output copy.

## Common Mistakes

- Returning values with multiplicity (that is the follow-up problem, Intersection II).
- Converting both to sets and then iterating a list that still contains duplicates without a result set, producing repeats.
- Hashing the larger array when the smaller one would fit in less memory.
- Using XOR or subtraction identities, which do not compute set intersection.

## Interview Takeaway

Set intersection is a hash set of one input plus a scan of the other, deleting on hit if you need unique output.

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
