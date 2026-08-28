# 075. Next Greater Element I

LeetCode: https://leetcode.com/problems/next-greater-element-i/

Difficulty: Easy

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

nums1 is a subset of nums2, and nums2 has distinct values. For each value in nums1, find the first strictly larger value that appears to its right in nums2. If none, use -1.

## Pattern Recognition

Next greater element on nums2, stored in a map. Monotonic decreasing stack of values still waiting for a greater neighbor. A pop discovers that the current value is the next greater of the popped value.

## Brute Force Approach

For each nums1 value, locate it in nums2, then scan right. O(n * m).

### Complexity

Time: O(n * m)

Space: O(1)

## Optimal Approach

Scan nums2 once. Keep a decreasing stack. When the current value is greater than the top, pop and record current as that top's next greater. After the scan, leftover stack values have none. Then map each nums1 value through the dictionary, defaulting to -1.

## Why It Works

Because values are unique, a map from value to next greater is enough; we never need indices. The decreasing invariant means we only pop when we have found the nearest greater to the right: anything between was smaller and would have been a closer candidate if it were greater.

## Walkthrough

nums2 = [2, 5, 3, 6], nums1 = [3, 2]

- 2: push. stack=[2]
- 5: 2 < 5, pop 2, next[2]=5. push 5. stack=[5]
- 3: 5 < 3? no. push 3. stack=[5, 3]
- 6: 3 < 6, next[3]=6; 5 < 6, next[5]=6. stack=[6]

Lookup: 3 -> 6, 2 -> 5. Answer [6, 5]. 6 never popped, would be -1 if queried.

## Complexity

Time: O(n + m)

Space: O(n)

## Edge Cases

- nums1 equal to nums2.
- The last of nums2 is always -1.
- Strictly decreasing nums2: all -1.
- Single-element arrays.

## Common Mistakes

- Building next greater on nums1 instead of nums2.
- Returning the index instead of the value.
- Popping on <= when the problem asks for strictly greater.

## Interview Takeaway

Compute next greater on the long array with a decreasing stack, then answer queries from a map.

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
