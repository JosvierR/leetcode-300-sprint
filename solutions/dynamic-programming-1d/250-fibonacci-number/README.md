# 250. Fibonacci Number

LeetCode: https://leetcode.com/problems/fibonacci-number/

Difficulty: Easy

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Return the nth Fibonacci number with F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2) afterward.

## Pattern Recognition

The base case of 1D DP. Same recurrence as climbing stairs, with a different indexing of the bases. Interviews want the iterative two-variable form, not naive recursion.

## Brute Force Approach

return fib(n-1)+fib(n-2) with fib(0)/fib(1) bases. Exponential duplicate work. Memo or an array fixes it.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: the pair (F(i-2), F(i-1)) while computing F(i). Transition: F(i) = F(i-1)+F(i-2). Base: F(0)=0, F(1)=1; if n<=1 return n. Traversal: i from 2 to n. Space: two integers; a full array is optional teaching scaffolding.

## Why It Works

The definition is already the recurrence. Caching the last two terms is sufficient because the next term never looks further back. Returning n for n<=1 encodes the two bases without a table.

## Walkthrough

n = 6. prev2=0, prev1=1. i=2: (1, 1). i=3: (1, 2). i=4: (2, 3). i=5: (3, 5). i=6: (5, 8). Return 8.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Memoized recursion, a full dp array, or matrix exponentiation in O(log n) for huge n.

## Edge Cases

- n = 0 returns 0
- n = 1 returns 1

## Common Mistakes

- Using F(1)=0 or returning F(n+1)
- Naive recursion on even moderate n
- Building an array of size n and then indexing n when you allocated n slots instead of n+1

## Interview Takeaway

Fibonacci is iterative 1D DP: two rolling integers from F(0)=0 and F(1)=1.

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
