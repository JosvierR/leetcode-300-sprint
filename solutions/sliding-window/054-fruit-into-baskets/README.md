# 054. Fruit Into Baskets

LeetCode: https://leetcode.com/problems/fruit-into-baskets/

Difficulty: Medium

Pattern: Sliding Window

Personal Status: TODO

## Problem in Plain English

A row of trees is numbered by fruit type. You may pick from at most two types, but the trees you pick must form one contiguous segment. Return how many fruits that longest segment contains.

## Pattern Recognition

Longest window with at most 2 distinct keys. fruits[right] enters and its count rises. The window is invalid while len(counts) > 2. Then fruits[left] leaves until a type's count hits zero and that key is deleted, restoring exactly two types. Valid windows are scored by width after the shrink loop.

## Brute Force Approach

For every start, grow end while the set of types has size at most 2, then restart.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Slide right across the row, counting types in a map. Whenever a third type enters, advance left and drop counts until one type disappears from the map. The remaining window uses two baskets; record its length. left only moves forward.

## Why It Works

If three types are present, every subarray that still includes the leftmost fruit of the oldest type is invalid. Evicting from the left until a type vanishes is the unique minimal repair, and any longer valid stretch must start at or after that new left.

## Walkthrough

fruits = [1, 1, 2, 3, 2, 2]. 1 enters: {1:1}, valid, best=1. 1 enters: {1:2}, best=2. 2 enters: {1:2, 2:1}, best=3. 3 enters: three keys, invalid. Left 1 leaves (count 1), still three keys; next 1 leaves and type 1 is deleted. Window [2, 3], two keys. best stays 3. 2 enters: {2:2, 3:1}, best=3. 2 enters: {2:3, 3:1}, best=4. Answer 4 (types 3 and 2 at the tail).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

The same template with K = 2 is 'longest substring with at most K distinct characters'. Keep the map; only the invalid test len(counts) > K changes.

## Edge Cases

- One type only: pick the whole row.
- Exactly two types throughout: also the whole row.
- Every adjacent pair is a new type: answer 2.
- Empty input is not expected; a single tree returns 1.

## Common Mistakes

- Leaving a type in the map with count 0, so len(counts) stays too large and the window over-shrinks.
- Allowing three keys and only scoring when the third appears, missing the valid prefix.
- Resetting left all the way to right instead of sliding, which drops a still-valid tail.

## Interview Takeaway

At-most-K distinct is a window on a frequency map: a new key enters, evict left until a key leaves.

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
