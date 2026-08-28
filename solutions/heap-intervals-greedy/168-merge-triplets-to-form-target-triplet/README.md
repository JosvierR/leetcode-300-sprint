# 168. Merge Triplets to Form Target Triplet

LeetCode: https://leetcode.com/problems/merge-triplets-to-form-target-triplet/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

A merge of two triplets replaces them with the element-wise max. You may merge any number of times. Decide whether some subset of the given triplets can merge into exactly the target triplet — not larger in any coordinate, not smaller.

## Pattern Recognition

Greedy filter then OR-collect. Any triplet that exceeds target in even one coordinate is poison: a max with it can never get back under target. Among the rest, you only need to know whether each target coordinate appears as an equal in at least one surviving triplet.

## Brute Force Approach

Enumerate subsets, fold with element-wise max, compare to target. Exponential.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

Skip every triplet with x > target[0] or y > target[1] or z > target[2]. On a surviving triplet, if x equals target[0] mark the x-slot, similarly for y and z. Return whether all three slots were marked. You do not need to actually merge.

## Why It Works

Element-wise max is monotonic: once a coordinate is too big it stays too big, so poison triplets are never usable. Among safe triplets, max can only increase a coordinate toward target, never past it. Reaching exactly target[i] therefore requires at least one safe triplet that already equals target[i] in that slot; the other slots of that triplet are <= target and cannot hurt. Collecting the three equalities independently is equivalent to merging those witnesses.

## Walkthrough

target = [3, 5, 7], triplets = [[2, 5, 3], [3, 4, 7], [4, 5, 7], [3, 5, 1]].
[4, 5, 7] has 4 > 3: skip (would lock x at least 4).
[2, 5, 3]: safe, marks y (5==5).
[3, 4, 7]: safe, marks x and z.
[3, 5, 1]: safe, marks x and y.
All three flags true. The witnesses [3, 4, 7] and [2, 5, 3] max to [3, 5, 7].

## Complexity

Time: O(n)

Space: O(1)

## Edge Cases

- target itself sits in the list: True immediately after that one triplet marks all three.
- Every triplet exceeds in some coordinate: all skipped, False.
- Safe triplets cover x and y but never z: False.
- A triplet matching two coordinates but exceeding the third: skipped entirely, cannot donate those two matches.

## Common Mistakes

- Taking max across all triplets including poison ones, then comparing to target.
- Requiring a single triplet to match the whole target instead of combining coordinates.
- Using OR on the raw values (x | y | z) instead of tracking per-coordinate equality flags.
- Allowing a coordinate strictly less than target to 'count' without some other triplet filling the gap.

## Interview Takeaway

Merge triplets: drop any row that overshoots target, then check that each target coordinate appears in some surviving row.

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
