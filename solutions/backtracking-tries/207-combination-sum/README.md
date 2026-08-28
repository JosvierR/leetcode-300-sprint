# 207. Combination Sum

LeetCode: https://leetcode.com/problems/combination-sum/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Pick any number of values from candidates so they add to target. The same candidate may be used again. Two lists that differ only by order are the same combination.

## Pattern Recognition

Combination backtracking with reuse. Choice: take candidates[i]. Constraint: remaining >= value, and i never decreases, so combinations stay sorted. Recurse with the same i (reuse allowed). Undo the append. Sorting lets you break once value exceeds remaining.

## Brute Force Approach

Recurse with an unlimited nested loop or generate all lists of length up to target/min(candidates) and test the sum. You will emit permutations of the same combination unless you force a nondecreasing order.

### Complexity

Time: O(n^{T/m})

Space: O(T/m)

## Optimal Approach

Sort candidates. DFS with start index and remaining sum. At remaining == 0, copy the path. For i from start onward, skip the rest of the loop when candidates[i] > remaining. Append, recurse with start = i (not i+1), pop. Using i rather than i+1 is the reuse rule.

## Why It Works

Keeping start at i means the next pick is >= the current value, so each multiset is built in nondecreasing order once. Remaining is the exact budget left on this branch; hitting zero is a complete combination, going negative is pruned by the sorted break.

## Walkthrough

candidates = [2, 3, 4], target = 6.

- Choose 2, remaining 4, still allowed to pick from index of 2.
  - 2 again, remaining 2. Another 2, remaining 0 -> [2,2,2]. Undo. Next 3 > 2 remaining, break.
  - From remaining 4 after one 2: 3 -> remaining 1, nothing fits. 4 -> remaining 0 -> [2,4].
- Choose 3 first, remaining 3. Reuse 3 -> [3,3]. 4 > 3, stop.
- Choose 4 first, remaining 2. Next values are 4+ only, all too big.

Answers: [2,2,2], [2,4], [3,3]. Looping from i+1 would have forbidden [2,2,2] and [3,3].

## Complexity

Time: O(n^{T/m})

Space: O(T/m)

## Edge Cases

- A candidate equal to target is a one-element answer.
- All candidates larger than target yield [].
- target 0 is not given on LeetCode; remaining == 0 is the success check, not a starting call.

## Common Mistakes

- Recursing with i+1, which forbids reusing a candidate.
- Recursing from 0 every time, which reports [2,4] and [4,2] as different.
- Forgetting to sort, then missing the early break when value > remaining.

## Interview Takeaway

Combination sum reuses a value by looping from i, not i+1; order is frozen by the start index.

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
