# 002. Contains Duplicate

LeetCode: https://leetcode.com/problems/contains-duplicate/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Return true if any integer appears at least twice in the array, and false if every integer is unique.

## Pattern Recognition

Hash set membership. The set is the collection of values already visited. Seeing a value that is already in the set is proof of a duplicate; finishing the scan without a hit proves uniqueness.

## Brute Force Approach

For each index i, scan the suffix after i (or the whole array except i) looking for an equal value. The first match returns true. This is straightforward and uses no extra memory, but every comparison is repeated work.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Iterate left to right with an empty set. If the current number is already in the set, return true immediately. Otherwise add it. If the loop ends, every insertion succeeded, so all values were new: return false. Early exit on the first collision is useful when a duplicate sits near the front.

## Why It Works

A set stores each distinct value at most once. The invariant at index i is that the set equals the set of values in nums[0..i-1]. Therefore nums[i] is a duplicate of some earlier element if and only if it is already a member. Hashing makes that test average O(1), so n tests cost linear time. The worst-case set size is n when there is no duplicate.

## Walkthrough

nums = [7, 2, 9, 2]. seen starts empty. 7 is new, seen = {7}. 2 is new, seen = {7, 2}. 9 is new, seen = {7, 2, 9}. The second 2 is already in the set, so return true without looking at any remaining elements (none here).

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Sorting then scanning adjacent pairs is O(n log n) time and can be O(1) extra space if you may overwrite the input. That is slower than hashing on average but avoids a linear-size set. `len(nums) != len(set(nums))` is the same idea in one expression; the explicit loop can return earlier.

## Edge Cases

- Single-element array: no pair exists, so false.
- All elements equal: true on the second element.
- No duplicates at all, including a strictly increasing sequence.
- Negatives and zeros mixed with positives; equality is by value, not magnitude.

## Common Mistakes

- Adding first and then checking membership, which always finds the value you just inserted.
- Using a list for 'seen' so each membership test is O(n) and the method becomes quadratic.
- Comparing only adjacent elements without sorting, which misses duplicates that are not neighbors.

## Interview Takeaway

Uniqueness is set membership: insert as you go, and a hit on an existing key is the duplicate.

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
