# 045. 4Sum

LeetCode: https://leetcode.com/problems/4sum/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Find every unique quadruplet of values that add to a given target. Indices must be distinct; the same four numbers in a different order are the same quadruplet. The array is not sorted on input. Python integers do not overflow, so the sum can be written directly.

## Pattern Recognition

General k-sum: sort, then nest k-2 loops that fix prefixes, and finish with the Two Sum II two-pointer scan. 4Sum is two nested fixed indices plus that inner pair search. Duplicate skipping at i, j, left, and right is the same discipline as 3Sum, one level deeper.

## Brute Force Approach

Four nested loops over distinct indices and a set of sorted tuples. O(n^4) and painful uniqueness. Useful only as the correctness spec.

### Complexity

Time: O(n^4)

Space: O(n)

## Optimal Approach

Sort. Outer i from 0 to n-4, skip if nums[i] repeats nums[i-1]. Inner j from i+1 to n-3, skip if j is not the first index after i and nums[j] repeats nums[j-1]. Then two pointers on (j+1, n-1) looking for target - nums[i] - nums[j]. On a hit, record the four values, move both pointers, and hop over equal neighbors. On a miss, move left up if the sum is short, right down if it is large.

## Why It Works

Sorting gives a monotonic inner range, so two pointers find all pairs that complete a fixed (i, j) in linear time. Emitting quadruplets in nondecreasing index order of a sorted array, and skipping any index that repeats the previous choice at that nesting level, yields each multiset of four values once. Python's unlimited ints mean we do not need a wider type for the four-way add; in Java or C++ that sum would be a long.

## Walkthrough

nums = [2, 1, 0, -1, -2, 3, -3], target = 0. Sorted [-3, -2, -1, 0, 1, 2, 3]. i=-3, j=-2: need 5. Inner sums climb -1+3, 0+3, 1+3, then 2+3=5, record [-3,-2,2,3] and the pointers meet. i=-3, j=-1: need 4. 0+3=3, then 1+3=4, record [-3,-1,1,3]; after the hop the pointers meet. i=-3, j=0: need 3. 1+3=4 too big, 1+2=3, record [-3,0,1,2]. i=-2, j=-1: need 3. 0+3=3 records [-2,-1,0,3], then 1+2=3 records [-2,-1,1,2]. Later prefixes miss or duplicate. Five unique quadruplets.

## Complexity

Time: O(n^3)

Space: O(1)

## Alternative Approaches

A hash set of pairs for the last two numbers is possible but uses extra memory and makes uniqueness harder. For a general k-sum, recurse: fix one value, solve (k-1)-sum on the suffix, and bottom out at two pointers when k == 2.

## Edge Cases

- Fewer than four numbers: empty result
- All zeros with target 0: a single [0,0,0,0] if length >= 4
- Target far below the four smallest or far above the four largest: empty after sort
- Duplicates that would otherwise emit the same quadruplet many times
- Mix of large positives and negatives whose partial sums look tempting but miss

## Common Mistakes

- Skipping j with `if nums[j] == nums[j-1]` even when j == i+1, which drops a legal pair of equal values such as two zeros
- Reusing an index by starting left at j instead of j+1
- Worrying about 32-bit overflow in Python and complicating the sum
- Sorting each recorded quadruplet at the end instead of skipping dups during the scan

## Interview Takeaway

4Sum is 3Sum with one extra fixed index: sort, skip duplicates at every level, and finish with two pointers. Python needs no overflow dance.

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
