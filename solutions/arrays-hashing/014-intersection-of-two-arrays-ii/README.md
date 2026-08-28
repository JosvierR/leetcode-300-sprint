# 014. Intersection of Two Arrays II

LeetCode: https://leetcode.com/problems/intersection-of-two-arrays-ii/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Return a multiset intersection of two integer arrays: each shared value appears min(count_in_A, count_in_B) times in the result. Order does not matter. This is not the unique-value intersection; repeats count.

## Pattern Recognition

Frequency map of the smaller array, then a consuming scan of the larger. The map stores how many copies you are still allowed to emit. Each time the second array presents a value with leftover count, you emit one copy and decrement. When a count hits zero, further copies in the second array are ignored.

## Brute Force Approach

For each element of nums1, search nums2 for an unused matching slot (mark visited). That is O(n*m) and needs a parallel boolean array. Sorting both and two-pointer advancing, emitting on equal values and always consuming one copy, is a valid O(n log n + m log m) alternative.

### Complexity

Time: O(n * m)

Space: O(n + m)

## Optimal Approach

If nums1 is longer, swap so you count the smaller. counts = Counter(nums1). Walk nums2; if counts[value] is positive, append value and subtract one. Do not delete keys unless you want to; a zero remaining is enough. Counter returns 0 for missing keys, so values only in nums2 never emit.

## Why It Works

Multiset intersection at x is min(a_x, b_x). Storing a_x and then walking B decrements a_x once per B occurrence until a_x is exhausted. You therefore emit exactly min(a_x, b_x) copies: you cannot emit more than a_x because the counter stops, and you cannot emit more than b_x because you only decrement when B actually shows x. Hashing the smaller array bounds extra memory by min(n, m) distinct keys in the worst case, and the scan is linear in the other length.

## Walkthrough

nums1 = [7, 7, 3, 7], nums2 = [7, 3, 7]. Smaller is nums2, counts = {7: 2, 3: 1}. Walk nums1: 7 remaining 2 -> emit 7, left 1. Next 7 remaining 1 -> emit 7, left 0. 3 remaining 1 -> emit 3, left 0. Last 7 remaining 0 -> skip. Result [7, 7, 3], which matches min counts (7 appears 3 vs 2, 3 appears 1 vs 1).

## Complexity

Time: O(n + m)

Space: O(min(n, m))

## Alternative Approaches

Sort both arrays and two-pointer: when heads are equal, emit and advance both; otherwise advance the smaller head. That version is good if inputs arrive already sorted (the follow-up on LeetCode). A full Counter on both and a loop over keys emitting `min` copies is clearer but hashes both sides.

## Edge Cases

- No overlap: every remaining check is 0, empty result.
- One array is all copies of a value the other has once: result has one copy.
- Identical arrays: the result is a copy of either array (same multiset).
- Empty partner: Counter of empty or a walk over empty yields [].

## Common Mistakes

- Using a set, which collapses counts and under-emits duplicates.
- Counting both arrays fully and then forgetting to take min, or iterating keys of the union instead of emitting min copies.
- Decrementing even when remaining is already 0, driving counts negative and skipping later logic, or using `counts[value] -= 1` without a guard (harmless for emission if you check > 0 first; unguarded decrement can go negative and still be OK if you test > 0, but a missing guard emits extras).
- Swapping to count the larger array without reason, wasting space.

## Interview Takeaway

Unique intersection uses a set; multiset intersection uses counts and consumes one ticket per emitted copy.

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
