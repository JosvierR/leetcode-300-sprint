# 255. Edit Distance

LeetCode: https://leetcode.com/problems/edit-distance/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Turn word1 into word2 with the fewest insertions, deletions, and replacements. Each edit costs one. Return that minimum count (Levenshtein distance).

## Pattern Recognition

2-D prefix DP on two strings. dp[i][j] is the cheapest alignment of word1[:i] with word2[:j]. A matching pair is free; otherwise you pay one for delete, insert, or replace.

## Brute Force Approach

From (i, j), try replace/delete/insert/skip-if-equal and recurse. Exponential without memo; the memoized recursion is the same table.

### Complexity

Time: O(3^{m+n})

Space: O(m+n)

## Optimal Approach

State: dp[i][j] = min edits to turn word1[:i] into word2[:j]. Transition: equal last chars -> dp[i-1][j-1] (no edit). Else 1 + min( dp[i-1][j] delete word1[i-1], dp[i][j-1] insert word2[j-1], dp[i-1][j-1] replace). Base: dp[i][0] = i (delete everything), dp[0][j] = j (insert everything). Order: i then j increasing. Space: two rows / one row plus diagonal, O(min(m, n)).

## Why It Works

An optimal alignment ends in one of four local actions on the last characters. If they already match, an extra replace would be wasteful, so you keep both. If not, delete, insert, and replace are the only ways to consume those characters, and each leaves a strictly smaller pair of prefixes. Empty-to-nonempty cost is exactly the leftover length, which fills the first row and column.

## Walkthrough

word1='cart', word2='cat'. Empty prefixes cost their lengths. 'c' and then 'a' match, so dp after 'ca' vs 'ca' is 0. 'r' vs 't' pays 1 (replace r with t, or insert t then delete r). Final 't' vs 't' copies the diagonal from 'car' vs 'ca'. That diagonal is 1 (delete r). Answer 1.

## Complexity

Time: O(m*n)

Space: O(m*n)

## Alternative Approaches

Rolling row: store prev_diag, then for each j overwrite dp[j] with the new distance. If you only need the number, you do not reconstruct the alignment.

## Edge Cases

- Either string empty: answer is the other length.
- Identical strings: 0.
- No shared letters: replace the overlapping prefix and insert or delete the rest; the table still applies.

## Common Mistakes

- Forgetting the first row/column (empty prefix costs).
- On a match, still taking min of the three edits instead of the free diagonal.
- Swapping insert and delete when reading the table (insert uses the left cell, delete the upper cell).

## Interview Takeaway

Edit distance: equal copies the diagonal; otherwise 1 + min(delete up, insert left, replace diag).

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
