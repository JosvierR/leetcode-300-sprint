# 212. Palindrome Partitioning

LeetCode: https://leetcode.com/problems/palindrome-partitioning/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Split a string into a list of substrings so that every piece is a palindrome. Return every such splitting, not just one.

## Pattern Recognition

Partition backtracking. Choice: end index of the next piece. Constraint: s[start..end] is a palindrome. Recurse from end+1. Undo the piece. Success is start == n, meaning the pieces cover the string.

## Brute Force Approach

Generate every split of n-1 gaps (2^{n-1} partitions) and test each piece. The palindrome check as a constraint prunes most splits early.

### Complexity

Time: O(n * 2^n)

Space: O(n)

## Optimal Approach

From start, try every end >= start. If the slice is a palindrome, push it, recurse, pop. Two pointers implement the palindrome test. For n up to 16 this is enough; a DP table of palindrome[i][j] only removes a linear factor from the check.

## Why It Works

Any valid answer is a sequence of covering palindrome slices. Trying every palindrome prefix of the suffix start..n-1, then solving the rest, enumerates them without missing a cut or repeating a cut order.

## Walkthrough

s = 'aba'.

- start 0, end 0: 'a' is a palindrome. Path ['a'].
  - start 1, end 1: 'b'. Path ['a','b'].
    - start 2: 'a'. Path ['a','b','a']. start=3, record.
  - start 1, end 2: 'ba' is not a palindrome.
- start 0, end 1: 'ab' not a palindrome.
- start 0, end 2: 'aba' is a palindrome. Path ['aba']. start=3, record.

Answers: [['a','b','a'], ['aba']].

## Complexity

Time: O(n * 2^n)

Space: O(n)

## Alternative Approaches

Precompute pal[i][j] in O(n^2): pal[i][i]=True, expand around centers or fill by length. The backtrack then answers is_palindrome in O(1).

## Edge Cases

- All distinct characters: only the split into single letters, each of which is a palindrome.
- A whole-string palindrome is always one of the answers.
- Empty string: one partition, the empty list of pieces (usually n >= 1).

## Common Mistakes

- Forgetting to copy path when start hits n.
- Checking palindrome on the whole string only, not on each candidate slice.
- Using end+1 as start but appending a slice that used a different range.

## Interview Takeaway

Palindrome partitioning: every cut is a palindrome prefix of the remaining suffix, then recurse and undo.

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
