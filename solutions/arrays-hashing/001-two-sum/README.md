# 001. Two Sum

LeetCode: https://leetcode.com/problems/two-sum/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

You are given an integer array and a target sum. Return the indices of two different positions whose values add to that target. Exactly one pair works, and you may not reuse the same index.

## Pattern Recognition

One-pass hash map of value to index. For the number at the current index, the other addend is fully determined: target minus the current value. If that complement was already seen, its stored index plus the current index is the answer. Otherwise store the current value so a later element can find it.

## Brute Force Approach

Check every pair of distinct indices with nested loops and return the first pair whose values sum to the target. That is correct but quadratic, and it does extra work because each inner scan forgets everything already observed about the left prefix.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Walk the array once. Keep a dictionary mapping each previously seen value to the index where it appeared. At index i with value x, look up target - x. If that key exists, return the stored index and i. If not, record x -> i and continue. Checking before inserting is what prevents using the same index twice, including the case where 2x equals the target and the value appears only once.

## Why It Works

After processing the prefix nums[0..i-1], the map holds every value in that prefix and one index for each. The complementary partner of nums[i], if it exists at all in a valid pair involving i, must sit in that prefix: later elements have not been considered yet, and the problem guarantees a unique pair so you will hit it when the later of the two indices is visited. The map lookup is O(1) average, so the whole scan is linear.

## Walkthrough

nums = [8, 3, 5, 11], target = 14. Start with an empty map. Index 0 holds 8; complement 6 is absent, so store 8->0. Index 1 holds 3; complement 11 is absent, store 3->1. Index 2 holds 5; complement 9 is absent, store 5->2. Index 3 holds 11; complement 3 is already at index 1. Return [1, 3] because 3 + 11 = 14.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Sorting plus two pointers finds the two values in O(n log n) but loses original indices unless you store (value, index) pairs and sort those. A nested-loop scan is simpler to write under time pressure but will not pass large n.

## Edge Cases

- The pair uses the first and last elements.
- Two identical values at different indices sum to the target, e.g. [4, 4] and target 8.
- Negative numbers and zeros; the complement formula still holds.
- The needed complement appears earlier as a duplicate-overwritten key: storing the latest index is fine because any valid pair is accepted.

## Common Mistakes

- Inserting the current value before looking up the complement, which can pair an index with itself when 2 * nums[i] == target.
- Returning the values instead of their indices.
- Building the full map first, then searching, which fails the same-index case unless you special-case it.
- Assuming the array is sorted and switching to two pointers without sorting (that would destroy original indices).

## Interview Takeaway

When a second value is determined by the first, remember every earlier value in a hash map so the partner is an O(1) lookup instead of another scan.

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
