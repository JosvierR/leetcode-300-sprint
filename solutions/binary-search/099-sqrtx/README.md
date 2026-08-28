# 099. Sqrt(x)

LeetCode: https://leetcode.com/problems/sqrtx/

Difficulty: Easy

Pattern: Binary Search

Personal Status: TODO

## Problem in Plain English

Compute the integer square root of a nonnegative integer x: the largest integer whose square is still <= x. No floating-point sqrt.

## Pattern Recognition

Binary search on the integer answer. Search space is [1, x//2] for x >= 2 (because (x//2 + 1)^2 > x for x >= 2). Predicate: mid*mid <= x. That stays true for a prefix of the integers and then flips false, so it is monotonic. The last true mid is hi after a closed search that moves lo past the root.

## Brute Force Approach

Increment i from 0 until (i+1)^2 > x. Linear in sqrt(x).

### Complexity

Time: O(sqrt(x))

Space: O(1)

## Optimal Approach

Closed binary search. Compare mid*mid to x (Python integers do not overflow). Equal: return mid. Too small: the root is larger. Too big: the root is smaller. When the interval empties, hi is the greatest integer that passed the <= test.

## Why It Works

Squares are strictly increasing on nonnegative integers, so there is a unique boundary between i^2 <= x and (i+1)^2 > x. Binary search finds that boundary without scanning.

## Walkthrough

x = 27. lo=1, hi=13. mid=7, 49>27, hi=6. mid=3, 9<27, lo=4. mid=5, 25<27, lo=6. mid=6, 36>27, hi=5. lo>hi, return 5 because 5^2=25 <= 27 < 36. For x = 16, some mid hits 4 exactly and returns early. For x = 0 or 1 the fast path returns x.

## Complexity

Time: O(log x)

Space: O(1)

## Alternative Approaches

Newton iteration on integers also converges quickly; binary search is easier to prove in an interview.

## Edge Cases

- x == 0 and x == 1
- Perfect squares
- Large x near 2^31 - 1 if you port the code to a fixed-width language (use mid <= x // mid instead of mid*mid)

## Common Mistakes

- Returning lo after the loop; lo has stepped to the first integer whose square exceeds x
- Setting hi = x, which still works but wastes probes on huge mid values whose squares immediately overshoot
- Using float math and flooring, which fails for large x

## Interview Takeaway

Integer sqrt is a bound search for the last value whose square does not exceed x.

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
