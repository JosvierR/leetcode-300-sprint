# 186. Network Delay Time

LeetCode: https://leetcode.com/problems/network-delay-time/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A directed weighted graph on nodes 1..n given as times[i] = [u, v, w] meaning a signal takes w to go u -> v (no reverse unless listed). Inject a signal at node k. Return how long until every node has received it (the maximum shortest-path distance from k). If some node is unreachable, return -1.

## Pattern Recognition

Single-source shortest paths with non-negative weights: Dijkstra. Binary heap of (distance, node). Because Python's heapq has no decrease-key, you push duplicate entries and skip stale pops: if the popped distance is worse than the best already recorded for that node, continue. The answer is the max recorded distance, or -1 if fewer than n nodes were reached.

## Brute Force Approach

Bellman-Ford |V|-1 relaxation passes over all edges. O(n E), handles negative weights you do not have here. BFS ignoring weights is wrong. DFS cannot find shortest weighted paths.

### Complexity

Time: O(n E)

Space: O(n)

## Optimal Approach

Adjacency list of directed edges only. dist map starts {k: 0}, heap [(0, k)]. Pop (d, node); if d > dist[node], skip (stale). Otherwise relax each outgoing (nei, w): nd = d + w; if nd improves dist[nei], write it and push (nd, nei). After the heap is empty, if len(dist) < n return -1 else max(dist.values()). Unvisited nodes never enter dist.

## Why It Works

With non-negative weights, the first time Dijkstra would pop a node with its final distance is when d equals the true shortest path; later larger heap entries for that node are obsolete and must be ignored. The signal reaches everyone at the time of the slowest shortest path, hence the max. Directed edges mean an undirected mental picture will invent reverse links that are not there.

## Walkthrough

n=4, k=2, times [2,1,1],[2,3,1],[3,4,1] — no edge to nowhere else. Heap pops (0,2), relaxes 1 and 3 to dist 1. Pop (1,1) no outgoing. Pop (1,3) relaxes 4 to dist 2. Pop (2,4). dist has 2,1,3,4 all four, max=2. Add nothing for a fifth node: len(dist)<n, -1. A stale example: extra edge 2->4 weight 10 pushed early, then 3->4 weight 1 updates dist[4]=2; when (10,4) pops, 10 > 2, skip.

## Complexity

Time: O(E log E)

Space: O(n + E)

## Alternative Approaches

Array-based Dijkstra (scan for the unvisited min) is O(n^2) and good for dense graphs. Bellman-Ford is the negative-weight fallback.

## Edge Cases

- n=1, no edges: 0
- k isolated but n>1: -1
- Multiple directed edges u->v: Dijkstra naturally keeps the lighter one via relaxation
- Graph that is weakly connected undirected but not reachable directed from k: -1

## Common Mistakes

- Building undirected adjacency (the input is directed)
- Not skipping stale heap pops and using an outdated d to 'relax' neighbors worse
- Returning dist[k] or the sum of distances instead of the max
- Treating missing nodes as delay 0 instead of unreachable
- 0-indexing nodes when they are labeled 1..n

## Interview Takeaway

Network delay is Dijkstra from k on a directed graph; skip stale heap entries; -1 if anyone is missing.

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
