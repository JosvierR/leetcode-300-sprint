# 205. Path with Maximum Probability

LeetCode: https://leetcode.com/problems/path-with-maximum-probability/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

n nodes, undirected edges each with a success probability in (0, 1]. Walking a path multiplies the edge probabilities. Return the maximum success probability of any path from start_node to end_node, or 0 if nothing connects them. You want the safest path, not the shortest hop count.

## Pattern Recognition

Dijkstra, but maximize a product instead of minimizing a sum. Python's min-heap stores negative probabilities so the largest probability pops first. Relaxation is nxt = prob * edge_p and you keep it when nxt > best[nei]. Never add probabilities; never take a min-heap of the raw (positive) values or you expand the worst paths first.

## Brute Force Approach

DFS every simple path, multiply, keep the max. Exponential, and you must still avoid cycles because a cycle with p<1 only hurts the product.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

Adjacency with undirected pairs. best[start]=1, elsewhere 0. Heap of (-prob, node). Pop the current best unused probability; if it is the end, return it (first pop of the end is optimal). For each neighbor, product = prob * edge; if that beats best[nei], update and push -product. If the heap empties, return 0.0. Stale heap entries with prob < best[node] are skipped.

## Why It Works

Multiplying by a number in (0,1] is monotone: extending a path cannot increase its probability, so the same Dijkstra greedy choice works with 'larger is better'. The first time you pop the destination you have already processed every strictly more probable partial path. Using negatives is only a heap trick; equivalently you can Dijkstra on -log(p) as ordinary min-cost, which turns products into sums. The negative-prob heap stays closer to the problem statement.

## Walkthrough

n=3, edges 0-1 p=0.5, 1-2 p=0.5, 0-2 p=0.2, start 0, end 2. Seed (p=1 at 0). Relax 1 to 0.5 and 2 to 0.2. Pop 1 (0.5 beats 0.2), relax 2 to 0.5*0.5=0.25, which replaces 0.2. Pop 2 with 0.25, return 0.25. Direct 0.2 is a worse path. If the 0-2 edge is missing and 1 does not connect to 2, the heap never pops the end and you return 0.0.

## Complexity

Time: O((n + E) log n)

Space: O(n + E)

## Alternative Approaches

Dijkstra on cost = -log(prob) with a ordinary min-heap of sums, then convert back with exp. Same idea, extra floating-point caution. Bellman-Ford maximizing products also works but is O(nE) and rarely preferred.

## Edge Cases

- start_node == end_node: probability 1.0 without taking an edge
- No path: 0.0, not -1
- A long product of high probabilities beating a short low-probability edge
- Undirected: you must add both a->b and b->a with the same p

## Common Mistakes

- Minimizing hop count or summing probabilities
- Min-heap of positive probabilities, which pops the smallest (worst) path first
- Treating edges as directed
- Using best[nei] >= nxt and skipping a strictly better product because of float noise; compare with > and trust the input
- Returning 0 when start equals end

## Interview Takeaway

Maximum-probability path is Dijkstra on products: heap of negative probabilities, relax with multiplication, stop when the end pops.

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
