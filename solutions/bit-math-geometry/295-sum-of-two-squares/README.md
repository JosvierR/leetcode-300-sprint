# 295. Sum of Two Squares

LeetCode: https://leetcode.com/problems/sum-of-square-numbers/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Decide whether a non-negative integer c is a sum of two squares of integers, including 0. Order does not matter and a square may be used twice (1^2 + 1^2 = 2).

## Pattern Recognition

Two pointers on the monotone sequence of squares. Candidates for the smaller root start at 0; the larger root starts at floor(sqrt(c)). The pair-sum of squares is increasing in lo and decreasing in hi, so the usual sorted two-sum move applies.

## Brute Force Approach

For a from 0 to sqrt(c), test whether c - a*a is a perfect square by an inner loop or a floating sqrt-and-square check. The inner loop is quadratic in sqrt(c); the sqrt check is acceptable but needs care with floating error on large c.

### Complexity

Time: O(c)

Space: O(1)

## Optimal Approach

Set lo = 0 and hi = floor(sqrt(c)). While lo <= hi, compare lo^2 + hi^2 to c. Equal: return True. Too small: increment lo (need a larger small square). Too big: decrement hi. If the pointers cross, no pair exists. Using integer arithmetic for the sum avoids float error; hi can be computed with int(c**0.5) or a small integer sqrt loop.

## Why It Works

If a solution a^2 + b^2 = c with 0 <= a <= b exists, then b <= sqrt(c). The pointer pair (lo, hi) starts at the extreme corners of that triangle. When the sum is short, every remaining pair with this hi and a smaller lo is even shorter, so lo must grow. When the sum is long, this lo with any larger hi is even longer, so hi must shrink. The invariant is: if a solution remains, it still sits in [lo, hi].

## Walkthrough

c = 50. hi = 7 because 7^2=49. lo=0, 0+49=49 < 50, lo=1. 1+49=50, True (1^2 + 7^2). c = 3: hi=1, 0+1=1 < 3, lo=1, 1+1=2 < 3, lo=2 > hi, False. c = 0: lo=hi=0, 0+0=0, True.

## Complexity

Time: O(sqrt(c))

Space: O(1)

## Alternative Approaches

Fermat's theorem on sums of two squares: c is a sum of two squares iff every prime of the form 4k+3 has even exponent in c. Factoring c is another O(sqrt(c)) method and is worth mentioning; the two-pointer scan is easier to implement correctly in an interview.

## Edge Cases

- c = 0, 0^2 + 0^2
- c perfect square, a = 0 and b = sqrt(c)
- c = 2, 1^2 + 1^2
- Large c near 2^31 - 1, where lo*lo + hi*hi must not overflow in fixed-width languages (Python is fine)

## Common Mistakes

- Using lo < hi and missing a = b cases such as 2 = 1+1
- Computing hi with float sqrt and rounding the wrong way so 50's 7 becomes 6
- Checking only a from 0 to sqrt(c/2) but dropping the a = 0 column
- Overflowing 32-bit multiplication when squaring hi

## Interview Takeaway

Sum of two squares is two-sum on the sorted list of squares, pointers at 0 and floor(sqrt(c)).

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
