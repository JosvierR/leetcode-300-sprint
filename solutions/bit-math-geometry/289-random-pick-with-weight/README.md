# 289. Random Pick with Weight

LeetCode: https://leetcode.com/problems/random-pick-with-weight/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

You are given positive integer weights. Each call to pickIndex should return an index i with probability proportional to w[i]. Construction can preprocess; picks will be called many times, so each pick should be fast.

## Pattern Recognition

Turn weights into a cumulative distribution, then sample a uniform integer in [1, total] and binary-search the first prefix that is at least that sample. Prefix sums convert relative weights into contiguous ranges on the number line; lower-bound search maps a dart throw onto an index.

## Brute Force Approach

On every pick, walk the array, subtracting weights from a random integer, or build a giant list that repeats each index w[i] times and choose uniformly. The expanded list uses space equal to the sum of weights, which can be huge.

### Complexity

Time: O(n) per pick

Space: O(sum(w))

## Optimal Approach

In __init__, build prefix[i] = w[0] + ... + w[i] and store total = prefix[-1]. On pickIndex, draw target uniformly from 1 through total. Binary-search for the leftmost index whose prefix is >= target (standard lower bound: if prefix[mid] < target, discard mid and the left; else shrink hi to mid). That index is the sampled bucket.

## Why It Works

Index i owns the half-open integer range (prefix[i-1], prefix[i]] with prefix[-1] treated as 0. Those ranges partition 1..total and have lengths w[i], so a uniform target lands in i with probability w[i] / total. Prefix is strictly increasing (weights are positive), so the lower bound is unique and binary search is valid.

## Walkthrough

w = [1, 3, 2] gives prefix [1, 4, 6], total 6. Target 1 maps to index 0. Targets 2, 3, 4 map to index 1 (first prefix >= target is 4). Targets 5, 6 map to index 2. Search for target 4: lo=0, hi=2, mid=1, prefix[1]=4 is not < 4 so hi=1; mid=0, prefix[0]=1 < 4 so lo=1; lo==hi==1.

## Complexity

Time: O(n) build, O(log n) per pick

Space: O(n)

## Alternative Approaches

`bisect.bisect_left(self.prefix, target)` is the same lower bound. Alias sampling builds two tables and then picks in O(1), which is overkill unless pick volume is extreme.

## Edge Cases

- Single weight, pickIndex always returns 0
- A very large weight next to a weight of 1, so the distribution is skewed
- Many picks; the RNG must be independent each call

## Common Mistakes

- Sampling 0..total-1 but comparing against inclusive prefixes that start at w[0], off by one
- Upper-bound vs lower-bound mixup: using prefix[mid] <= target and moving lo the wrong way
- Linear scan after paying for prefix sums, which wastes the preprocessing
- Mutating the weight array in place when the caller still needs it

## Interview Takeaway

Weighted random index: prefix sums make ranges, then lower-bound binary search maps a uniform dart onto those ranges.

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
