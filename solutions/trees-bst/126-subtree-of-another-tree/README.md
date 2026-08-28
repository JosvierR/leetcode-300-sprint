# 126. Subtree of Another Tree

LeetCode: https://leetcode.com/problems/subtree-of-another-tree/

Difficulty: Easy

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Ask whether some node in the first tree is the root of a region that is identical in shape and values to the second tree. A subtree here means a node plus all of its descendants, not an arbitrary connected piece.

## Pattern Recognition

Two nested recursions. `_same` is the previous problem: it RETURNS a boolean for one candidate pair. `isSubtree` walks the host tree and RETURNS whether this node matches or either child host does. No global accumulator; both helpers communicate only through boolean returns.

## Brute Force Approach

At every node of the host, run a full same-tree check against `subRoot`. That is what the optimal code does; a slower brute would serialize the host and the pattern with unique null tokens and search for the pattern string as a substring, which is easy to get wrong if you omit delimiters (e.g. 12 matching inside 2).

### Complexity

Time: O(n * m)

Space: O(n + m)

## Optimal Approach

If the pattern is empty, True. If the host is empty and the pattern is not, False. Otherwise: if `_same(root, subRoot)` then True; else try the left host and the right host. `_same` never writes globals; it returns whether these two roots start identical trees. `isSubtree` returns an OR of 'match here' and 'match in a child'.

## Why It Works

A matching subtree, if it exists, is rooted at some host node. Checking identity only at that candidate is necessary and sufficient. Sharing one `_same` helper keeps the two concerns apart: identity of a pair versus search among candidate roots.

## Walkthrough

Host: 8, left 4 (left 2, right 6), right 9. Pattern: 4 with left 2 and right 6. isSubtree at 8: _same(8,4) is False (values differ). Recurse left: _same(4,4) compares 2 vs 2 and 6 vs 6, all Nones match, returns True. isSubtree returns True without looking at 9. If the pattern were 4 with only left 2, _same would fail at 4 because the host still has right 6, and both child searches would fail too.

## Complexity

Time: O(n * m)

Space: O(h)

## Alternative Approaches

Serialize both with explicit null sentinels and unique separators, then search the host encoding for the pattern encoding. Linear with KMP, more fiddly to encode.

## Edge Cases

- Empty pattern: True (vacuous empty subtree)
- Empty host, nonempty pattern: False
- Pattern equal to the entire host
- Host contains the pattern values in a different shape
- Repeated values so the first candidate fails and a later one succeeds

## Common Mistakes

- Treating 'contains the values' as enough without a full same-tree match
- Matching a partial region that is not a complete descendant tree
- Forgetting that a failed match at the current node must still search children
- Naive string contains without encoding nulls and separators

## Interview Takeaway

Subtree search RETURNS a boolean; the same-tree helper also RETURNS a boolean. One walks candidates, the other certifies a candidate.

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
