# 191. Keys and Rooms

LeetCode: https://leetcode.com/problems/keys-and-rooms/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

There are n rooms, 0 through n-1. Room i holds a list of keys to other rooms. You begin inside room 0 and may enter a room only if you have already picked up its key. Decide whether you can eventually stand in every room.

## Pattern Recognition

Reachability on a directed graph: rooms are nodes, keys are outgoing edges. Start at 0, DFS or BFS, succeed if the visited set has size n. You do not need the keys in a room you cannot enter.

## Brute Force Approach

Try every permutation of rooms after 0 and check whether each next room's key appeared in an earlier room. Factorial and pointless once you see it is ordinary graph search.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

Seen starts with 0, stack with 0. While the stack is nonempty, pop a room and for each key it holds, if that room is new, mark it seen and push. At the end, compare len(seen) with n. BFS with a queue is identical; order does not matter because the question is only reachability.

## Why It Works

A room is enterable iff some already-entered room contained its key, which is exactly following a directed edge from the reachable set. The visited set is the closure of 0 under 'has a key to'. All rooms reachable iff that closure is the full vertex set.

## Walkthrough

rooms = [[1, 3], [2], [1], []]. Start 0, keys 1 and 3. Enter 1, pick up 2. Enter 3, pick up nothing. Enter 2, pick up 1 (already seen). seen = {0,1,3,2}, size 4, true. If rooms = [[1], [2], [], [0]], you reach 0,1,2 and never collect a key to 3, false.

## Complexity

Time: O(n + E)

Space: O(n)

## Edge Cases

- n = 1: already in the only room, true even if it holds leftover keys
- Room 0 holds no keys and n > 1: false
- Keys that point at already-open rooms
- A later room holds the only key to an earlier-looking index you skipped; search still finds it if some path reaches that later room

## Common Mistakes

- Assuming rooms are visited in index order 0,1,2,... instead of following keys
- Forgetting to start with room 0 already visited, then 'finding' a key to 0 and double-counting
- Treating the graph as undirected

## Interview Takeaway

Keys-and-rooms is directed reachability from 0; visit every node you can unlock and check the count.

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
