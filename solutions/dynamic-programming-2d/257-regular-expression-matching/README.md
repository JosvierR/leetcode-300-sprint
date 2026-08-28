# 257. Regular Expression Matching

LeetCode: https://leetcode.com/problems/regular-expression-matching/

Difficulty: Hard

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Decide whether the whole string s matches the whole pattern p. p may contain '.' (any one character) and '*' (zero or more of the immediately previous token). '*' always binds that previous token, never the next one.

## Pattern Recognition

Boolean prefix DP: dp[i][j] means s[:i] matches p[:j]. A '*' is a two-character token with the char before it, so transitions look two pattern cells left, or one string cell up when you consume another copy of that char.

## Brute Force Approach

Recursive match with backtracking: on '*' try consume-zero or consume-one-and-stay. Exponential overlapping subproblems; memo (i, j) becomes this DP.

### Complexity

Time: O(2^{len(s)+len(p)})

Space: O(len(s)+len(p))

## Optimal Approach

State: dp[i][j] is True iff s[:i] matches p[:j]. Transition: if p[j-1] is not '*', dp[i][j] = dp[i-1][j-1] when p[j-1] equals s[i-1] or is '.'. If p[j-1] == '*', two options: (1) use zero copies: dp[i][j-2] (drop the 'x*' pair); (2) use one more copy: if p[j-2] matches s[i-1] or is '.', then dp[i-1][j] (same pattern, one fewer string char). Base: dp[0][0] = True. Empty string vs nonempty pattern: only a sequence of 'x*' pairs can match, so for j>=2 if p[j-1]=='*' then dp[0][j] = dp[0][j-2]. Order: i then j increasing; '*' looks at j-2 and i-1, both already filled. Empty pattern matches only the empty string besides those starred prefixes.

## Why It Works

A '*' never stands alone; it always quantifies p[j-2]. Zero copies delete that pair from the pattern. One-or-more copies peel one matching character off s while keeping the '*' so it can fire again. '.' is just a wildcard equality test. The empty-string base is the only place a pattern can succeed without consuming s, and that happens exactly when every token is a starred pair taking zero copies.

## Walkthrough

s='xaab', p='xa*b'. dp[0][0]=T. Pattern has no leading x* on empty s besides nothing. Match 'x' diagonally. Then 'a*' can take zero (leave 'x' vs 'x') or eat 'a's. After consuming two 'a's, pattern index still on '*'; last 'b' matches 'b'. Corner True. If p were 'xa*c', the final letter would fail both the zero-copy and one-more-copy branches.

## Complexity

Time: O(len(s)*len(p))

Space: O(len(s)*len(p))

## Alternative Approaches

Top-down memo on (i, j) with the same cases is easier to write first, then flatten to the table. This is not wildcard matching (LeetCode 44), where '*' eats any sequence without a previous token.

## Edge Cases

- s empty, p='a*b*': True via the first-row star chain.
- p empty, s nonempty: False.
- p='.*' matches everything (dot-star).
- Consecutive stars are valid as separate tokens (each binds its own previous char).

## Common Mistakes

- Treating '*' as matching any sequence by itself instead of binding p[j-2].
- Forgetting the empty-string first row: 'a*' against '' must be True.
- Using dp[i][j-1] for a star (that would mean the star binds nothing / one char in p, wrong).
- Allowing the 'one more copy' branch when p[j-2] does not match s[i-1].

## Interview Takeaway

Regex DP: '*' is the pair (prev, *); zero copies look at j-2, more copies look at i-1 with same j.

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
