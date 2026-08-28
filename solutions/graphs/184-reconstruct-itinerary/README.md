# 184. Reconstruct Itinerary

LeetCode: https://leetcode.com/problems/reconstruct-itinerary/

Difficulty: Hard

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A list of airline tickets [from, to], possibly with duplicate routes. You must use every ticket exactly once, start at JFK, and among all Eulerian paths that do that, return the lexicographically smallest airport sequence.

## Pattern Recognition

Hierholzer's algorithm for an Eulerian path in a directed multigraph. At each airport, always leave via the currently smallest unused destination (min-heap). Recurse first, append the airport after all unused tickets from here are spent (postorder). Reverse the append list at the end. Greedy 'always take the smallest next airport' without the postorder stall-and-rewind gets stuck in a dead-end too early.

## Brute Force Approach

Backtracking: from the current city, try unused tickets in sorted order, mark used, recurse, undo. First complete path in that order is the lexical answer. Correct but factorial in the worst multigraph. Sorting tickets globally and then searching is still exponential.

### Complexity

Time: O(E!)

Space: O(E)

## Optimal Approach

Push every destination onto a min-heap keyed by airport (defaultdict of heaps). DFS from JFK: while this airport still has a heap entry, pop the smallest destination and recurse. Only when the heap is empty, append the airport to `route`. After the walk, reverse `route`. Each ticket is popped once, so it is used exactly once. Duplicate tickets are separate heap entries, which is what you want.

## Why It Works

Hierholzer walks unused edges until it stalls (no unused outgoing edge). The stall point is the current end of the path; you then unwind and splice remaining unused tours from earlier vertices. Appending on exit records that stall order; reversing yields the forward itinerary. Taking the smallest unused edge at each pop enforces lexical order among Eulerian paths because any leftover larger edge is explored only after smaller ones are exhausted from that vertex — and the postorder placement puts dead-end spurs in the right slot instead of prefixing them.

## Walkthrough

Tickets JFK->AAA, JFK->BBB, BBB->JFK. Heaps: JFK=[AAA,BBB], BBB=[JFK], AAA=[]. DFS(JFK) pops AAA first (smaller). DFS(AAA) has no edges, appends AAA. Then JFK pops BBB. DFS(BBB) pops JFK. DFS(JFK) now has an empty heap, appends JFK. BBB appends BBB. Original JFK appends JFK. route=[AAA, JFK, BBB, JFK]; reverse = [JFK, BBB, JFK, AAA]. That uses all three tickets. Naive greedy JFK->AAA would die at AAA with unused BBB tickets; Hierholzer's postorder is what delayed AAA until the BBB loop was recorded.

## Complexity

Time: O(E log E)

Space: O(E)

## Alternative Approaches

Keep a sorted list (or deque after sorting) per airport and pop from the left. Same algorithm, O(E log E) only in the initial sorts. Backtracking is a fallback if Hierholzer is unfamiliar, not the intended solution.

## Edge Cases

- Single ticket JFK->SFO: [JFK, SFO]
- Duplicate tickets JFK->JFK twice: both loops must appear
- A dead-end airport that is lex-smaller than a necessary cycle: Hierholzer still finishes the cycle first in the reversed sense
- Airports that are never a source: they only appear as destinations

## Common Mistakes

- Sorting neighbor lists once and iterating without removing used edges, which reuses tickets
- Greedy DFS that appends the airport on entry (preorder) instead of on exit
- Using a set of destinations and dropping duplicates, which deletes parallel tickets
- Forgetting to reverse the postorder list
- Starting at the lex-smallest airport instead of JFK

## Interview Takeaway

Reconstruct itinerary: Hierholzer with min-heaps, postorder append, reverse; each ticket pops once.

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
