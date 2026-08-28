# 210. Combination Sum II

LeetCode: https://leetcode.com/problems/combination-sum-ii/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Find unique combinations that sum to target. Each array index may be used at most once. Duplicate values in the input must not produce duplicate combinations.

## Pattern Recognition

Combination Sum's tree with two extra constraints: recurse with i+1 (no reuse of an index), and skip equal siblings after sorting (same rule as Subsets II). Choice, remaining budget, recurse, undo still structure every frame.

## Brute Force Approach

Filter Combination Sum's output to combinations whose counts do not exceed frequencies, then unique them with a set. Slow and clumsy compared to building uniqueness into the tree.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

Sort. DFS with start and remaining. Success when remaining is 0. In the loop, skip i > start with the same value as i-1. Recurse i+1, pop. Break when value > remaining.

## Why It Works

i+1 consumes that copy of the number. The sibling skip consumes duplicate copies at the same depth so [1a, 2] and [1b, 2] collapse. Nested calls can still take a later equal value, which is how two 1s appear in one combination when the array actually has two 1s.

## Walkthrough

candidates = [2, 3, 3, 5], target = 8, already sorted.

- 2, remaining 6. Next: 3 (first), remaining 3. Next: second 3, remaining 0 -> [2,3,3]. The later 5 is too big on other branches from 6: 3 then 5 = 8 without 2 is a different start.
- Skip the second 3 at the same depth as the first 3 when start is the loop that just finished using 2? After trying first 3 as the first pick: remaining 5, can take 5 -> [3,5]. Then the next sibling 3 is skipped (i > start, equal), avoiding a second [3,5]. Then 5 as first pick, remaining 3, nothing left that fits except a 3 that would be [5,3] in increasing order already recorded.

Answers include [2,3,3] and [3,5], each once.

## Complexity

Time: O(2^n)

Space: O(n)

## Edge Cases

- All values larger than target: [].
- Many duplicates that still cannot reach target.
- A single combination that uses several equal values because those copies exist in the array.

## Common Mistakes

- Reusing an index (recurse i) like Combination Sum I.
- Skip rule written as i > 0 instead of i > start, which deletes needed repeated values.
- Not sorting before the equal-neighbor test.

## Interview Takeaway

Combination Sum II: sort, skip equal siblings, recurse i+1 so each index is spent once.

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
