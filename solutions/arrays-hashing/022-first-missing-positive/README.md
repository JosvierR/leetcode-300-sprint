# 022. First Missing Positive

LeetCode: https://leetcode.com/problems/first-missing-positive/

Difficulty: Hard

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

You are given an unsorted array of integers that may include negatives, zeros, and numbers larger than the length. Return the smallest positive integer that does not appear. The hitch is to do it in linear time and constant extra memory, so you cannot allocate a boolean set of seen positives.

## Pattern Recognition

The answer is in 1..n+1. That bounded range is the permission to use the array itself as a hash table of presence. Ignore anything outside 1..n, then mark index value-1 to record that value was seen. The first unmarked index is the missing positive.

## Brute Force Approach

Sort, then scan for the first gap in the positive run, skipping non-positives. That is n log n. A hash set of all positives is linear time but linear extra space, which the constraints forbid.

### Complexity

Time: O(n log n)

Space: O(1)

## Optimal Approach

Let n = len(nums). First rewrite every non-positive and every value > n to the sentinel n+1; those cannot be the answer's witnesses inside the array. Then, for each remaining value v, if 1 <= abs(v) <= n, mark index abs(v)-1 by making that cell negative (use -abs so a duplicate mark stays negative). Finally scan left to right: the first positive cell means that index+1 was never seen. If every cell is marked, the missing value is n+1.

## Why It Works

For an array of length n, if every integer in 1..n appears, the missing positive is n+1. Otherwise it is the smallest hole in 1..n. So only n bits of presence matter. Sign-flipping cell i encodes 'i+1 was present' without a second array. Values <= 0 or > n are noise: they are not keys in that table, and leaving them in place would either skip a valid slot or write out of range, which is why they are replaced first. abs() lets a cell serve as both a key (its magnitude) and a mark (its sign).

## Walkthrough

nums = [2, -3, 2, 1, 5], n = 5. Rewrite non-positives and >5: -3 becomes 6, giving [2, 6, 2, 1, 5]. Mark 2 -> index 1 becomes -6. 6 is out of range. 2 again, index 1 stays negative. 1 -> index 0 becomes -2. 5 -> index 4 becomes -5. Array is now [-2, -6, 2, 1, -5]. Index 2 is still positive, so 3 was never seen. Return 3.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Cyclic sort: while nums[i] is in 1..n and not already at index nums[i]-1, swap it there. Then the first index whose value is not i+1 is the answer. Same bounds, more swapping, same O(1) extra space.

## Edge Cases

- Array of all non-positives, answer 1
- Already a permutation of 1..n, answer n+1
- 1 missing but 2..n present
- Duplicates of a valid number mixed with large values
- A single element 1 (answer 2) or a single element 7 (answer 1)

## Common Mistakes

- Hashing seen values and claiming O(1) space
- Marking without converting non-positives first, so a negative key looks already marked
- Writing nums[value] instead of nums[value-1], off by one
- Using -nums[index] instead of -abs(...), which flips a duplicate back to positive
- Forgetting the n+1 fallback when 1..n are all present

## Interview Takeaway

First missing positive lives in 1..n+1: treat the array as a sign-bit presence map and ignore everything outside that range.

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
