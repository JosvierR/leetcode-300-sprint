# 005. Top K Frequent Elements

LeetCode: https://leetcode.com/problems/top-k-frequent-elements/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

From an integer array, return k distinct values that appear most often. If several values share a frequency, any of them may be chosen as long as you return k values overall. The k answers may appear in any order.

## Pattern Recognition

Frequency map plus bucket sort on the counts. A value's frequency is an integer between 1 and n inclusive, so you can place each distinct value into bucket[frequency] and then read buckets from n down to 1 until you have collected k values. That replaces a heap's log n with array indexing.

## Brute Force Approach

Count occurrences of every distinct value (a map or nested scans), put the (value, count) pairs in a list, and sort that list by count descending. Take the first k values. Sorting u distinct items is O(u log u), which is fine for small u but slower than linear when u is Theta(n).

### Complexity

Time: O(n log n)

Space: O(n)

## Optimal Approach

First pass: count each value in a hash map. Frequencies cannot exceed n, so allocate n+1 empty lists (index = frequency). Put every distinct value into buckets[its count]. Then walk frequency from n down to 1, appending the values in each bucket onto the answer. Stop as soon as the answer has k elements. Empty buckets are skipped automatically.

## Why It Works

After counting, the problem is 'select k items with the largest integer keys in 1..n'. Those keys live in a tiny range, so counting/bucket sort is linear in n plus the number of distinct values. You never sort the original array and you never pay log n per value. The invariant while scanning downward is that every value already appended is at least as frequent as anything still unread. Because the problem does not require a particular tie-break, dumping a whole bucket in list order is allowed until you hit k.

## Walkthrough

nums = [4, 4, 1, 4, 2, 2, 3], k = 2. Counts: 4 appears 3 times, 2 appears 2, 1 and 3 appear once. buckets[1] = [1, 3], buckets[2] = [2], buckets[3] = [4]. Start at frequency 3: take 4, result = [4]. Frequency 2: take 2, result = [4, 2] and size hits k, so return [4, 2]. The singleton bucket is never read.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

A min-heap of size k of (frequency, value) is the usual interview alternative: O(n log k) after counting. Quickselect on the unique values by frequency is average O(n) but worst-case quadratic unless you add safeguards. Full sort of the unique counts is O(n + u log u) and is what people write if they do not remember buckets.

## Edge Cases

- k equals the number of distinct values: return all of them (the whole array's unique set).
- k = 1: only the mode; several modes may exist if frequencies tie at the top.
- Every value unique and k > 1: all frequencies are 1, so the first k distinct values from bucket 1 are a valid answer.
- One value occupies the entire array: that value is the only occupant of bucket n.

## Common Mistakes

- Allocating only max(freq) buckets incorrectly, or size n instead of n+1, so frequency n is out of range.
- Sorting the original array instead of grouping by frequency; equal values are not the same as frequent values when they are not contiguous after a bad sort key.
- Using a max-heap of all n elements rather than a min-heap of size k, or thinking the heap is required for O(n) time.
- Returning frequencies instead of the values, or returning more than k items by flushing a whole bucket past the quota.

## Interview Takeaway

When the score you sort by is an integer in 1..n, bucket by that score and scan from the high end instead of using a heap.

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
