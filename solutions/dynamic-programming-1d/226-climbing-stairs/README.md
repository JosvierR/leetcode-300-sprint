# 226. Climbing Stairs

LeetCode: https://leetcode.com/problems/climbing-stairs/

Difficulty: Easy

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A staircase has n rungs. From the ground you may climb one rung or two rungs at a time. Count the distinct sequences of those steps that land exactly on n.

## Pattern Recognition

One-dimensional DP on prefixes of the climb. Reaching rung i is only possible from i-1 or i-2, so the count for i is the sum of the two previous counts. That is the Fibonacci recurrence.

## Brute Force Approach

Recurse from n: return climb(n-1) + climb(n-2), with climb(1)=1 and climb(2)=2. The call tree recomputes the same remaining height exponentially often.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i] = number of ways to reach rung i. Transition: dp[i] = dp[i-1] + dp[i-2], because the last step is a 1 from i-1 or a 2 from i-2. Base: dp[1] = 1, dp[2] = 2. Traversal: left to right from 3 through n, so both predecessors already exist. Space: only the last two values are live, so roll them in prev2 and prev1 instead of an array of size n.

## Why It Works

Every valid path ends in a unique last hop. Partitioning by that hop gives a complete, disjoint cover of the paths to i. No other hop length exists, so the two-term sum is exact. Rolling variables preserve the same recurrence; they just discard counts that will never be read again.

## Walkthrough

n = 5. Start prev2=1 (ways to 1), prev1=2 (ways to 2). i=3: 2+1=3, roll to (2, 3). i=4: 3+2=5, roll to (3, 5). i=5: 5+3=8, roll to (5, 8). Return 8. The eight sequences: all 1s; the four placements of a single 2 among three 1s; and the three placements of two 2s with one 1 (2+2+1, 2+1+2, 1+2+2).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Full dp array of size n+1 is the same recurrence with O(n) space. Matrix exponentiation or a closed Binet formula can compute the nth Fibonacci number faster, but they are not what interviews want here.

## Edge Cases

- n = 1 returns 1 (only a single step)
- n = 2 returns 2 (1+1 or 2)

## Common Mistakes

- Starting the Fibonacci one index off (returning F(n) vs F(n+1))
- Writing a recursive solution without memo and timing out
- Allocating dp[n] and then indexing dp[n] when the array was sized n instead of n+1

## Interview Takeaway

Climbing stairs is Fibonacci: ways(i) = ways(i-1) + ways(i-2), and two rolling integers suffice.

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
