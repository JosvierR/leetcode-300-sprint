# 087. Median of Two Sorted Arrays

LeetCode: https://leetcode.com/problems/median-of-two-sorted-arrays/

Difficulty: Hard

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Given two already-sorted arrays, return the median of the sequence you would get by merging them. The merged length may be odd or even. The arrays can be different lengths, and one of them may be empty, but together they contain at least one number. The required time bound is logarithmic in the combined length, so you cannot afford a full merge.

## Pattern Recognition

Binary search a partition of the smaller array. Search space is how many elements cut1 from nums1 go to the left half of the virtual merge; cut2 = left_count - cut1 comes from nums2, with left_count = (m+n+1)//2 so the left half is never smaller than the right. Predicate: the partition is valid when max(left) <= min(right), i.e. nums1[cut1-1] <= nums2[cut2] and nums2[cut2-1] <= nums1[cut1], using +/- inf for empty sides. If nums1's left is too large, cut1 must shrink; if nums1's right is too small, cut1 must grow. That comparison is monotonic in cut1 because both arrays are sorted. Always search on the shorter array so cut2 stays inside the longer one.

## Brute Force Approach

Merge the two arrays with two pointers into a new list of size m+n, then pick the middle one or two values. Simple, linear, extra memory.

### Complexity

Time: O(m+n)

Space: O(m+n)

## Optimal Approach

Force nums1 to be the shorter array. Binary search cut1 from 0 through m. Derive cut2 so the left side always has left_count elements. Read the four border values with sentinels for the edges of each array. A valid cut yields the median immediately: the larger of the two left borders if m+n is odd, otherwise the average of that value and the smaller of the two right borders. An invalid cut moves hi left when a_left > b_right (took too many from nums1) and lo right otherwise.

## Why It Works

The median only cares about the two (or one) middle positions of the merged order statistics. Any split that puts the same number of elements on the left as a true merge would, and keeps every left element <= every right element, has identified those middle values without merging. Sortedness means that if you took too many from nums1, every larger cut1 is also too large, so binary search is valid. Searching the shorter array guarantees cut2 is in [0, n]: left_count is at most n (because m <= n implies (m+n+1)//2 <= n) and at least left_count - m >= 0.

## Walkthrough

nums1 = [0, 2, 9], nums2 = [1, 4, 8, 12]. Combined length 7 is odd, so left_count=4. Try cut1=1, cut2=3: left borders 0 and 8, right borders 2 and 12. 8 > 2, so nums1 contributed too few: lo=2. Try cut1=2, cut2=2: left borders 2 and 4, right borders 9 and 8. Both 2 <= 8 and 4 <= 9, so the cut is valid. Odd length => median is max(2, 4) = 4, the 4th value of [0,1,2,4,8,9,12]. Empty nums1 with nums2 = [5, 6]: cut1=0, cut2=1, odd median is 5.

## Complexity

Time: O(log(min(m, n)))

Space: O(1)

## Alternative Approaches

A k-th-element recursive shrink (discard half of one array per step) also hits O(log(m+n)). The partition formulation above is the usual interview version.

## Edge Cases

- One array empty; the median is taken entirely from the other
- All of nums1 belongs on the left (cut1 = m) or none of it (cut1 = 0)
- Even combined length requiring an average of two borders
- Duplicate values sitting on both sides of the cut

## Common Mistakes

- Binary searching the longer array, which can make cut2 negative or past n
- Using left_count = (m+n)//2 without the +1, so an odd-length median lands on the right half
- Forgetting sentinels and indexing nums1[-1] or nums1[m] at the edges
- Moving lo/hi in the wrong direction when a_left > b_right

## Interview Takeaway

Median of two sorted arrays is a partition search on the shorter array: keep left_count elements on the left and nudge the cut until both inner borders are ordered.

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
