# 058. Grumpy Bookstore Owner

LeetCode: https://leetcode.com/problems/grumpy-bookstore-owner/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

Each minute records how many customers arrived and whether the owner was grumpy. Non-grumpy minutes always count. The owner may stay not-grumpy for one contiguous block of `minutes` minutes, which salvages the customers from minutes that would otherwise have been lost. Return the maximum customers that can be satisfied.

## Pattern Recognition

Split the answer into a constant part and a fixed window. always is the sum of customers on already-calm minutes; those never enter the extra window. The extra window of length minutes only scores customers[i] when grumpy[i] == 1 (the ones the technique can save). When the window slides, a grumpy minute that enters adds its customers, and a grumpy minute that leaves subtracts them. Calm minutes enter and leave the extra window as zeros. Valid extra windows are every placement of that block; pick the maximum extra and add always.

## Brute Force Approach

For every start of a minutes-long technique, sum satisfied customers across the whole day.

### Complexity

Time: O(n * minutes)

Space: O(1)

## Optimal Approach

First pass: add every calm minute into always, and seed extra with the grumpy customers inside [0, minutes). Then slide: for each new right edge, add that minute if it is grumpy, subtract the minute that just left if it is grumpy, and keep best_extra. Return always + best_extra.

## Why It Works

Calm minutes are satisfied no matter where the technique sits, so they factor out. The technique can only change grumpy minutes, and only inside one contiguous block of fixed length, so the problem reduces to a maximum fixed-window sum over a masked array (customers where grumpy else 0).

## Walkthrough

customers = [4, 2, 5, 1, 3], grumpy = [1, 0, 1, 1, 0], minutes = 2. always = 2 + 3 = 5 (the calm minutes). First extra window covers indices 0-1: only index 0 is grumpy, extra = 4. Slide to 1-2: 5 enters (grumpy), 4 leaves (grumpy), extra = 5. Slide to 2-3: 1 enters (grumpy), index 1 leaves but was calm so extra stays 6. Slide to 3-4: 3 enters calm (0 extra), 5 leaves, extra = 1. best_extra = 6. Answer 5 + 6 = 11.

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- minutes >= n: every grumpy minute can be saved; answer is the total of customers.
- minutes = 0 or all calm: extra is 0, answer is always.
- All grumpy: answer is the maximum sum of any customers window of length minutes.
- A window that covers only calm minutes contributes 0 extra and should lose to a grumpy-heavy window.

## Common Mistakes

- Adding calm customers into the extra window as well, which double-counts them.
- Sliding a window of the wrong length (minutes vs minutes-1).
- Subtracting a leaving minute that was calm, or failing to subtract one that was grumpy.

## Interview Takeaway

Factor out what is already satisfied; the technique is a max-sum window on the grumpy-only array.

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
