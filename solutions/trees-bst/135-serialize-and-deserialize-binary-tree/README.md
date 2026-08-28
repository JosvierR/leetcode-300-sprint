# 135. Serialize and Deserialize Binary Tree

LeetCode: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

Difficulty: Hard

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Turn a binary tree into a string and later rebuild an identical tree from that string. Null children must be recorded; otherwise you cannot tell a missing left child from a missing right child.

## Pattern Recognition

Preorder with explicit null sentinels, joined by commas. serialize walks the tree and APPENDS to a token list (accumulation, the helper returns None). deserialize consumes the same token stream: the recursive call RETURNS a node (or None) for the next token, then builds left, then right, matching the write order. The iterator is shared global cursor, analogous to `pre_index` in construct-from-preorder.

## Brute Force Approach

Level-order serialize with positions or lots of trailing nulls so every complete layer is present. Works, but the string can be huge on skewed trees if you pad like a heap array. Preorder plus sentinels is O(n) tokens for any shape.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

serialize: DFS preorder. Real node -> append its value, then left, then right. Null -> append `#` and stop. Join with commas. deserialize: split on commas, iterate. `build` reads one token; `#` returns None; otherwise construct a node, set left to `build()`, set right to `build()`, return the node. The recursive return is the reconstructed subtree. Do not join without sentinels: `1,2` cannot distinguish left child vs right child.

## Why It Works

Preorder records the root before its subtrees, so the reader can allocate the node before recursively filling children. Null markers are the same information as 'this child range is empty' in the construct-tree problem. Because every child slot emits exactly one token (value or `#`), the iterator never needs extra lengths. Commas keep multi-digit and negative numbers unambiguous.

## Walkthrough

Tree: 2, left 1, right 4 (left 3). serialize visits 2, 1, None, None, 4, 3, None, None, None -> '2,1,#,#,4,3,#,#,#'. deserialize: token 2 makes a node, left build reads 1, its left `#` None, its right `#` None; right build reads 4, left build reads 3 (two `#`), right of 4 reads `#`. Each build() returned a node or None; the token iterator was the shared scan. Round-trip equals the original shape, including that 4 has no right child.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

BFS serialize with '#' for missing children, deserialize with a queue of parents. Same O(n). Parentheses encoding is possible but harder to parse.

## Edge Cases

- Empty tree: serialize to '#' and deserialize to None
- Single node: '7,#,#'
- Negative and multi-digit values: commas, not concatenation
- Skewed left chain: many '#' on the right slots
- Values that look like the sentinel: use '#' not a number, or a token that cannot appear as int text

## Common Mistakes

- Omitting null markers so left vs right is lost
- Using BFS join without encoding missing children
- Building right before left on deserialize while serialize wrote left first
- Splitting on empty string or not handling a lone '#'
- Returning the token list from serialize instead of a single joined string

## Interview Takeaway

Hard: serialize accumulates preorder tokens (including '#'); deserialize's recursive call RETURNS each rebuilt node while a shared iterator consumes the string.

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
