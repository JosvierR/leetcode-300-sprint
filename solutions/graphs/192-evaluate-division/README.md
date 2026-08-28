# 192. Evaluate Division

LeetCode: https://leetcode.com/problems/evaluate-division/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

You are told a list of division identities a/b = value, and then asked queries c/d. If the query variables appear in the identities, return the only consistent value of that quotient; if a variable is unknown or the two are in different connected pieces, return -1.0. Equations are consistent, so any path between two variables yields the same product of edge weights.

## Pattern Recognition

Weighted graph: each equation a/b = v is a directed edge a->b with weight v and the reverse b->a with 1/v. A query is a path product. DFS, BFS, or Union-Find with a running ratio to the parent all work. DFS per query is the usual board solution.

## Brute Force Approach

For each query, enumerate every simple path between the two variables and multiply weights. Correct under consistency, but you only need one path.

### Complexity

Time: O(Q * V!)

Space: O(V + E)

## Optimal Approach

Build the bidirectional weighted adjacency list. For query [a,b], if either variable never appeared, answer -1.0. Otherwise DFS from a looking for b, multiplying the edge weight on the way back. A seen set per query avoids cycles. If a == b and a is in the graph, DFS returns 1.0 immediately.

## Why It Works

If a/b = 2 and b/c = 3 then a/c = 6 because the products telescope: (a/b)*(b/c)=a/c. Walking the reverse edges inverts the ratio. Variables in different components have no chain of identities, so the product is undefined and the problem asks for -1.0. Consistency means you may stop at the first path.

## Walkthrough

equations a/b=2, b/c=3. Graph: a-2->b-3->c and the inverses. Query a/c: DFS a to b (weight 2) then b to c (weight 3), product 6. Query c/a: c-1/3->b-1/2->a, product 1/6. Query a/e: e is missing, -1.0. Query x/x with x unknown: -1.0, not 1.0, because x never appeared.

## Complexity

Time: O(Q * (V + E))

Space: O(V + E)

## Alternative Approaches

Union-Find: parent[x] and ratio[x] meaning x = ratio[x] * parent[x]. On find, path-compress and multiply ratios. On union, connect roots with the scale implied by the new equation. Queries become one find each. Floyd-Warshall on the variable set also works for small V.

## Edge Cases

- Query of a variable by itself: 1.0 only if that variable appeared in some equation
- Unknown variable in a query: -1.0
- Two known variables in different components: -1.0
- A chain of many variables; product can be a small float

## Common Mistakes

- Returning 1.0 for a/a when a was never in the equations
- Forgetting reverse edges, so b/a cannot be answered from a/b
- Reusing a global seen set across queries
- Dividing the wrong way on the reverse edge (weight should be 1/v, not -v)

## Interview Takeaway

Division identities are a weighted graph; a query is a path product, and missing nodes are -1, including a/a for an unknown a.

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
