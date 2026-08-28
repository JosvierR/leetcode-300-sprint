# 060. Longest Subarray of 1's After Deleting One Element

LeetCode: https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

You must delete exactly one element from a binary array. After that deletion, return the longest remaining contiguous run of ones. Deleting a one is allowed; if the array is all ones you still have to delete one of them.

## Pattern Recognition

Window with at most one zero — the zero is the element you will delete. nums[right] enters; a 0 raises zeros. Invalid means zeros > 1. Then nums[left] leaves until only one zero remains. The score is window length minus 1 (the mandatory deletion), i.e. right - left, not right - left + 1. If the window holds no zero you still subtract one, which deletes a one. Valid: at most one zero inside; invalid: two or more zeros.

## Brute Force Approach

For each index you might delete, scan the array (or the two sides of that index) for the longest ones-run that the deletion stitches together.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Expand right while counting zeros. Whenever a second zero enters, slide left until the first of those zeros leaves. After the window is legal, candidate length is the number of ones in it, which equals width - 1 when a zero is present and width - 1 when it is not (forced deletion). right - left captures both cases. Return that maximum.

## Why It Works

Deleting one element can join at most two ones-runs that were separated by a single zero, or it can shorten an all-ones array by one. A window with two zeros still has a gap after one deletion, so it is useless. Keeping at most one zero and reporting width - 1 is exactly 'ones left after the required deletion'.

## Walkthrough

nums = [1, 0, 1, 1, 0, 1]. 1 enters, zeros=0, best = 0-0 = 0. 0 enters, zeros=1, best = 1-0 = 1 (delete that zero, one 1 remains). 1 enters, zeros=1, best = 2. 1 enters, zeros=1, best = 3 (window [1,0,1,1], delete the zero). 0 enters, zeros=2: left 1 leaves, then the first 0 leaves, zeros=1. Window [1,1,0], best stays 3. 1 enters, window [1,1,0,1], best = 5-2 = 3. Answer 3.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Record the previous zero index and, at each new zero, the candidate is the gap between the zero before that and the current index, minus 1. Same linear idea without an explicit left pointer.

## Edge Cases

- All ones: must delete one, answer n - 1.
- All zeros: after deleting one zero nothing but zeros remain, answer 0.
- A single zero in the middle of ones: answer is n - 1.
- Two zeros in a row: the window can keep only one of them; the runs on either side do not join.

## Common Mistakes

- Returning the window length without subtracting the deleted element.
- Allowing zero deletions when the array is already all ones (the problem still requires a delete).
- Using at most k zeros with k = 0, which forbids keeping a zero you plan to delete.
- Confusing this with Max Consecutive Ones III at k = 1: that problem may keep the flipped zero as a one, so its answer is one larger than this when a zero is in the window.

## Interview Takeaway

Delete-one-zero for a ones-run: keep a window with at most one zero and report width minus one.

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
