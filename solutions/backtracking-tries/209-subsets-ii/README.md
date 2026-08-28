# 209. Subsets II

LeetCode: https://leetcode.com/problems/subsets-ii/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Same power set as Subsets, but the input may contain duplicates. Each unique multiset should appear once.

## Pattern Recognition

Subset backtracking plus a same-depth skip. Sort first so duplicates sit together. Choice and undo are unchanged. Extra constraint: if i > start and nums[i] == nums[i-1], skip this i. That drops a sibling that would rebuild a subset already produced by taking the earlier copy.

## Brute Force Approach

Generate all 2^n subsets including duplicates, dump them into a set of tuples. Correct, extra log factors, and it does not teach the skip rule you need for Combination Sum II.

### Complexity

Time: O(n * 2^n)

Space: O(n * 2^n)

## Optimal Approach

Sort. Loop-from-start as in Subsets. Before choosing index i, if it is not the first index in this loop and it equals the previous value, continue. Recurse with i+1, then pop.

## Why It Works

After sorting, identical values form a block. Within one loop (one depth), taking the second 3 without having taken the first 3 as a later element of this same path would duplicate a subset that the first 3 already generated. Taking both 3s in sequence is still allowed because the second 3 is chosen in a nested call, where start has moved past the first.

## Walkthrough

nums = [3, 3] after sort.

- Record []. Loop start=0.
  - i=0, take first 3. path=[3]. Record [3]. Nested loop start=1: take second 3. Record [3,3]. Undo.
  - i=1, i > start and nums[1]==nums[0], skip. That skipped a second copy of [3].

Answers: [], [3], [3,3]. Without the skip you would also record another [3] from taking only the second 3.

## Complexity

Time: O(n * 2^n)

Space: O(n)

## Edge Cases

- All elements equal: answers are [], [x], [x,x], ... up to n copies.
- No duplicates: skip never fires and this is Subsets.
- Unsorted input would skip the wrong pairs; sort is required.

## Common Mistakes

- Skipping whenever nums[i]==nums[i-1] even when i == start, which removes [3,3] as well as the duplicate [3].
- Not sorting.
- Using a set of tuples instead of learning the i > start rule.

## Interview Takeaway

Duplicates in subsets: sort, then skip equal siblings (i > start), not equal nested picks.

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
