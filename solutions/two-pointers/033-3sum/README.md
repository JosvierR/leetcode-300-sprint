# 033. 3Sum

LeetCode: https://leetcode.com/problems/3sum/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Find every unique triplet of values from the array that add to zero. Order inside a triplet does not matter, and the same three numbers must not appear twice in the output even if they came from different index combinations. Values may be reused across different triplets, but not inside one triplet from the same index.

## Pattern Recognition

Fix one number, then the remaining problem is Two Sum on a sorted suffix. Sorting is what makes both the two-pointer search and duplicate-skipping cheap. Without a sort you would need a hash set of frozen triplets and still risk O(n^2) extra work to uniquify.

## Brute Force Approach

Three nested loops over distinct indices, insert each sorted triple into a set. Correct uniqueness, cubic time, and a lot of hashing. Interviewers treat this as the 'I have not used the sort' answer.

### Complexity

Time: O(n^3)

Space: O(n)

## Optimal Approach

Sort. For each index i as the first member of the triple, skip i if it repeats the previous first member, and stop early if nums[i] is already positive (the rest of a nondecreasing array cannot sum to zero with it). Then run Two Sum II on the open interval (i, n): left = i+1, right = n-1, looking for -nums[i]. When a zero sum is found, record it and hop both pointers over any identical neighbors so the next pair is a new combination.

## Why It Works

After sorting, identical values sit in a contiguous block. Emitting a triple only when i, left, and right each take the first (or next distinct) occurrence in their block produces each unordered triple once. The two-pointer inner loop is valid for the same discard reason as Two Sum II: the suffix is sorted. Fixing i in increasing order also means every triple is generated with its smallest value in the i slot, which is another way of seeing uniqueness.

## Walkthrough

nums = [-5, -2, -1, 0, 1, 3, 4], already sorted. i=-5: search for 5 with left=-2, right=4. Sums: -2+4=2 < 5, left to -1; -1+4=3 < 5, left to 0; 0+4=4 < 5, left to 1; 1+4=5, record [-5, 1, 4]. Pointers meet. i=-2: search for 2. left=-1, right=4 → 3 > 2, right to 3; -1+3=2, record [-2, -1, 3]. Skip nothing (neighbors differ). left=0, right=1 → 0+1=1 < 2, left collides with right. i=-1: search for 1. left=0, right=4 → 4 > 1, right slides to 1; 0+1=1, record [-1, 0, 1]. i=0 is nonnegative and remaining values are nonnegative, so further i cannot form a zero sum. Result: the three triples.

## Complexity

Time: O(n^2)

Space: O(1)

## Alternative Approaches

For each i, put the suffix into a hash set and look up -(nums[i]+nums[j]) while scanning j. Still O(n^2) time but O(n) extra space, and uniqueness is messier. The two-pointer version is the one to write in an interview.

## Edge Cases

- Fewer than three numbers: empty result
- All zeros: a single [0, 0, 0] if length >= 3
- No triple sums to zero
- Many duplicates of the same value that must collapse to one output triple
- Triples that share two values but differ in the third

## Common Mistakes

- Forgetting to skip duplicate i, left, or right and returning permutations as distinct
- Using left = i instead of i+1 and reusing the same index
- Skipping duplicates before recording a hit, which can skip the only copy you need
- Not sorting first and then trying to unique with a set of lists (lists are unhashable)

## Interview Takeaway

k-sum on an unsorted array becomes sort once, then nested two-pointer Two Sum, with an explicit skip over equal neighbors at every fixed index.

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
