# 015. Happy Number

LeetCode: https://leetcode.com/problems/happy-number/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Replace a positive integer by the sum of the squares of its decimal digits, and repeat. If you ever reach 1, the number is happy. If the process loops without hitting 1, it is not.

## Pattern Recognition

Hash set of previously seen sums. Each step is a deterministic function f(n) = sum of squared digits. The sequence either reaches 1 or enters a cycle of unhappy numbers. Recording every value you have already processed detects that cycle the moment a sum repeats.

## Brute Force Approach

Iterate f without storing history, and stop after an arbitrary large number of steps. That can loop forever on unhappy inputs if the cap is missing, or it can mis-classify a slow happy number if the cap is too small. Storing seen values is the reliable brute-turned-optimal.

### Complexity

Time: O(log n)

Space: O(1)

## Optimal Approach

seen starts empty. While n is not 1 and n is not in seen, add n to seen, then replace n by the sum of squares of its digits (n % 10 and n //= 10). After the loop, return whether n == 1. If you left because n was already in seen, you found a cycle and the number is unhappy.

## Why It Works

f maps positive integers to a strictly smaller range once n has more than a couple of digits: a d-digit number maps to at most 81d, which has fewer digits for large n. So after a short prefix the state space is tiny (in practice, values quickly fall below a few hundred). A finite directed graph on those states means every path hits a cycle. There is a unique cycle that contains 1, namely the fixed point 1 itself, and another well-known cycle starting at 4. The seen set is Floyd's idea without two pointers: repeat visit => cycle, and if that repeated value is not 1 you are on the unhappy cycle. Digit extraction is O(number of digits) per step.

## Walkthrough

n = 82. seen empty. 82 is new; 8^2 + 2^2 = 64+4 = 68. 68 is new; 36+64 = 100. 100 is new; 1+0+0 = 1. Loop ends with n == 1, happy. For n = 2: 2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4. When 4 appears the second time it is already in seen, n != 1, so false.

## Complexity

Time: O(log n)

Space: O(log n)

## Alternative Approaches

Floyd's tortoise and hare (two pointers advancing f once and twice) detects the cycle in O(1) extra memory. Hard-coding 'unhappy if you hit 4' also works because every unhappy chain reaches that cycle, but the seen-set argument is what you should be able to justify.

## Edge Cases

- n = 1: already happy, the while condition fails immediately.
- n = 7: a one-digit happy number that climbs then drops to 1 (7 -> 49 -> 97 -> 130 -> 10 -> 1).
- n = 4: enters the unhappy cycle immediately.
- Large n: the first application of f collapses it toward a small range; the set stays small.

## Common Mistakes

- Forgetting to record n before computing the next sum, or recording the next sum only, so you miss a cycle that repeats the current n.
- Using n % 10 without integer division, so the inner loop never terminates.
- Comparing against a list with linear scans instead of a set, which is still fine for this tiny state space but is the wrong habit.
- Stopping at 0: 0 is not 1, and 0 maps to 0, a cycle that is not happy.

## Interview Takeaway

Happy numbers are a cycle-detection problem on the sum-of-squared-digits map; a seen set (or Floyd) tells 1 from the unhappy loop.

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
