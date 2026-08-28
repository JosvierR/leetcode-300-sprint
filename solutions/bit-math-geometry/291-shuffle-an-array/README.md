# 291. Shuffle an Array

LeetCode: https://leetcode.com/problems/shuffle-an-array/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Hold an array, return a new random permutation of it on shuffle, and restore the original order on reset. Each permutation of the current original should be equally likely. The constructor receives the original; later shuffles must not lose the ability to reset.

## Pattern Recognition

Fisher-Yates (Knuth) shuffle. Walk i from 0 to n-1 and swap nums[i] with a uniformly chosen index in [i, n-1]. That produces a uniform random permutation in place. Keep a copy of the constructor input so reset can clone it back.

## Brute Force Approach

Generate all n! permutations, store them, and pick one. Factorial time and space. Repeatedly sampling random indices without the suffix restriction also fails uniformity (some permutations would be more likely than others).

### Complexity

Time: O(n!)

Space: O(n!)

## Optimal Approach

Store original as a defensive copy. reset replaces nums with a fresh copy of original and returns it. shuffle runs Fisher-Yates on nums: at step i, j is drawn from randrange(i, n), then swap i with j. Return nums. Working on a copy of original at the start of shuffle is also fine; mutating the working array is enough if reset always recopies original.

## Why It Works

After i elements are fixed, every remaining value is equally likely to land at position i because j is uniform in the unfixed suffix. By induction, each of the n! permutations has probability 1/n!. Reset is independent of how many shuffles happened: original is never mutated. Copying in the constructor avoids aliasing the caller's list.

## Walkthrough

nums = [10, 20, 30]. Fisher-Yates on the working copy: i=0, suppose j=2, swap -> [30, 20, 10]. i=1, j=1, no change. i=2, j=2, done. reset recopies original -> [10, 20, 30]. A later shuffle starts from that restored array. The constructor copy is never mutated, so reset always matches the input given at construction.

## Complexity

Time: O(n) per shuffle/reset

Space: O(n)

## Alternative Approaches

`random.shuffle` on a copy of original is Fisher-Yates in the standard library. Implementing the loop by hand is what interviews usually want.

## Edge Cases

- Single-element array, shuffle is a no-op
- Array with duplicate values; permutations of positions still must be uniform
- reset after several shuffles must match the constructor input exactly
- Empty array if allowed

## Common Mistakes

- Drawing j from [0, n-1] instead of [i, n-1], which biases the distribution
- Mutating original so reset cannot recover the constructor input
- Returning the same list object the caller later mutates without copying in the constructor
- Using random.shuffle on original itself

## Interview Takeaway

Uniform shuffle is Fisher-Yates: swap i with a random index in the unfixed suffix, and keep an untouched original for reset.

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
