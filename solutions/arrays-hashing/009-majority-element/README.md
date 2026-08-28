# 009. Majority Element

LeetCode: https://leetcode.com/problems/majority-element/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

The array is guaranteed to contain a majority value: one integer that appears more than n/2 times. Return that value. You do not have to verify the guarantee with a second pass.

## Pattern Recognition

Boyer-Moore voting. Maintain a candidate and a balance count. Equal values increment the count; other values decrement it. When the count hits zero, the next value becomes the new candidate. The majority cannot be fully cancelled by the rest of the array, so it is still standing at the end.

## Brute Force Approach

Count every value with a hash map and return the one whose count exceeds n/2. That is linear time but linear extra memory. Nested counting without a map is quadratic. Sorting and returning the middle element also works because the majority must occupy the median slot, at O(n log n) time.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Set count = 0. For each value, if count is 0, adopt it as candidate. Then add +1 if it matches the candidate, else -1. After one pass, return candidate. No map, no sort. Because a majority is promised, you skip the verification scan that would be required if the input might have no majority.

## Why It Works

Think of pairing: each time you see a non-candidate you 'spend' one previous candidate vote. If the candidate is not the majority, it will eventually be exhausted (count returns to 0) and a new candidate is chosen. The true majority appears more often than all other values combined, so it cannot be paired away completely. Any prefix that ends with count 0 has equal candidate vs rest in that prefix; the majority of the whole array still holds a majority in the remaining suffix, so the process is safe to restart. The final candidate is therefore the majority.

## Walkthrough

nums = [7, 7, 1, 7, 1, 7]. Start count=0. 7: adopt candidate=7, count=1. Next 7: match, count=2. 1: mismatch, count=1. 7: match, count=2. 1: mismatch, count=1. Last 7: match, count=2. Return 7. The two 1s cancelled two of the 7s but three 7s remain uncancelled.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Hash-map frequencies are the obvious O(n) time / O(n) space approach. Sorting and picking nums[n//2] uses the fact that the majority occupies the median. Bitwise majority (count 1-bits per bit position) also works for integers but is more code.

## Edge Cases

- n = 1: the only element is the majority.
- Majority is the first element and also fills the tail after some noise.
- Majority appears only in the second half: count will reset and then lock onto it.
- Negative numbers and zeros; voting compares by equality, not magnitude.

## Common Mistakes

- Using Boyer-Moore when a majority is not guaranteed, then returning a candidate without a confirming count pass.
- Resetting the candidate without resetting the idea of count==0, or incrementing on every element.
- Returning the count instead of the candidate.
- Assuming the majority is unique among modes when frequencies can tie below or at n/2 — the problem statement is what makes uniqueness true here.

## Interview Takeaway

A value that appears more than n/2 times survives a linear vote with O(1) memory: cancel mismatches, and whatever candidate is left is the majority.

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
