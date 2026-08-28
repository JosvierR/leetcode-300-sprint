# 278. Plus One

LeetCode: https://leetcode.com/problems/plus-one/

Difficulty: Easy

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

digits is the decimal representation of a non-negative integer, most significant digit first. Add one to that integer and return the new digit list.

## Pattern Recognition

Carry propagation from the least significant end. As long as a digit is 9, it becomes 0 and the carry continues left. The first digit smaller than 9 absorbs the +1 and you can stop. If every digit was 9, the result is a 1 followed by n zeros.

## Brute Force Approach

Join the digits into an integer, add one, convert back to a list. Fine for tiny n, not the intended digit-wise lesson.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Scan from the last index toward 0. If digits[i] is not 9, increment it and return the same list. If it is 9, write 0 and keep going. If the loop finishes, every digit overflowed: return [1] concatenated with the all-zero list.

## Why It Works

Adding one only disturbs a suffix of nines plus the digit just left of that suffix. All less-significant 9s turn into 0s (the carry), and that next digit increases by 1. A full string of 9s is the special case that grows the length by one.

## Walkthrough

digits = [1, 9, 9]. i=2, 9 → write 0. i=1, 9 → write 0. i=0, 1 < 9 → write 2. Return [2, 0, 0]. For [9, 9], both become 0 and the loop ends, so return [1, 0, 0].

## Complexity

Time: O(n)

Space: O(1) extra, O(n) if a new leading 1 is allocated

## Edge Cases

- A single [0] becomes [1]
- No 9s, only the last digit changes
- All 9s, length grows

## Common Mistakes

- Building the answer from scratch on every call even when you can mutate and return early
- Inserting 1 at the front with insert(0, 1) without realizing the rest are already zeros
- Stopping after the first 9 instead of continuing the carry

## Interview Takeaway

Plus-one is a carry walk from the right: increment the first non-nine, zero the nines, or prepend 1 if they were all nines.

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
