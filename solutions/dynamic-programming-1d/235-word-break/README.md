# 235. Word Break

LeetCode: https://leetcode.com/problems/word-break/

Difficulty: Medium

Pattern: 1-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Decide whether s can be written as a concatenation of dictionary words. Words may be reused, order is fixed by s, and you may not rearrange letters. Return true if at least one segmentation exists.

## Pattern Recognition

Prefix boolean DP / unbounded word knapsack on a string. dp[i] asks whether the prefix of length i is a sequence of dictionary words. A set lookup plus a max-word-length cap keeps the inner scan cheap.

## Brute Force Approach

From the current index try every dictionary word as a prefix match and recurse. Exponential overlap. Without a set, scanning the dict at every index is an extra O(|dict|) factor that TLE's on long strings.

### Complexity

Time: O(2^n)

Space: O(n)

## Optimal Approach

State: dp[i] is True iff s[:i] can be segmented. Transition: dp[i] is True if some j < i has dp[j] True and s[j:i] is in the dictionary. Cap j at i - max_len so you never test a slice longer than every word. Base: dp[0] = True, the empty prefix is segmented vacuously. Traversal: i from 1 to n, and for each i scan j from i-max_len to i-1. Break early on the first hit. Space: boolean array of n+1; you need arbitrary earlier True prefixes, so this does not roll down to O(1).

## Why It Works

If a prefix is segmentable, there is a last dictionary word ending at i. That word starts at some j, and s[:j] must itself be segmentable. Trying every plausible j finds that last word if it exists. dp[0]=True is the seed that lets the first word attach at the start; without it every dp[i] stays False.

## Walkthrough

s = 'redapple', words = {'red', 'apple', 'app'}. max_len=5. dp[0]=True. i=3: s[0:3]='red' in dict, dp[3]=True. i=6: s[3:6]='app' in dict and dp[3], dp[6]=True. i=8: s[3:8]='apple' in dict and dp[3], dp[8]=True (also s[6:8]='le' is not a word, but we already succeeded). Return True. If the dict lacked 'apple' and 'le', dp[8] would stay False.

## Complexity

Time: O(n * L * min(n, M))

Space: O(n + W)

## Alternative Approaches

DFS + memo on the start index, or a trie of the dictionary so you walk characters instead of slicing. Same O(n^2) family; the boolean prefix array is the usual interview write-up.

## Edge Cases

- A word equal to the whole string
- Dictionary words that overlap ('app' and 'apple') so early True prefixes must not block later ones
- Characters in s that never appear in any word: dp stays False from there on

## Common Mistakes

- Using a list for membership tests instead of a set
- Forgetting dp[0]=True
- Allowing overlapping reuse that consumes characters twice (the prefix split already prevents this if you only use s[j:i])
- Skipping the max-length bound and TLE'ing on n=300 with long inner loops

## Interview Takeaway

Word break: dp[i] is True if some True prefix dp[j] plus a dictionary slice s[j:i] reaches i.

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
