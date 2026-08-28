# 244. Solving Questions With Brainpower

LeetCode: https://leetcode.com/problems/solving-questions-with-brainpower/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

A list of questions, each worth points and imposing a brainpower cooldown: if you solve question i, you must skip the next brainpower questions. You may skip without a cooldown. Maximize points from the sequence, processing in order (you never go back).

## Pattern Recognition

Right-to-left 1D DP. The future after a jump is already known if you fill from the end, so a take can add dp[i + brainpower + 1] in O(1).

## Brute Force Approach

From index i, recurse on skip (i+1) or take (i+brainpower+1). Memo on i is the recursive twin of the array below. Without memo the branching is exponential.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i] = maximum points available from questions[i..n-1]. dp[n] = 0 (no questions left). Transition: skip = dp[i+1]; take = points[i] + dp[min(n, i+brainpower+1)]. dp[i] = max(take, skip). Base: dp[n] = 0. Traversal: i from n-1 down to 0, so both the next index and the jump target are already filled. Space: O(n). You could roll only if you stored every future cell; you still need random access to the jump, so a full array is the honest layout.

## Why It Works

At i the only decisions are take or skip, and they land on strictly later indices. Those later indices already hold the optimal tails, so the recurrence has no hidden choice. Filling backward is required because a forward fill would read jump targets that are still zero.

## Walkthrough

questions = [[4, 2], [2, 1], [6, 1], [8, 0], [3, 1]]. i=4 [3,1]: take 3, skip 0 -> 3. i=3 [8,0]: take 8+dp[4]=11, skip 3 -> 11. i=2 [6,1]: take 6+dp[4]=9, skip 11 -> 11. i=1 [2,1]: take 2+dp[3]=13, skip 11 -> 13. i=0 [4,2]: take 4+dp[3]=15, skip 13 -> 15. Return 15 (solve 0, then 3, then 4: 4+8+3).

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Top-down memo on the start index is the same recurrence and is natural to write first.

## Edge Cases

- Last question: take it, there is nothing to skip into
- brainpower large enough to jump past the end: take is just that question's points
- Always-better to skip a low-point question that blocks a huge later one

## Common Mistakes

- Filling left to right and reading uncomputed jump targets
- Jumping i+brainpower instead of i+brainpower+1 (off-by-one on how many to skip)
- Forgetting you may skip even when taking looks locally greedy

## Interview Takeaway

Brainpower questions: dp from the back, take = points + dp[i+brain+1], skip = dp[i+1].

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
