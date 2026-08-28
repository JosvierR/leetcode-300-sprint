# 222. Design Add and Search Words Data Structure

LeetCode: https://leetcode.com/problems/design-add-and-search-words-data-structure/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

A dictionary that adds whole words and searches them, where a query may contain '.' meaning any one letter.

## Pattern Recognition

Trie plus DFS on wildcards. addWord is ordinary insert. On search, a letter follows one child; a dot is a choice over every child. Constraint: stay inside the trie. Recurse to the next index. No undo of the trie itself; branching is read-only.

## Brute Force Approach

Keep a list of words. For each query, scan every word with a linear match that treats '.' as a wildcard. Fine until the word list is huge; the trie prunes by prefix.

### Complexity

Time: O(n * L) per search

Space: O(n * L)

## Optimal Approach

Insert into a trie. search DFS: if the query is exhausted, return is_end. If the current char is '.', try every child. Otherwise take the one matching child or fail. Stop at the first True.

## Why It Works

A dot does not correspond to a stored edge label, so you must try all edges. The trie still rejects paths that die before the query ends. is_end at the last index is required so 'bad' does not match a query that only reached the prefix 'ba'.

## Walkthrough

add 'bad', add 'dad'.

search('b.d'): b -> a -> d, is_end True.
search('.ad'): dot branches to b and d; both have child a then d.
search('b..'): b, then two dots walk a-d.
search('b.x'): after b and the first '.', no child x.
search('ba'): lands on a, is_end False.

## Complexity

Time: O(26^d * L) worst-case search

Space: O(total characters)

## Edge Cases

- Query of all dots with length equal to a stored word.
- Query longer than any word: DFS runs out of children.
- addWord of a word that is a prefix of another: both is_end flags matter.

## Common Mistakes

- Treating '.' as a stored key in children instead of branching to all children.
- Returning True when the query ends even if is_end is False.
- Mutating the trie during search.

## Interview Takeaway

Wildcard search walks a trie; '.' DFS over every child, a letter DFS over one child, success only on is_end.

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
