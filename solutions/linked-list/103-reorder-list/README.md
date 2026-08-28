# 103. Reorder List

LeetCode: https://leetcode.com/problems/reorder-list/

Difficulty: Medium

Pattern: Linked Lists

Personal Status: TODO

## Problem in Plain English

Rearrange a list in place so nodes alternate from the front and the back: first, last, second, second-last, and so on. You are not asked to return a value; mutate the given head's chain. Length 0 or 1 is already done.

## Pattern Recognition

Split at the middle, reverse the second half, then zipper-merge the two halves. Finding the middle with slow/fast (stop so slow is the last node of the front half) keeps the split balanced and makes the reverse start at the correct node.

## Brute Force Approach

Store every node in an array. Use two indices i and j walking inward, appending nodes in the order i, j, i+1, j-1, ... Then relink sequentially. Correct but O(n) extra space, which the in-place three-pass version avoids.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

1) Slow/fast until fast cannot take two steps; slow is the end of the first half (for even length, the left middle). 2) Detach slow.next, reverse that suffix iteratively. 3) Merge: while the reversed half remains, splice one node from first then one from second, saving both successors first. The first half is never shorter than the second, so the leftover (middle node on odd length) already sits at the end.

## Why It Works

The desired order is the first half left-to-right interleaved with the second half right-to-left. Reversing the second half converts 'right-to-left' into a simple forward scan. Cutting slow.next prevents a cycle when the two halves are woven. The merge loop is driven by the reversed half because that half is the same length or one node shorter.

## Walkthrough

Reorder 1 -> 2 -> 3 -> 4 -> 5. Slow/fast stop with slow on 3. Reverse 4 -> 5 into 5 -> 4 and cut 3.next. Merge: 1 with 5, then 2 with 4. first lands on 3, second is None. Result: 1 -> 5 -> 2 -> 4 -> 3.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- Two nodes 1 -> 2: slow stays on 1, second half is 2, merge leaves 1 -> 2.
- Even length 1 -> 2 -> 3 -> 4 becomes 1 -> 4 -> 2 -> 3.
- Always null the first half's tail before reversing or the weave can cycle.

## Common Mistakes

- Letting fast run until it is None so slow lands on the second middle, leaving an unbalanced split and a possible cycle.
- Forgetting to save first.next and second.next before splicing.
- Connecting the reversed half without cutting the original middle link.

## Interview Takeaway

Reorder is three standard pieces: middle, reverse second half, zipper merge.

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
