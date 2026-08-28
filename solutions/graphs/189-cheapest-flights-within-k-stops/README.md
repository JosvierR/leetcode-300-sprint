# 189. Cheapest Flights Within K Stops

LeetCode: https://leetcode.com/problems/cheapest-flights-within-k-stops/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

n cities and directed flights [from, to, price]. Find the cheapest way from src to dst that uses at most k stops, meaning at most k+1 edges. If no such route exists, return -1. A cheaper route that takes more stops than allowed does not count.

## Pattern Recognition

Constrained shortest path. Bellman-Ford with exactly k+1 relaxation rounds is the clean fit: round i only considers paths with at most i edges. Dijkstra also works if the state is (cost, city, hops_used), but the extra hop dimension is easy to get wrong. Because k is small, layered Bellman-Ford is the interview default.

## Brute Force Approach

DFS or Dijkstra without a hop cap, then reject paths that used too many stops, or DFS every walk with a remaining-stop counter. Both explode on dense graphs and need extra care not to loop.

### Complexity

Time: O(n^k)

Space: O(n)

## Optimal Approach

Let dist[u] be the cheapest known cost to u using the edges allowed so far. dist[src] = 0, others infinite. Repeat k+1 times: snapshot nxt = dist[:], then for every flight frm->to, if dist[frm] + price improves nxt[to], write it into nxt, not into dist. After the round, dist = nxt. Using the snapshot is what limits each round to one extra edge. If dist[dst] is still infinite, return -1.

## Why It Works

After r snapshot-rounds, dist[u] is the min cost of a walk from src to u with at most r edges. That is exactly Bellman-Ford's layer invariant, and k stops means at most k+1 flights. Relaxing against the previous array (not the array being written) prevents a single round from chaining two flights and secretly using extra hops. Prices are nonnegative, so there is no negative-cycle concern; we stop after k+1 rounds on purpose, not when the array stabilizes.

## Walkthrough

n=4, src=0, dst=2, k=1, flights 0->1 price 100, 1->2 price 100, 0->2 price 500, 0->3 price 50, 3->2 price 50. Start dist [0, inf, inf, inf]. Round 1 (one edge): 0->1 becomes 100, 0->2 becomes 500, 0->3 becomes 50. Round 2 (two edges, k=1 stop): 1->2 offers 200, 3->2 offers 100, so dst drops to 100. Direct 500 loses. A hypothetical 0->1->...->2 with three edges would need a third round and is illegal here. Answer 100.

## Complexity

Time: O(k * E)

Space: O(n)

## Alternative Approaches

Dijkstra on state (city, hops_used) with a min-heap of cost. Dist[city][hops] is the extra memory. Correct if you do not skip a city just because a cheaper cost arrived with more hops already used. Bellman-Ford is shorter to write when k is the constraint.

## Edge Cases

- src == dst: cost 0 with zero flights, even if k is 0
- k = 0: only a direct flight src->dst can win
- Cheapest unbounded path uses more than k+1 edges and must be ignored
- Unreachable dst after k+1 rounds returns -1
- Multiple flights between the same pair; take whatever the relaxations keep

## Common Mistakes

- Relaxing in place on one array so one round chains several flights and exceeds k stops
- Looping k times instead of k+1 (k stops means k+1 edges)
- Running Dijkstra on city-only state, which can settle a cheap-but-hop-heavy path first and skip a legal cheaper-within-k route
- Returning inf instead of -1

## Interview Takeaway

A hop limit is Bellman-Ford with k+1 snapshot rounds; copy the distance array each round so one pass equals one extra edge.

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
