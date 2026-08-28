# 217. Permutations II

LeetCode: https://leetcode.com/problems/permutations-ii/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

All unique permutations of an array that may contain duplicates. Do not emit the same sequence twice.

## Pattern Recognition

Permutation tree plus a duplicate skip. Sort. Choice: unused index. Extra constraint: do not start a sibling with nums[i] if nums[i-1] is equal and still unused; that sibling would recreate a permutation already produced by picking the earlier copy first. Recurse, undo used and path.

## Brute Force Approach

Generate all n! permutations including duplicates, unique with a set of tuples. Wasteful when many values repeat.

### Complexity

Time: O(n * n!)

Space: O(n * n!)

## Optimal Approach

Sort, then the same used-array DFS as Permutations. Skip index i when it equals the previous value and i-1 is not on the current path. That forces equal values to be used in increasing index order.

## Why It Works

For a block of equal numbers, any permutation of their indexes looks the same in the output. Requiring that we pick the left copy before the right copy at the same depth (the unused previous-equal skip) leaves exactly one generating sequence per distinct output.

## Walkthrough

nums = [2, 2, 3] after sort. Call the copies 2a, 2b, 3.

- First slot 2a. Second: 2b then 3 -> [2,2,3]; or 3 then 2b -> [2,3,2]. Skipping 2b as a first-slot sibling of 2a (because 2a unused) prevents a second [2,2,3] family.
- First slot 3. Then 2a then 2b -> [3,2,2].

Three unique permutations, not 3! = 6.

## Complexity

Time: O(n * n!)

Space: O(n)

## Edge Cases

- All values equal: exactly one permutation.
- No duplicates: skip never fires.
- Two pairs of duplicates, e.g. [1,1,2,2].

## Common Mistakes

- Skipping whenever values are equal, even if the previous copy is already used, which deletes valid permutations that need both copies.
- Not sorting, so the neighbor test is meaningless.
- Using a set of values for used instead of indexes.

## Interview Takeaway

Unique permutations: sort, skip an equal value when its previous copy is still unused.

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
