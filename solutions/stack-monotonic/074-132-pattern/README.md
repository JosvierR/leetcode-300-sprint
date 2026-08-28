# 074. 132 Pattern

LeetCode: https://leetcode.com/problems/132-pattern/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Decide whether the array contains three indices i < j < k with nums[i] < nums[k] < nums[j] — a small value, then a later larger peak, then a middle value in between. Equality does not count.

## Pattern Recognition

Scan right to left with a monotonic decreasing stack of candidates for the peak ak's neighbor. A pop promotes a value into `third`, the best (largest) candidate for nums[k] (the '2' in 132). The current value is a candidate for nums[j] (the '3'). A later (leftward) value smaller than `third` is nums[i] (the '1').

## Brute Force Approach

Triple loop over i < j < k. O(n^3). Slightly better: for each j, track the minimum to the left and scan the right for a value in (left_min, nums[j]). O(n^2).

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Initialize third = -inf and an empty stack. Walk from the right end:

Invariant: the stack is strictly decreasing from bottom to top and holds values to the right of the current index that are still candidates for a '3' (nums[j]). `third` is the largest value we have popped, hence a '2' (nums[k]) that sits to the right of some larger '3'.

- If the current value is < third, it can be the '1' for that already-chosen '2' and '3'. Return True.
- While the stack top is smaller than the current value, pop it into third. Those pops are exactly 'current is a '3' and the popped value is a '2' to its right'. Keep the last pop; it is the largest such '2', which is the most permissive target for a future '1'.
- Push the current value as a new '3' candidate.

Never pop on equals, and compare strictly, matching the strict 132 inequalities.

## Why It Works

Fix the pair (j, k) greedily from the right. Among all k to the right of a candidate j, the useful nums[k] are those less than nums[j]; the largest of those is the easiest for some i < j to undercut. The decreasing stack maintains possible nums[j] from the right. When a new larger value appears, everything smaller on the stack is a legal nums[k] for that new peak; popping them updates `third`. Scanning leftward then searches for nums[i] < third, which automatically satisfies i < j because j was to the right when third was set.

Pop discovers: a value smaller than the current peak and to its right — a candidate ak. We keep the maximum such ak in `third`.

## Walkthrough

nums = [6, 3, 5, 4]  (pattern 3,5,4)

Start at the right, third=-inf, stack=[]

value=4: 4 < -inf? no. stack empty, push. stack=[4], third=-inf
value=5: 5 < -inf? no. stack top 4 < 5, pop, third=4. push 5. stack=[5]
value=3: 3 < 4? yes. Return True.

The pop of 4 is the discovery: 5 is aj, 4 is ak. Then 3 is ai.

Counterexample [6, 5, 4]: each push finds a smaller top, so the while never pops, third stays -inf, no 132.

Equals: [1, 2, 1] pops 1 into third when seeing 2, then the left 1 is not < 1, correctly False.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

For each j, maintain prefix minima on the left and a tree/set of values on the right to query whether any k sits in (prefix_min, nums[j]). O(n log n). The monotonic stack is O(n) and the expected interview solution.

## Edge Cases

- Fewer than 3 elements: False.
- Strictly increasing or strictly decreasing: False.
- Duplicates: all equal is False; need strict inequalities.
- Negative numbers; third must start at -inf, not 0.
- The '1' can be far left; we only compare against the best '2', not every k.

## Common Mistakes

- Scanning left to right with the same logic; the '2' must come from the right of the '3'.
- Starting third at 0, which breaks arrays of negatives.
- Using <= in the while, which can treat equals as a 132.
- Keeping the smallest popped value instead of the last/largest, which makes the '1' harder to find and can miss a pattern.
- Looking for i < j < k with nums[i] < nums[j] < nums[k] (a 123), which is a different pattern.

## Interview Takeaway

Right-to-left: pop smaller right-hand values into the best '2'; the current value is a '3'; a later smaller value is the '1'.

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
