# 203. Critical Connections in a Network

LeetCode: https://leetcode.com/problems/critical-connections-in-a-network/

Difficulty: Hard

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

An undirected connected graph of n servers and a list of links. A critical connection is a link whose removal splits the network into two components (a bridge). Return every such link. Links that sit on a cycle are not critical because an alternate path remains.

## Pattern Recognition

Tarjan bridges. DFS timestamps: disc[u] is the discovery time of u, low[u] is the earliest disc time reachable from u's subtree including one back edge. Tree edge u-v is a bridge iff low[v] > disc[u], meaning v's subtree cannot climb to u or above without that edge. Skip the parent so the undirected tree edge is not mistaken for a back edge.

## Brute Force Approach

For each edge, temporarily drop it and BFS/DFS to see if the graph is still connected. O(E*(V+E)), too slow for n and E in the 10^5 range this problem uses.

### Complexity

Time: O(E (V + E))

Space: O(V + E)

## Optimal Approach

Build undirected adjacency. disc and low start at -1. DFS from 0 (the graph is connected). On entry, set disc = low = time, increment time. For each neighbor: ignore parent; if unvisited, recurse, then low[node] = min(low[node], low[nei]), and if low[nei] > disc[node] record [node, nei] as a bridge; if already visited, it is a back edge, low[node] = min(low[node], disc[nei]). Using disc[nei] not low[nei] on back edges is the standard bridge formulation (avoids walking through another subtree's low).

## Why It Works

After exploring v's subtree, low[v] is the smallest discovery time v can reach without using the parent edge u-v. If that value is still strictly larger than disc[u], nothing in v's subtree has a back edge to u or an ancestor of u, so u-v is the only connection between that subtree and the rest of the graph. Equality low[v] == disc[u] means a back edge landed on u, so u-v sits on a cycle and is not a bridge. The parent skip is mandatory in an undirected graph or every tree edge looks like a back edge to the parent.

## Walkthrough

n=4, edges 0-1, 1-2, 2-0, 1-3. DFS 0 (disc/low 0) -> 1 (1) -> 2 (2). From 2, neighbor 0 is visited and not parent: back edge, low[2]=min(2, disc[0]=0)=0. Return to 1: low[1]=min(1,0)=0; low[2]=0 is not > disc[1]=1, so 1-2 is not a bridge. From 1 visit 3 (disc 3). 3 has no other edges; low[3]=3 > disc[1]=1, so 1-3 is a bridge. Return to 0: low[0]=min(0,0)=0; 0-1 is not a bridge because low[1]=0 is not > 0. Answer [[1,3]]. The triangle edges stay.

## Complexity

Time: O(n + E)

Space: O(n + E)

## Alternative Approaches

Naive 'delete each edge and test connectivity' is the brute you mention first, then replace with one DFS. There is no simpler linear algorithm; if you cannot recall Tarjan, say so and write the brute, then try timestamps.

## Edge Cases

- A single edge n=2: that edge is a bridge
- A pure cycle: no bridges
- A chain: every edge is a bridge
- A cycle with a dangling path: every dangling edge is a bridge
- Output order of pairs and endpoints is unrestricted

## Common Mistakes

- Updating low with low[nei] on a back edge instead of disc[nei]
- Using >= instead of > and marking cycle edges as bridges (or the opposite)
- Not skipping the parent, so every edge looks like a cycle
- Running the O(E^2) remove-and-check connectivity method
- Treating the graph as directed

## Interview Takeaway

Bridges are Tarjan: tree edge u-v is critical iff low[v] > disc[u]; never treat the parent as a back edge.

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
