# 258. Interleaving String

LeetCode: https://leetcode.com/problems/interleaving-string/

Difficulty: Medium

Pattern: 2-D Dynamic Programming

Personal Status: TODO

## Problem in Plain English

Check whether s3 is some merge of s1 and s2 that keeps the relative order of both inputs. Every character of s3 comes from the front of the unused suffix of s1 or of s2.

## Pattern Recognition

2-D boolean DP on how many characters you have consumed from each string. The next s3 character must equal the next unused character of s1 or of s2.

## Brute Force Approach

Recurse with two pointers into s1 and s2; branch when both heads match s3. Exponential without memo.

### Complexity

Time: O(2^{m+n})

Space: O(m+n)

## Optimal Approach

State: can[j] after using i chars of s1 is whether s3[:i+j] is an interleaving of s1[:i] and s2[:j]. Transition: True if (can[j] from previous i and s1[i-1]==s3[i+j-1]) or (can[j-1] current i and s2[j-1]==s3[i+j-1]). Base: can[0]=True; first row uses only s2 against s3; first column only s1. Lengths must match or the answer is immediately False. Order: i then j; rolling one n+1 boolean row. Space O(n).

## Why It Works

Any interleaving is a lattice path from (0,0) to (m,n). You can reach (i, j) only from (i-1, j) or (i, j-1), and only when the consumed character equals s3[i+j-1]. Boolean OR along those edges is reachability on a DAG.

## Walkthrough

s1='ab', s2='cd', s3='acbd'. Lengths 2+2=4. After s2-only: 'c' matches s3[0], 'd' does not match s3[1]='c', so first row [T, T, F]. i=1 ('a'): can[0] stays T ('a'=='a'); can[1] from s2 ('c'=='c') True; can[2] fails. i=2 ('b'): can[1] from s1 ('b'=='b') True; can[2] from s2 ('d'=='d') True. Answer True (a then c then b then d).

## Complexity

Time: O(m*n)

Space: O(n)

## Edge Cases

- len(s1)+len(s2) != len(s3): False even if characters look similar.
- One of s1/s2 empty: s3 must equal the other string.
- Shared prefixes that force a later dead-end (greedy pick is not enough; DP is).

## Common Mistakes

- Skipping the length check.
- Two-pointer greedy: when both heads match, picking one locally can fail a later unique char.
- Indexing s3 as i+j instead of i+j-1.

## Interview Takeaway

Interleaving is reachability on a grid: consume s1 down or s2 right, matching s3 along the path.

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
