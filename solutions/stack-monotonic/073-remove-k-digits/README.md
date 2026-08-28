# 073. Remove K Digits

LeetCode: https://leetcode.com/problems/remove-k-digits/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Delete exactly k digits from a number given as a string so the remaining digits stay in order and form the smallest possible integer. Leading zeros in the result collapse, and an empty remainder is '0'.

## Pattern Recognition

Monotonic increasing stack of digits. A descent (a larger digit followed by a smaller one) is a place where removing the peak shrinks the number the most at that significance.

## Brute Force Approach

Try every subset of k deletions, compare the remaining strings. C(n, k) candidates.

### Complexity

Time: O(C(n, k) * n)

Space: O(n)

## Optimal Approach

Scan left to right, building an increasing digit stack. While we still have deletions and the top digit is greater than the current digit, pop the top (remove that peak) and spend one deletion. Then push the current digit. If deletions remain after the scan, the digits are non-decreasing, so the largest values sit at the end: drop the last k digits. Strip leading zeros; if nothing remains, return '0'.

## Why It Works

The leftmost position where a digit is greater than a later digit is the highest-place-value improvement you can make with one deletion. The stack invariant 'digits never decrease' means every remaining inversion has been removed as far as k allows. Pops discover a previous digit that is a local left peak relative to the new smaller digit.

## Walkthrough

num = '4312', k = 2

- '4': stack=['4']
- '3': 4 > 3, pop 4, k=1. push 3. stack=['3']
- '1': 3 > 1, pop 3, k=0. push 1. stack=['1']
- '2': k=0, just push. stack=['1','2']

'12'. The two pops removed the high place-value peaks 4 and 3. If the input were already increasing, say '1234' k=2, the loop never pops and we slice off '3' and '4' -> '12'.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- k equals the length: answer is '0'.
- Leading zeros after deletion: '10200' k=1 -> '200'.
- Already the smallest increasing number: delete from the tail.
- All zeros.

## Common Mistakes

- Returning an empty string instead of '0'.
- Not stripping leading zeros.
- Forgetting to spend leftover k on the suffix.
- Using >= and removing a needed equal digit that does not improve the number (usually you only pop on strict '>').

## Interview Takeaway

Delete left peaks to keep digits increasing; leftover deletions eat the suffix; then strip zeros.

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
