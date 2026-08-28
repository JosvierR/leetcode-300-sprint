# 008. Longest Consecutive Sequence

LeetCode: https://leetcode.com/problems/longest-consecutive-sequence/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Among the integers present in the array, find the longest streak of consecutive values such as 3,4,5,6. Order in the array does not matter, and duplicates should not inflate the streak. Return the length of that streak (0 if the array is empty).

## Pattern Recognition

Hash set plus 'start of run' filtering. Put every number in a set for O(1) successor tests. Only begin a forward scan at values that have no predecessor (num - 1 is missing). That way each run is measured once, from its true left endpoint, and the total number of successor probes across all runs is O(n).

## Brute Force Approach

Sort a copy, skip duplicates, and scan for the longest adjacent run where each step increases by 1. That is O(n log n) and easy. A worse brute, for each number, repeatedly searches the array for num+1, num+2, ... without a set, which can be cubic.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Build a set of all values. Initialize best = 0. For each distinct num, if num - 1 is also in the set, skip: this num is in the middle or end of some run. Otherwise num is a left endpoint. Count how far num, num+1, num+2, ... stay in the set, and update best. Duplicates disappeared when building the set.

## Why It Works

A consecutive run is a maximal interval [L, R] of integers that are all present. L is the unique element of that interval whose predecessor is absent. If you start a while-loop at every element, you re-walk the same interval many times and lose the O(n) bound. Starting only at L means each present number is visited as a 'num + length' probe at most once. Set membership is average O(1), so the whole process is linear in the number of distinct values. Sorting is unnecessary because the set already answers 'is x+1 present?' without ordered iteration.

## Walkthrough

nums = [10, 4, 5, 3, 12, 11]. Set = {3,4,5,10,11,12}. 10 has no 9, so grow: 11 and 12 present, length 3. 4 has 3, skip. 5 has 4, skip. 3 has no 2, so grow: 4 and 5 present, length 3. 12 has 11, skip. 11 has 10, skip. Best is 3 (either 3-5 or 10-12).

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Sort, unique, and linear scan of adjacent differences is the clean O(n log n) version and is acceptable if the interviewer does not insist on linear time. Union-find on each (x, x+1) pair that both exist also works but is heavier than the start-of-run scan.

## Edge Cases

- Empty array: length 0.
- All values identical: longest run is 1.
- Already a single run, including negatives and crossing zero, e.g. [-2, -1, 0, 1].
- Scattered singletons with no two consecutive: answer 1.

## Common Mistakes

- Starting a run from every number, which is still correct but can be O(n^2) on a long consecutive range.
- Iterating the original list instead of the set, so duplicate starts waste work (the skip still saves the inner loop, but you repeat the predecessor test).
- Using num + 1 in a set that you mutate while iterating.
- Sorting and then forgetting to ignore duplicates, which can break the 'adjacent difference == 1' check.

## Interview Takeaway

O(n) consecutive-run length comes from hashing the values and only walking forward from numbers that have no predecessor.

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
