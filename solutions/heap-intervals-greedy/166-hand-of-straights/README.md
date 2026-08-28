# 166. Hand of Straights

LeetCode: https://leetcode.com/problems/hand-of-straights/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

You hold integers (card ranks). Split them into groups of length groupSize so that each group is consecutive ranks, like 3,4,5. Each card is used once. Return whether such a partition exists. groupSize = 1 is trivially True for any hand.

## Pattern Recognition

Greedy from the smallest remaining rank. If x leftover cards of rank r exist, they must each start a straight r, r+1, ..., r+groupSize-1, so you subtract that many from each of those ranks. A shortage anywhere fails.

## Brute Force Approach

Backtracking: repeatedly pick a leftover card and try to build a straight from it. Exponential.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

If n is not divisible by groupSize, False. Count ranks. Walk ranks in sorted order. When rank r still has need copies, those copies must head straights starting at r (anything smaller is already consumed). Subtract need from r, r+1, ..., r+groupSize-1; if some rank has fewer than need left, return False. If the map drains cleanly, True.

## Why It Works

The smallest remaining rank has no leftover card that could sit in the middle of a later straight: every leftover copy must be the left endpoint of a group. That forces the next groupSize-1 ranks to supply the same multiplicity. Doing this from left to right never needs to backtrack on interval graphs of this form (consecutive-ones).

## Walkthrough

hand = [1, 2, 3, 6, 2, 3, 4, 7, 8], groupSize = 3. Counts: 1:1, 2:2, 3:2, 4:1, 6:1, 7:1, 8:1.
Start 1, need 1: take 1,2,3. Left: 2:1, 3:1, 4:1, 6:1, 7:1, 8:1.
Start 2, need 1: take 2,3,4.
Start 6, need 1: take 6,7,8.
Empty, True. If 8 were missing, the last subtraction would find count[8] < 1 and fail.

## Complexity

Time: O(n log n)

Space: O(n)

## Edge Cases

- groupSize = 1: every card is its own group, always True.
- len(hand) not divisible by groupSize: immediate False.
- A gap in the middle of a would-be straight: False.
- Extra copies of a middle rank that cannot head a new straight from a smaller start: they become a later start and must themselves extend.
- Duplicate-heavy hand like three identical ranks and groupSize 2: False (cannot make consecutives).

## Common Mistakes

- Always starting a group at min(hand) once, instead of repeating while that min still has leftover copies.
- Subtracting 1 per pass instead of need, which still works but hides the 'all leftover copies of the min must start a group' invariant.
- Sorting the whole hand and then using a sliding window without a count, which breaks when duplicates skip.
- Allowing wrap-around ranks; ranks are linear, not modular.

## Interview Takeaway

Hand of straights: count, then from the smallest leftover rank peel off that many consecutive groups of length groupSize.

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
