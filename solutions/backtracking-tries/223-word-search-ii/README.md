# 223. Word Search II

LeetCode: https://leetcode.com/problems/word-search-ii/

Difficulty: Hard

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Find which words from a list appear as paths on a letter board (4-direction, no reused cell on one path). Return the words that exist, each once.

## Pattern Recognition

Board DFS guided by a trie of the dictionary. Choice: a neighbor cell. Constraint: the letter is a child of the current trie node, cell not on this path. Recurse from that child. Undo the board mark. Extra TLE guards: store the full word on the terminal node and set it to None after collecting so you do not report twice; if a node has no children left, pop it from the parent so later searches prune that dead suffix.

## Brute Force Approach

Run Word Search I for every word. That is |words| * mn * 4^L and will TLE on the hard tests. Sharing prefixes in a trie is the point.

### Complexity

Time: O(W * mn * 4^L)

Space: O(L)

## Optimal Approach

Build a trie, terminal nodes holding the word string. From every board cell, DFS while the trie has a matching child. On a terminal, append the word and clear node.word. Mark the cell '#', explore neighbors, restore the letter. After exploring, if the node has empty children, delete that character from the parent. That collapses finished branches and is what usually avoids TLE.

## Why It Works

The trie is an explicit prefix constraint: you never step to a board letter that no remaining word needs. Clearing word stops duplicate results when two paths spell the same string. Deleting empty nodes is sound because every word through that node is already found, so no future path needs it.

## Walkthrough

board = [['c','a','t'], ['x','p','x']], words = ['ca', 'cap', 'cat'].

Trie: c-a (word 'ca') with children t ('cat') and p ('cap').

Start (0,0) 'c' to a at (0,1). node.word is 'ca': append it and set word to None so a later path cannot report 'ca' twice. From a the DFS tries down first: 'p' completes 'cap', that leaf is empty, pop 'p' from a. Then right 't' completes 'cat', pop 't'. After both children are gone, pop 'a' from 'c', then 'c' from the root.

Found: ca, cap, cat. Later starts see a trie that has already dropped finished words, which is the TLE defense.

## Complexity

Time: O(mn * 4^L)

Space: O(total word characters)

## Edge Cases

- Duplicate words in the list: clearing node.word reports once.
- Overlapping words like 'ca' and 'cat': both terminals fire on the same path if you check word before recursing.
- Empty words list: [].
- Board letters that never appear in the trie: DFS returns immediately.

## Common Mistakes

- Not clearing the word after finding it, then TLE or duplicates.
- Not pruning empty trie nodes; the hard tests time out.
- Forgetting to restore the board cell.
- Running independent Word Search I per word.

## Interview Takeaway

Word Search II: trie-guided DFS, mark the board, set word to None when found, and delete dead trie branches so you do not TLE.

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
