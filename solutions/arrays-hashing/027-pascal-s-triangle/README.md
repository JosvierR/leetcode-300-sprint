# 027. Pascal's Triangle

LeetCode: https://leetcode.com/problems/pascals-triangle/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Build the first numRows rows of Pascal's triangle. Row 0 is [1]. Every later row starts and ends with 1, and each interior entry is the sum of the two entries above it in the previous row.

## Pattern Recognition

Dynamic programming on a jagged list: row k is determined entirely by row k-1. You never need binomial formulas or factorials. Map adjacent pairs of the previous row to the interior of the next.

## Brute Force Approach

Compute each entry independently as C(r, c) = r! / (c! (r-c)!). Factorials overflow naive integers in some languages and recompute overlapping work. Additive construction from the previous row is both safer and the definition of the triangle.

### Complexity

Time: O(numRows^3)

Space: O(numRows^2)

## Optimal Approach

Start with triangle = [[1]]. Repeat numRows-1 times: take previous = triangle[-1], build row = [1], then for each adjacent pair in previous append their sum, then append a closing 1. Push row. The newest row is always one longer than the previous.

## Why It Works

Pascal's identity C(r, c) = C(r-1, c-1) + C(r-1, c) is exactly 'two parents above'. The sentinels C(r, 0) = C(r, r) = 1 are the explicit 1s at both ends, so they do not need parents. Building left to right from an immutable previous row avoids reading a cell you have already overwritten, which is the usual bug in in-place variants.

## Walkthrough

numRows = 5. Seed [[1]]. From [1] the only new row is [1, 1]. From [1, 1] the interior pair sums to 2, giving [1, 2, 1]. From that, pairs 1+2 and 2+1 give [1, 3, 3, 1]. Next pairs 1+3, 3+3, 3+1 give [1, 4, 6, 4, 1]. Five rows, done.

## Complexity

Time: O(numRows^2)

Space: O(numRows^2)

## Alternative Approaches

In-place rolling row: start [1], then from the right insert sums so you do not clobber parents. Good for the 'return only row k' sibling problem; here you need every row anyway.

## Edge Cases

- numRows = 1, just [[1]]
- numRows = 2, [[1], [1, 1]]
- Larger n where interior values grow quickly (Python ints are fine)
- The middle of an even-length row vs an odd-length row

## Common Mistakes

- Using one shared row object and appending it repeatedly, so every row alias-mutates
- Summing previous[i] with previous[i] instead of the neighbor
- Forgetting the closing 1, which shortens every row
- Starting the loop at numRows instead of numRows-1 and producing an extra row

## Interview Takeaway

Pascal's triangle is previous-row DP: bookend 1s, interior sums of adjacent parents.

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
