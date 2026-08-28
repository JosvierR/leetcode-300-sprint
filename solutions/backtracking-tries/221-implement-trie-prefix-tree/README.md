# 221. Implement Trie Prefix Tree

LeetCode: https://leetcode.com/problems/implement-trie-prefix-tree/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Implement a prefix tree that can insert a word, test whether a word was inserted, and test whether any inserted word starts with a given prefix.

## Pattern Recognition

Trie: each edge is one character, each node is a prefix. A boolean is_end marks a complete word. Insert walks or creates children. Search is a walk that must finish on is_end. startsWith is the same walk without that flag.

## Brute Force Approach

Store words in a set. search is O(1) expected, but startsWith scans every word for the prefix, O(total characters) per query. The trie makes prefixes first-class.

### Complexity

Time: O(n * L) per startsWith

Space: O(n * L)

## Optimal Approach

Root is an empty node. insert: for each character, go to children[ch], creating a node if needed; set is_end on the last node. _walk follows children or returns None. search is _walk and is_end. startsWith is _walk is not None.

## Why It Works

All words that share a prefix share a path from the root. is_end distinguishes 'app' stored as a word from 'app' that exists only as a prefix of 'apple'. Children maps keep branching sparse for lowercase letters.

## Walkthrough

insert('app'), insert('apple').

Root -a- p -p- (is_end True) -l- e (is_end True).

search('app') lands on the first is_end, True. search('appl') lands on l, is_end False. startsWith('appl') is True because the node exists. search('ap') is False. startsWith('ap') is True.

## Complexity

Time: O(L) per operation

Space: O(total characters)

## Edge Cases

- Inserting the same word twice leaves is_end True.
- Empty string: insert sets is_end on the root; search('') is then True.
- Prefix that is not a word: startsWith True, search False.
- Character not in the map: walk returns None.

## Common Mistakes

- Storing the full word on every node along the path instead of a terminal flag.
- Using search for startsWith, which rejects a prefix that is not itself a word.
- Forgetting to create a child on insert, so later letters attach to the wrong node.

## Interview Takeaway

A trie node is a prefix; is_end means 'this prefix is a word'. search needs the flag, startsWith only needs the path.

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
