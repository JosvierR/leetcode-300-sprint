# 219. Partition to K Equal Sum Subsets

LeetCode: https://leetcode.com/problems/partition-to-k-equal-sum-subsets/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Decide whether the array can be split into k subsets that all have the same sum. Every element goes into exactly one subset.

## Pattern Recognition

Partition backtracking. Target is sum/k when that divides. Choice: put nums[i] into the subset currently being filled. Constraint: used[i] is false and nums[i] <= remain. Recurse with a smaller remain (or start a new group when remain hits 0). Undo used[i]. Sort descending and skip duplicate unused neighbors to prune a huge symmetric tree.

## Brute Force Approach

Try all k^n assignments of elements to buckets and check bucket sums. Impossible at n=16. Bitmask DP over used-subsets is the other polynomial-in-2^n option.

### Complexity

Time: O(k^n)

Space: O(n)

## Optimal Approach

Reject if sum is not divisible by k or the largest value exceeds target. Sort descending. DFS fills one group at a time: scan unused values from start, mark, recurse remain - nums[i], unmark. When remain is 0, start the next group from index 0. If you fail while remain still equals target (the first pick of a group), return False: that value cannot sit in any group. Skip unused duplicate neighbors.

## Why It Works

k equal sums exist only if each group hits target and the groups partition the array. Filling groups sequentially removes bucket-permutation symmetry. The 'fail on first pick of a group' prune is valid because groups are indistinguishable and this leftover value must belong somewhere. Duplicate skip is the Subsets II rule on a used array.

## Walkthrough

nums = [4, 3, 2, 3, 2], k = 3. Sum 14, 14 % 3 != 0, false immediately.

nums = [4, 3, 1, 2, 2], k = 3. Sum 12, target 4. Sorted [4,3,2,2,1].

- First group: 4 fits exactly. remain 0, groups_left 2.
- Second group: 3 + 1. remain 0, groups_left 1.
- Third group: 2+2. Done.

If after taking 4 the remainder could not form two more 4s, we would return False without trying to start the first group with 3 instead: 4 has to live in some group of sum 4, so it must be a singleton.

## Complexity

Time: O(k * 2^n)

Space: O(n)

## Alternative Approaches

Bitmask DP: n <= 16. Let dfs(mask, remain) try each unused bit, reset remain to target when a group closes, memoize on mask. O(n * 2^n) time, O(2^n) space.

## Edge Cases

- sum % k != 0 -> False.
- A single nums[i] > target -> False.
- k == 1 is always True for a non-empty array.
- Zeros: they fit any group; duplicate skip still matters.

## Common Mistakes

- Allowing the same index in two groups (forgetting used or the undo).
- Not sorting, so pruning never kicks in and the judge times out.
- Using Combination Sum reuse (i stays) which repeats indexes.

## Interview Takeaway

K equal subsets: target = sum/k, fill one group at a time with used flags, prune with sort, duplicates, and failed first picks.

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
