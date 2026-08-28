# 183. Word Ladder

LeetCode: https://leetcode.com/problems/word-ladder/

Difficulty: Hard

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

beginWord, endWord, and a dictionary of same-length words. A step changes exactly one letter to another letter, and the result must be in the dictionary (endWord must be in it to be reachable). Return the number of words in the shortest transformation sequence including beginWord, or 0 if endWord is unreachable. beginWord itself may or may not be listed in the dictionary.

## Pattern Recognition

Unweighted shortest path in an implicit graph: words are vertices; an edge exists when Hamming distance is 1. BFS from beginWord. Building a wildcard map (each word contributes L patterns with one '*' hole) lets you list neighbors in O(L) pattern lookups instead of scanning the whole dictionary or trying 26 letters blindly at every index.

## Brute Force Approach

From the current word, generate every 26*L possible one-letter edit and test set membership. Correct BFS, but the constant is larger and you still need a word set. Comparing the current word to every unused dictionary word for Hamming distance 1 is O(N L) per node and dies on large N.

### Complexity

Time: O(N^2 L)

Space: O(N L)

## Optimal Approach

If endWord is not in the dictionary, return 0 immediately. Bucket every dictionary word under its L wildcard patterns. BFS a queue of (word, length) starting at (beginWord, 1) — length is words-in-sequence, not edge count, so beginWord is 1, not 0. Mark seen on enqueue. For each dequeued word, look up its L patterns and try each listed neighbor. First time you dequeue (or enqueue) endWord, return that length. If the queue dries, return 0.

## Why It Works

Each edge has weight 1, so BFS first-reaching endWord is a shortest word sequence. The wildcard bucket is an adjacency-list construction: two words share a pattern iff they differ only at that hole (or are equal; seen[] blocks self-loops). Starting length at 1 matches 'sequence length = edges + 1'. Impossible paths never enqueue endWord.

## Walkthrough

begin=dot, end=log, words={dot,lot,log,dog,cog} wait — use an original set: begin=cat, end=dog, words={cot,cog,dot,dog,lot}. Patterns: cot contributes *ot, c*t, co*; dot contributes *ot, d*t, do*; ... BFS: (cat,1). cat's patterns *at, c*t, ca*. c*t hits cot. Enqueue (cot,2). cot's *ot hits dot and lot; c*t already seen; co* hits cog. Enqueue (dot,3),(lot,3),(cog,3). dot's do* hits dog. Enqueue (dog,4). Dequeue dog, word==end, return 4. Sequence cat-cot-dot-dog. beginWord counted as 1, three edges, length 4. If dog were missing from words, early return 0.

## Complexity

Time: O(N L^2)

Space: O(N L)

## Alternative Approaches

Bidirectional BFS from begin and end until the fronts meet, then sum depths + 1. Same worst case, often faster. 26-letter generation per index is acceptable for L small.

## Edge Cases

- endWord not in wordList: 0
- beginWord already equal to endWord: constraints usually forbid it; if it happened and end is in the list, BFS returns 1
- beginWord not in wordList: still legal, it is only the source
- No one-letter path: 0, do not return a partial length
- Dictionary with a single word equal to endWord and Hamming 1 from begin: 2

## Common Mistakes

- Starting BFS at length 0, which reports edges instead of words (off by one)
- Forgetting the 0-if-impossible return
- Requiring beginWord to appear in wordList
- Generating neighbors by mutating a list of characters in place and accidentally poisoning the queue's stored word
- Using DFS; the first path found is not necessarily shortest

## Interview Takeaway

Word Ladder is BFS on words; wildcard buckets are the adjacency list; answer is steps+1, or 0.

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
