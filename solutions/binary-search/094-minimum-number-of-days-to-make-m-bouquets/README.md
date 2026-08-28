# 094. Minimum Number of Days to Make m Bouquets

LeetCode: https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Each flower blooms on a given day and then stays bloomed. A bouquet needs k adjacent flowers. You need m bouquets. Return the earliest day this is possible, or -1 if there are not enough flowers in the garden.

## Pattern Recognition

Binary search on the day. Search space is [min(bloomDay), max(bloomDay)]. Predicate: after waiting `day`, greedy-scan the row, grouping runs of bloomed flowers into as many non-overlapping k-blocks as possible, and check that the count is at least m. Waiting longer only adds bloomed flowers, never removes them, so the predicate is monotonic. If m*k > n there is no solution.

## Brute Force Approach

For each distinct bloom day (or every day from 1 to max), simulate which flowers are open and count adjacent groups. Heavy if the day range is large.

### Complexity

Time: O(n * D) where D is the day range

Space: O(1)

## Optimal Approach

Reject when m > n // k (integer form of m*k > n, avoiding a huge product only for readability). Binary search the day. The scan resets the adjacent counter on any unbloomed flower so bouquets cannot skip a gap. Non-overlapping groups are optimal because overlapping would only waste flowers.

## Why It Works

Once a flower has bloomed it remains available, so the set of usable positions grows with the day. More usable positions can only increase (or hold) the number of disjoint k-runs, never decrease it. The first day the greedy count hits m is therefore the global earliest.

## Walkthrough

bloomDay = [4, 1, 4, 2, 5], m = 2, k = 2. Need 4 flowers, have 5. lo=1, hi=5. mid=3: open pattern [no, yes, no, yes, no] — no adjacent pair, infeasible, lo=4. mid=4: [yes, yes, yes, yes, no] yields two pairs and a leftover, feasible, hi=4. Answer 4. Day 2 only opens indices 1 and 3, which are not adjacent.

## Complexity

Time: O(n log D) where D = max(bloomDay) - min(bloomDay)

Space: O(1)

## Edge Cases

- m * k > n, return -1 immediately
- k == 1 (every bloomed flower is a bouquet)
- All flowers bloom on the same day

## Common Mistakes

- Allowing non-adjacent flowers in one bouquet
- Reusing a flower across two bouquets (must reset the adjacent counter after each bouquet)
- Binary searching days from 1 without proving the garden can ever supply m*k flowers

## Interview Takeaway

Earliest day to finish adjacent-group tasks is binary search on time plus a linear scan that packs k-length bloomed runs.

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
