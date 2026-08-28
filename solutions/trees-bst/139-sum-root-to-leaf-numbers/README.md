# 139. Sum Root to Leaf Numbers

LeetCode: https://leetcode.com/problems/sum-root-to-leaf-numbers/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Each root-to-leaf path is a decimal number formed by writing the node digits in order. Return the sum of those numbers. A two-node path 4 then 9 is the integer 49, not 4+9.

## Pattern Recognition

DFS that accumulates a running integer, not a running sum of values. The transition is so_far = so_far * 10 + node.val. Leaves contribute their finished number; internal nodes add the contributions of both children.

## Brute Force Approach

Collect every path as a list of digits, convert each list to an int, and add. Extra allocations; the running integer already is that conversion.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Start dfs at the root with so_far 0. At each node, fold in its digit. If the node is a leaf, return that number. Otherwise return the sum of the left and right calls (a missing child returns 0). An empty tree yields 0.

## Why It Works

Multiplying by 10 shifts every ancestor digit one place left, which is exactly how decimal place value works along the path. Summing child results is valid because each leaf number is independent and the problem asks for their total.

## Walkthrough

Tree 4 with left 9 (children 5 and 1) and right 0. dfs(4, 0) sets so_far=4. Left: dfs(9, 4) sets 49. Leaf 5 returns 495. Leaf 1 returns 491. Right: dfs(0, 4) is a leaf and returns 40. Total 495+491+40=1026.

## Complexity

Time: O(n)

Space: O(h)

## Edge Cases

- Single node returns its own digit
- Right-only or left-only spines (the number still uses every digit on the path)
- Zero digits in the middle of a path, which must still occupy a decimal place

## Common Mistakes

- Adding node values instead of shifting by *10
- Counting an internal node as a finished number
- Returning so_far at a node that still has children

## Interview Takeaway

The path is a place-value integer: multiply by 10 before adding the current digit, and only leaves donate that integer to the answer.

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
