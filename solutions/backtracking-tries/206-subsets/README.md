# 206. Subsets

LeetCode: https://leetcode.com/problems/subsets/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Return every subset of a distinct-integer array, including the empty set and the full array. Order of subsets does not matter; each subset should appear once.

## Pattern Recognition

Backtracking over a decision tree. At each node the path is one subset. The choice is 'take nums[i] into the path'. The constraint is that i only moves forward, so each element is considered once and order inside a subset is fixed by index. Recurse with a later start index, then undo the append so sibling branches see the old path.

## Brute Force Approach

For every mask from 0 to 2^n - 1, build the subset of bits that are on. That enumerates the power set but hides the tree structure interviewers want you to narrate, and it does not generalize as cleanly to 'skip duplicates' or 'reuse this value'.

### Complexity

Time: O(n * 2^n)

Space: O(n)

## Optimal Approach

Start with path = []. Record a copy of path at every node, because every prefix is a valid subset. Then loop i from start to n-1: append nums[i], recurse with start = i+1, pop. That is the loop-from-start tree. The include/skip tree is equivalent: at index i either skip and go to i+1, or include, recurse, and undo.

## Why It Works

Forward-only start indexes partition the remaining elements so each subset is generated along exactly one increasing-index path. Recording at every node, not only at the leaves, is what includes proper prefixes. Undo restores the shared path so the next sibling can make a different choice.

## Walkthrough

nums = [4, 9], start at path [].

- Record []. Loop i=0, choose 4. path=[4]. Recurse start=1.
  - Record [4]. Loop i=1, choose 9. path=[4,9]. Recurse start=2.
    - Record [4,9]. Loop empty. Undo 9. path=[4].
  - Undo 4. path=[].
- Loop i=1, choose 9. path=[9]. Recurse start=2.
  - Record [9]. Undo 9.

Answers: [], [4], [4,9], [9]. The tree had a choice (which next index), a constraint (i >= start), recurse, then undo.

## Complexity

Time: O(n * 2^n)

Space: O(n)

## Alternative Approaches

Include/skip: at index i, first recurse without nums[i], then append, recurse, pop. Leaves of this binary tree are the 2^n subsets. Same complexity. Prefer loop-from-start when the next problems need 'reuse this index' vs 'move to i+1'.

## Edge Cases

- Empty input yields one subset: the empty list.
- A single element yields [] and [x].
- n at the upper limit still fits 2^n leaves; copying each path is the time bottleneck.

## Common Mistakes

- Appending path itself instead of path[:], so later pops mutate answers already stored.
- Recording only when start == n, which drops every proper prefix if you also require a full walk.
- Looping from 0 every time, which repeats subsets as permutations.

## Interview Takeaway

Subsets: record at every node, loop from start, recurse, undo. Include/skip is the same tree with a binary choice per index.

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
