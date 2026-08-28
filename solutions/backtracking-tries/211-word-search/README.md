# 211. Word Search

LeetCode: https://leetcode.com/problems/word-search/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Ask whether a word can be traced on a grid by stepping up, down, left, or right, using each cell at most once in that trace. Letters must match in order.

## Pattern Recognition

DFS backtracking on a board. Choice: step to a neighbor. Constraint: in bounds, letter matches word[index], cell not already on this path. Recurse with index+1. Undo by restoring the cell. The visited mark is the path constraint; without undo, other branches could not reuse the cell.

## Brute Force Approach

Enumerate every walk of length len(word) from every start cell. Without pruning on letter mismatch you explode to 4^L walks per start.

### Complexity

Time: O(mn * 4^L)

Space: O(L)

## Optimal Approach

Try DFS from every cell as the start of word[0]. On a match, overwrite the cell with a sentinel, search four neighbors for the next character, then write the letter back. Return true on the first success so you do not keep searching after a hit.

## Why It Works

The sentinel is an in-place used flag for the current path only. Restoring it is the undo step; other starting positions and sibling directions must see the original letter. Matching by index means you never store the word prefix explicitly.

## Walkthrough

board = [['c','a'], ['x','t']], word = 'cat'.

- Start (0,0): 'c' matches word[0]. Mark the cell '#'. Index 1 needs 'a'.
  - Right (0,1): 'a' matches. Mark. Index 2 needs 't'.
    - Down (1,1): 't' matches. Mark. Recurse with index 3 == len(word) -> True.

The path is c -> a -> t. Each mark is undone on the way back only if this start had failed; here we return True immediately. Start (1,1) 't' would fail on word[0]='c' in one check.

## Complexity

Time: O(mn * 4^L)

Space: O(L)

## Edge Cases

- Word longer than the number of cells is false.
- Single-cell board that equals or disagrees with a one-letter word.
- The same letter appearing twice: visited prevents using one cell for both.
- Word that snakes through the whole board.

## Common Mistakes

- Not restoring the cell, so a later start cannot use it.
- Allowing diagonal steps.
- Using a global visited set that is never cleared between starting cells (if you forget to unmark, same bug as not restoring).

## Interview Takeaway

Word Search marks a cell, DFS for the next letter, then unmarks. Undo is what makes the board reusable.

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
