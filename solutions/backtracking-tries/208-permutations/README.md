# 208. Permutations

LeetCode: https://leetcode.com/problems/permutations/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

List every ordering of a distinct-integer array. Each permutation uses every element once.

## Pattern Recognition

Permutation backtracking. The decision tree has n choices at the first position, n-1 at the second, and so on. Choice: pick an unused index. Constraint: used[i] is false. Recurse. Undo both the path append and the used flag.

## Brute Force Approach

Heap's algorithm or generating n nested loops still need a used set. The explicit used array is the interview form.

### Complexity

Time: O(n * n!)

Space: O(n)

## Optimal Approach

Keep a boolean used[i] and a path. When path has length n, copy it. Otherwise try every unused index: mark used, append, recurse, pop, unmark. Swapping nums[start] with later indexes is the in-place twin of the same tree.

## Why It Works

A permutation is a bijection from positions to elements. used[] enforces that bijection on the current branch. Undo is mandatory: the next sibling at this depth must see the element as available again.

## Walkthrough

nums = [7, 8].

- Pick 7 (used[0]=True). Path [7].
  - Only 8 left. Path [7,8]. Record. Undo 8.
- Undo 7. Pick 8. Path [8].
  - Only 7 left. Path [8,7]. Record. Undo.

Two leaves: [7,8] and [8,7]. Depth is always n; unlike subsets you do not record internal nodes.

## Complexity

Time: O(n * n!)

Space: O(n)

## Alternative Approaches

In-place swap: at start, swap start with each i >= start, recurse start+1, swap back. No extra used array. Same n! tree.

## Edge Cases

- n = 1 returns [[x]].
- n = 0 is not typical; an empty path of length 0 would record [[]] if you allowed it.

## Common Mistakes

- Forgetting to set used[i] back to False after the recursive call.
- Recording path without copying.
- Using a set of values instead of indexes, which breaks if the array later has duplicates (see Permutations II).

## Interview Takeaway

Permutations pick unused indexes, recurse until the path is full, then undo used and the path.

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
