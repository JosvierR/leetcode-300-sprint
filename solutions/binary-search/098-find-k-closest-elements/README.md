# 098. Find K Closest Elements

LeetCode: https://leetcode.com/problems/find-k-closest-elements/

Difficulty: Medium

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

The array is sorted. Return the k closest values to x, in ascending order. If two values are equally far from x, the smaller one wins. The answer is always a contiguous window of the sorted array.

## Pattern Recognition

Binary search the window's starting index. Search space is starts in [0, n-k]. Predicate: the window beginning at mid is already too far left, i.e. arr[mid] is farther from x than arr[mid+k] (the element just after the window). Then any start <= mid is worse, so lo = mid + 1. Otherwise the start is at mid or left. Ties keep the left window because the problem prefers smaller values. Distance comparison is monotonic in the start index for a fixed window length on a sorted array.

## Brute Force Approach

For every index compute (abs(arr[i]-x), arr[i]), sort, take k, then sort those k again. Or two pointers from both ends, shrinking the farther endpoint until k remain.

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

Binary search the start. Compare x - arr[mid] with arr[mid+k] - x. Moving the window one step right replaces arr[mid] with arr[mid+k]. If that swap gets closer to x (or equally close but we still must move because the left was strictly worse), discard the current start. Copy out arr[lo:lo+k] at the end so the result stays sorted.

## Why It Works

The k closest elements in a sorted array form a contiguous segment. Among the n-k+1 candidate segments, as the start slides right the leftmost dropped value grows and the newly included value grows. There is a single crossover where the window becomes the closest; the inequality above finds that crossover. Preferring the left on equality matches the 'smaller value on a tie' rule.

## Walkthrough

arr = [1, 3, 5, 7, 9, 11], k = 3, x = 8. Starts 0..3. mid=1, compare x-arr[1]=5 vs arr[4]-x=1, 5>1 so lo=2. mid=2, x-arr[2]=3 vs arr[5]-x=3, not greater, hi=2. Window [5, 7, 9]. For x = 1 every comparison keeps hi sliding to 0, window [1, 3, 5].

## Complexity

Time: O(log(n-k) + k)

Space: O(k)

## Alternative Approaches

Two pointers: lo=0, hi=n-1, while hi-lo+1 > k drop the farther end (drop hi on a tie). O(n) time, slightly easier to write.

## Edge Cases

- x smaller than arr[0] or larger than arr[-1] (window sticks to that end)
- k == n (the whole array)
- k == 1 (the closest single element, left on ties)
- Duplicates around x

## Common Mistakes

- Using abs() on both sides in a way that breaks the tie-to-the-left rule
- Binary searching for x then expanding with two pointers without handling the expansion cost carefully (still correct, different code)
- Returning unsorted closest values

## Interview Takeaway

k closest in a sorted array is a sliding window of length k; binary search its start by comparing the two elements that would enter and leave.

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
