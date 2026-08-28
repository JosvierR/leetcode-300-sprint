# 204. Shortest Path Visiting All Nodes

LeetCode: https://leetcode.com/problems/shortest-path-visiting-all-nodes/

Difficulty: Hard

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An undirected connected graph with n nodes, n at most 12. You may start anywhere and you may visit nodes and edges more than once. Return the fewest edges in a walk that has touched every node at least once (a shortest covering walk, not a simple Hamiltonian path).

## Pattern Recognition

BFS on the state (current node, bit mask of visited nodes). n <= 12 so there are n * 2^n states. Repeating a node is allowed whenever it helps reach leftover bits; the mask only grows, so you still terminate. Start a super-source by enqueueing every node with its singleton mask and distance 0.

## Brute Force Approach

Try every Hamiltonian path (permutations) and also every walk with repeats. n! is already 479M at n=12 if you ignore repeats, and you need repeats on some graphs, so brute is not viable. Held-Karp DP is the same state as this BFS, just filled in a different order.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

full = (1<<n)-1. For each i, enqueue (i, 1<<i, 0) and mark seen[i][1<<i]. BFS: if mask == full, return dist (first time, so shortest). Otherwise walk graph[node]; new mask is mask | (1<<nei). If that (nei, new_mask) is unseen, mark and enqueue with dist+1. You must key seen on both node and mask: being at node 2 with {0,2} is not the same as being at node 2 with {0,1,2}.

## Why It Works

The remaining work depends only on where you stand and which nodes are still missing. That pair is a state in an unweighted graph of size n*2^n, so BFS finds the shortest walk. Revisits are encoded naturally: you may return to a node with a larger mask. Starting from every node in parallel is equivalent to a dummy super-source with zero-cost edges into each singleton, so you do not have to guess the best start.

## Walkthrough

Line of three: graph = [[1],[0,2],[1]]. full=111b. Seeds: (0,001,0), (1,010,0), (2,100,0). From (1,010) go to 0 -> (0,011,1), then to 2 -> (2,111,2) and return 2. From an end, 0->1->2 is also length 2. A star [[1,2,3],[0],[0],[0]] cannot be covered without repeating 0: start at 0 (mask 0001), visit a leaf, return to 0, visit the next, and so on; BFS still finds that length-6 walk (or a length-4 walk starting at a leaf: leaf->0->leaf->0->leaf) because those states appear with growing masks.

## Complexity

Time: O(n^2 * 2^n)

Space: O(n * 2^n)

## Alternative Approaches

DP: dp[mask][i] = min length to stand at i having visited mask. Transition dp[mask|(1<<j)][j] = dp[mask][i]+1 for edges i-j. Same complexity, more setup. BFS is the natural shortest-path write-up.

## Edge Cases

- n = 1: mask is already full at dist 0, answer 0
- A complete graph: answer n-1, a Hamiltonian path
- A star: you must bounce through the hub, answer 2*(n-1) - something depending on start; BFS handles it
- Nodes with no extra edges still get their bit from the start seed

## Common Mistakes

- Visited as a node-only set, which forbids the necessary revisits
- Starting from node 0 only; a different start may be shorter
- Returning when a neighbor's mask becomes full without adding 1 for that last edge (if you check on enqueue, use dist+1; checking on dequeue with mask==full is cleaner)
- n=1 falling out of the loop and returning a wrong 0 from the bottom instead of from the seed

## Interview Takeaway

Shortest covering walk is BFS on (node, visited-mask); n<=12 makes n*2^n legal, and you must allow revisits.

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
