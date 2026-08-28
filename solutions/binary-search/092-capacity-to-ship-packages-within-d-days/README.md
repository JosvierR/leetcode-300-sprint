# 092. Capacity To Ship Packages Within D Days

LeetCode: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Packages must be shipped in order, split into at most `days` contiguous batches. The ship's capacity is the maximum total weight of any batch. Find the smallest capacity that still finishes on time.

## Pattern Recognition

Binary search on the answer (capacity). Search space is [max(weights), sum(weights)]: a ship must lift the heaviest package, and summing everything into one day is always enough. Predicate: a greedy left-to-right packing uses at most `days` batches when no batch exceeds the candidate capacity. Larger capacity never needs more days, so the predicate is monotonic; take the leftmost true capacity.

## Brute Force Approach

Try every capacity from max(weights) to sum(weights) and return the first that packs in time. Linear in the value range.

### Complexity

Time: O(n * sum(weights))

Space: O(1)

## Optimal Approach

Binary search capacity. The feasibility check walks the array once, starting a new day whenever the next package would overflow the current load. If mid works, try smaller; else mid is too tight. Return the final lo.

## Why It Works

Packing is forced to be in order, so the greedy 'fill the current day until the next item does not fit' is optimal for a fixed capacity: delaying a split cannot reduce the number of days. Feasibility is therefore a clean yes/no, and it turns true and stays true as capacity grows.

## Walkthrough

weights = [3, 2, 6, 4], days = 3. lo=6, hi=15. mid=10: batches (3+2), (6+4) = 2 days, feasible, hi=10. mid=8: (3+2), (6), (4) = 3 days, feasible, hi=8. mid=7: (3+2), (6), (4) still 3, hi=7. mid=6: (3+2), (6), (4) = 3, hi=6. Answer 6. Capacity 5 is illegal because 6 itself does not fit, which is why lo starts at max(weights).

## Complexity

Time: O(n log S) where S = sum(weights)

Space: O(1)

## Edge Cases

- days == 1, answer is the total sum
- days == n, answer is max(weights)
- A single very heavy package among small ones

## Common Mistakes

- Reordering packages; order is fixed
- Starting lo at 0 or 1 even when a package exceeds that capacity
- Counting a new day after the last package (off-by-one on used_days)

## Interview Takeaway

Ordered batching with a capacity limit is binary search on capacity plus a greedy 'start a new batch when the next item overflows'.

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
