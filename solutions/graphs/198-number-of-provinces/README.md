# 198. Number of Provinces

LeetCode: https://leetcode.com/problems/number-of-provinces/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

n cities with an n by n adjacency matrix: isConnected[i][j] == 1 means a direct link (symmetric, 1s on the diagonal). A province is a connected component. Count how many provinces there are.

## Pattern Recognition

Connected components on an undirected graph given as a matrix. Union-Find while scanning the upper triangle, or DFS/BFS from each unvisited city. Union-Find counts by starting at n and decrementing on each successful union.

## Brute Force Approach

Same as optimal DFS: for each unvisited city, flood its component. The 'brute' of rescanning the whole matrix from every city without a visited array repeats work but still finds the right count if you are careful.

### Complexity

Time: O(n^3)

Space: O(n)

## Optimal Approach

parent[i] = i, provinces = n. For 0 <= i < j < n, if isConnected[i][j] and find(i) != find(j), link the roots and decrement provinces. Diagonal and the lower triangle are redundant because the matrix is symmetric. DFS alternative: visited array, increment a counter each time you start a new flood, and from city i walk every j with isConnected[i][j].

## Why It Works

A province is the transitive closure of 'directly connected'. Union-Find merges those closures; the number of remaining roots is the number of components. Starting at n and subtracting one per merge avoids a final pass over parent.

## Walkthrough

isConnected = [[1,1,0],[1,1,0],[0,0,1]]. Union 0-1: provinces 3->2. 0-2 and 1-2 are 0, skip. Answer 2. Three isolated cities (identity matrix) never union, answer 3. A full ones matrix unions down to 1.

## Complexity

Time: O(n^2)

Space: O(n)

## Alternative Approaches

DFS/BFS from each unvisited index. Slightly more natural if you already wrote number-of-islands; Union-Find shines when you already have the matrix and want an integer count with no recursion.

## Edge Cases

- n = 1: one province
- Identity matrix: n provinces
- All ones: one province
- Two blocks on the diagonal, zeros elsewhere: two provinces

## Common Mistakes

- Counting isConnected[i][i] as extra components
- Unioning i with j whenever i != j without checking the matrix
- DFS that forgets the matrix is 0/1 and treats missing lists as adjacency lists
- Returning n minus the number of edges instead of minus the number of unions

## Interview Takeaway

Provinces are connected components in an adjacency matrix; Union-Find or DFS both scan O(n^2) entries.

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
