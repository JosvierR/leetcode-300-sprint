# Study Guide

This is a pattern guide for the 300 problems in this repository. The goal is not to memorize 300 answers. The goal is to recognize the shape of a problem quickly and pick the right tool under interview pressure.

Each section covers: when to reach for the pattern, typical complexity, interview signals, common mistakes, and representative sprint problems.

## Arrays and Hashing

**When to recognize it.** You need frequency counts, membership tests, grouping by a derived key, or a complement lookup. Scanning twice would be quadratic, and the extra memory of a hash map is usually acceptable.

**Typical complexity.** O(n) time with O(n) extra space. Sorting plus a linear scan is O(n log n) when a hash map is not needed.

**Interview signals.** "Find the pair that sums to target." "Group anagrams." "First missing positive." "Does this array contain a duplicate?" Anything that says "in linear time" and involves lookup.

**Common mistakes.** Using a hash set when you still need the index. Mutating a map while iterating it. Forgetting that `0` and missing keys are different. Sorting when the interviewer asked for O(n).

**Representative problems.** 001 Two Sum, 004 Group Anagrams, 006 Product of Array Except Self, 008 Longest Consecutive Sequence, 022 First Missing Positive.

## Two Pointers

**When to recognize it.** The input is sorted, or you can sort it without breaking the answer. You are shrinking a range, reversing in place, or pairing the smallest remaining value with the largest.

**Typical complexity.** O(n) after any required sort. O(1) extra space.

**Interview signals.** Sorted array. Palindrome checks. "Container with most water." Remove duplicates in place. Opposite ends of an array moving toward the center.

**Common mistakes.** Forgetting to skip duplicates in 3Sum. Moving both pointers when you should move one. Off-by-one when writing in place. Assuming the array is sorted when it is not.

**Representative problems.** 031 Valid Palindrome, 033 3Sum, 034 Container With Most Water, 035 Trapping Rain Water, 045 4Sum.

## Sliding Window

**When to recognize it.** You want the longest, shortest, or best contiguous subarray or substring that satisfies a constraint. The constraint is monotonic: growing the window only makes it "worse" or "better" in one direction.

**Typical complexity.** O(n) time because each index enters and leaves the window at most once. Space is the alphabet size or the number of distinct keys in the window.

**Interview signals.** "Longest substring without repeating characters." "Minimum window that covers t." At most k distinct, at most k zeros flipped, product less than k.

**Common mistakes.** Updating the answer before the window is valid, or after it has already become invalid. Forgetting to shrink on the left. Using a count map and not deleting keys that hit zero. Off-by-one length (`right - left + 1`).

**Representative problems.** 047 Longest Substring Without Repeating Characters, 048 Longest Repeating Character Replacement, 050 Minimum Window Substring, 051 Sliding Window Maximum, 056 Subarray Product Less Than K.

## Stack

**When to recognize it.** Nested structure, matching pairs, deferred work, or parsing with operators of different precedence. The last thing you opened is the first thing you must close.

**Typical complexity.** O(n) time and O(n) space.

**Interview signals.** Parentheses. Path simplification. Decode a nested string. Evaluate RPN. Calculators.

**Common mistakes.** Forgetting the empty-stack case. Not pushing a sentinel. Treating a closing token as if a matching opener must already exist without checking.

**Representative problems.** 061 Valid Parentheses, 063 Evaluate Reverse Polish Notation, 069 Decode String, 070 Simplify Path, 071 Basic Calculator.

## Monotonic Stack

**When to recognize it.** For each index you need the next greater, previous smaller, or the largest rectangle that uses this bar as the minimum. The stack stores indices in increasing or decreasing order of value.

**Typical complexity.** O(n) because each index is pushed and popped once.

**Interview signals.** "Next greater element." Daily temperatures. Histogram rectangle. Sum of subarray minimums. 132 pattern.

**Common mistakes.** Storing values instead of indices when you later need a width. Using a strict vs non-strict comparison incorrectly, which double-counts equal bars. Forgetting a sentinel 0 at the end of a histogram.

**Representative problems.** 065 Daily Temperatures, 067 Largest Rectangle in Histogram, 073 Remove K Digits, 076 Next Greater Element II, 078 Sum of Subarray Minimums.

## Binary Search

**When to recognize it.** The answer lives in a monotonic search space. That space might be the array itself, or it might be a capacity, a speed, a day count, or a distance. You need a predicate `feasible(mid)` that flips from false to true exactly once.

**Typical complexity.** O(log n) on a sorted array. O(n log R) when you binary search a numeric range and scan the input to test feasibility.

**Interview signals.** Sorted array. Rotated sorted array. "Minimize the maximum." Koko eating bananas. Ship packages within D days. Peak element.

**Common mistakes.** Infinite loops from `low = mid` instead of `mid + 1`. Returning `mid` when the problem wants the leftmost index. Searching the matrix as 2D instead of as a virtual 1D array. Forgetting duplicates in rotated search.

**Representative problems.** 081 Binary Search, 083 Koko Eating Bananas, 085 Search in Rotated Sorted Array, 087 Median of Two Sorted Arrays, 093 Split Array Largest Sum.

## Linked Lists

**When to recognize it.** You must reorder, reverse, or detect structure with O(1) extra memory. Dummy nodes protect the head. Fast and slow pointers find the middle or a cycle.

**Typical complexity.** O(n) time, O(1) extra space unless you copy nodes.

**Interview signals.** Reverse in groups. Remove the nth from the end. Merge k lists. Copy a list with random pointers. Cycle detection.

**Common mistakes.** Losing the next pointer before reversing. Forgetting a dummy when the head can be deleted. Off-by-one on "nth from end." Not reconnecting the second half after reversing it.

**Representative problems.** 101 Reverse Linked List, 104 Remove Nth Node From End of List, 107 Linked List Cycle, 109 LRU Cache, 115 Reverse Nodes in k Group.

## Trees

**When to recognize it.** Hierarchical data. The answer at a node depends on answers from the left and right children. You return information upward, or you accumulate a global answer on the side.

**Typical complexity.** O(n) time. Recursion depth is O(h), which is O(n) in the worst case.

**Interview signals.** Diameter, max path sum, serialize, right side view, flatten to linked list, distance K.

**Common mistakes.** Confusing what a recursive call returns with the global answer. Using a node's value twice in a path. Forgetting null children. BFS without tracking level size.

**Representative problems.** 121 Invert Binary Tree, 123 Diameter of Binary Tree, 128 Binary Tree Level Order Traversal, 134 Binary Tree Maximum Path Sum, 135 Serialize and Deserialize Binary Tree.

## BST

**When to recognize it.** Left subtree values are strictly less, right are strictly greater. Inorder traversal yields sorted order. The lowest common ancestor is the node where the two values split.

**Typical complexity.** O(h) for search, insert, and delete. O(n) to validate or flatten.

**Interview signals.** Validate BST. Kth smallest. Insert/delete a node. Range sum. Iterator over a BST.

**Common mistakes.** Checking only parent vs child instead of a running min/max bound. Using `<=` when the tree forbids duplicates. Deleting a two-child node without replacing it with the inorder successor or predecessor.

**Representative problems.** 127 Lowest Common Ancestor of a BST, 131 Validate Binary Search Tree, 132 Kth Smallest Element in a BST, 142 Binary Search Tree Iterator, 145 Delete Node in a BST.

## Heap

**When to recognize it.** Repeatedly need the current min or max. Streaming data. "K closest", "kth largest", merge k sorted lists, median of a stream.

**Typical complexity.** Building a heap is O(n). n insertions into a size-k heap is O(n log k). Two heaps for median are O(log n) per insertion.

**Interview signals.** Top k. Schedule tasks with cooldowns. Last stone weight. Merge k lists.

**Common mistakes.** Python's `heapq` is a min-heap, so max-heap requires negation. Forgetting to re-push a remaining task count. Comparing the wrong tuple field.

**Representative problems.** 110 Merge k Sorted Lists, 151 Kth Largest Element in an Array, 152 K Closest Points to Origin, 153 Find Median from Data Stream, 154 Task Scheduler.

## Intervals

**When to recognize it.** Ranges on a line. Overlap, merge, insert, or cover with as few resources as possible. Sorting by start or by end is almost always the first move.

**Typical complexity.** O(n log n) from the sort, then a linear sweep.

**Interview signals.** Merge intervals. Insert interval. Non-overlapping intervals. Minimum arrows. Meeting rooms / groups.

**Common mistakes.** Sorting by the wrong endpoint. Using `<` when touching endpoints still overlap, or vice versa. Forgetting to emit the last open interval.

**Representative problems.** 157 Merge Intervals, 158 Insert Interval, 159 Non overlapping Intervals, 161 Divide Intervals Into Minimum Number of Groups, 162 Minimum Number of Arrows to Burst Balloons.

## Greedy

**When to recognize it.** A local choice is safe because of an exchange argument or a clear invariant: jump as far as you can, take the cheapest next ticket window, assign the smallest boat leftover to the heaviest person.

**Typical complexity.** Usually O(n) or O(n log n) if you sort first.

**Interview signals.** Jump game. Gas station. Partition labels. Hand of straights. Task scheduler.

**Common mistakes.** Claiming greediness without an invariant. Sorting when a linear scan already has the answer. Stopping a jump-game scan one index too early.

**Representative problems.** 163 Jump Game, 164 Jump Game II, 165 Gas Station, 167 Partition Labels, 168 Merge Triplets to Form Target Triplet.

## DFS

**When to recognize it.** Explore a graph or grid as far as possible, mark visited, then back up. Connected components, flood fill, tree recursion, and "can I reach" questions.

**Typical complexity.** O(V + E). On a grid, O(m n).

**Interview signals.** Number of islands. Max area of island. Surrounded regions. Clone graph. Keys and rooms.

**Common mistakes.** Not marking visited before recursion, which explodes on cycles. Mutating the input vs using a visited set inconsistently. Stack overflow on a large grid if you forget that recursion depth can be O(m n).

**Representative problems.** 171 Number of Islands, 172 Clone Graph, 173 Max Area of Island, 175 Surrounded Regions, 191 Keys and Rooms.

## BFS

**When to recognize it.** Shortest path in an unweighted graph. Level-order expansion. Multi-source starts (rotting oranges, 01 matrix). Word ladder as an implicit graph.

**Typical complexity.** O(V + E). Each node is enqueued once.

**Interview signals.** Rotting oranges. Shortest path in a binary matrix. Open the lock. Word ladder. As far from land as possible.

**Common mistakes.** Using DFS for shortest path. Not tracking distance separately from the queue. Visiting a node only when popping instead of when pushing, which re-enqueues duplicates. Forgetting 8-directional vs 4-directional movement.

**Representative problems.** 176 Rotting Oranges, 183 Word Ladder, 190 Open the Lock, 196 Shortest Path in Binary Matrix, 197 01 Matrix.

## Topological Sort

**When to recognize it.** Directed edges mean prerequisites. You need a valid order, or you need to know whether a cycle makes an order impossible.

**Typical complexity.** O(V + E) with Kahn's algorithm or DFS coloring.

**Interview signals.** Course schedule. Alien dictionary style constraints. Eventual safe states (nodes that do not reach a cycle).

**Common mistakes.** Reversing the edge direction. Counting a node as visited in the DFS path sense vs the global sense. Returning a partial order when a cycle exists.

**Representative problems.** 178 Course Schedule, 179 Course Schedule II, 181 Find Eventual Safe States.

## Union Find

**When to recognize it.** Connectivity queries, merging sets, or "does this edge create a cycle in an undirected graph?" Redundant connection, number of provinces, accounts merge, MST via Kruskal.

**Typical complexity.** Almost O(1) per operation with path compression and union by rank. Building the answer is O(n α(n)) plus any sorting.

**Interview signals.** Undirected cycle. Connected components without an explicit DFS. Merging emails that share an address.

**Common mistakes.** Forgetting path compression. Union by size/rank implemented backwards. Comparing nodes before finding their roots.

**Representative problems.** 182 Redundant Connection, 193 Accounts Merge, 198 Number of Provinces, 201 Find if Path Exists in Graph.

## Dijkstra

**When to recognize it.** Weighted shortest path with non-negative weights. Network delay, cheapest flights (sometimes Bellman-Ford / DP instead when there is a hop limit), path with minimum effort.

**Typical complexity.** O((V + E) log V) with a binary heap.

**Interview signals.** Positive edge weights. "Minimum time for a signal to reach all nodes." Probability as a product can be turned into a max-heap search.

**Common mistakes.** Using Dijkstra with negative weights. Not skipping stale heap entries. Treating effort as a sum instead of a running maximum. Using visited too early when a later cheaper path can still arrive.

**Representative problems.** 186 Network Delay Time, 189 Cheapest Flights Within K Stops, 200 Path With Minimum Effort, 205 Path with Maximum Probability.

## Minimum Spanning Tree

**When to recognize it.** Connect all points/nodes with minimum total cost. No need for a path between two specific nodes, just a tree over everyone.

**Typical complexity.** Kruskal O(E log E). Prim O(E log V) with a heap.

**Interview signals.** Min cost to connect all points. Manhattan distance between coordinates. Undirected weighted graph, connect all vertices.

**Common mistakes.** Using Dijkstra when you needed an MST, or vice versa. Forgetting that MST is for undirected graphs. Adding an edge that would form a cycle in Kruskal.

**Representative problems.** 185 Min Cost to Connect All Points.

## Backtracking

**When to recognize it.** Enumerate combinations, permutations, partitions, or placements. You make a choice, recurse, then undo the choice. Constraints prune the tree.

**Typical complexity.** Exponential in the worst case. Mention pruning in the interview; it is the difference between a timeout and an accepted answer.

**Interview signals.** Subsets. Permutations. Combination sum. N-Queens. Palindrome partitioning. Restore IP addresses.

**Common mistakes.** Forgetting to undo. Using a shared list without copying it into the answer. Not skipping duplicates in Subsets II / Combination Sum II. Allowing reuse when the problem forbids it, or forbidding reuse when coins may be reused.

**Representative problems.** 206 Subsets, 207 Combination Sum, 211 Word Search, 214 N Queens, 218 Restore IP Addresses.

## Trie

**When to recognize it.** Prefix queries, word search in a board, replacing roots in a sentence, XOR maximization with bit prefixes.

**Typical complexity.** O(total characters) to build. Queries are O(length of the word).

**Interview signals.** "Starts with." Add and search words with `.` wildcards. Word search II. Replace words with the shortest root.

**Common mistakes.** Storing full words at every node instead of a terminal flag. Not pruning a board cell after a word is found in Word Search II, which TLE's. Mixing character indexes with children dictionaries inconsistently.

**Representative problems.** 221 Implement Trie Prefix Tree, 222 Design Add and Search Words Data Structure, 223 Word Search II, 224 Maximum XOR of Two Numbers in an Array, 225 Replace Words.

## 1D DP

**When to recognize it.** The answer at index i depends on a few earlier answers. Linear structure: houses in a row, coins, decode ways, climbing stairs, stock prices.

**State.** Usually `dp[i]` = best answer using the first i items, or ending at i.

**Transition.** Write `dp[i]` from `dp[i-1]`, `dp[i-2]`, or from all `dp[j]` with j < i.

**Base cases.** Empty prefix, first house, amount 0.

**Traversal.** Left to right unless the recurrence looks backward.

**Space.** Often two rolling variables instead of a full array.

**Interview signals.** "Maximum sum of a subsequence with no two adjacent." Coin change. Word break. Longest increasing subsequence.

**Common mistakes.** Off-by-one on the first index. Using `max` where you needed `min` and initializing with 0 instead of infinity. Mixing "ending at i" with "using the first i."

**Representative problems.** 226 Climbing Stairs, 228 House Robber, 233 Coin Change, 236 Longest Increasing Subsequence, 249 Best Time to Buy and Sell Stock IV.

## 2D DP

**When to recognize it.** Two sequences, a grid, or a range. State has two indices: `dp[i][j]`.

**State.** `dp[i][j]` might mean first i of s vs first j of t, or subarray i..j, or cell (i, j) on a grid.

**Transition.** From neighbors: left, up, diagonal, or from split points k in (i, j).

**Base cases.** Empty string, first row/column, length-1 intervals.

**Traversal.** For grid DP, top-left to bottom-right. For interval DP, increasing interval length.

**Space.** One rolling row when the transition only needs the previous row.

**Interview signals.** Unique paths. Edit distance. Longest common subsequence. Burst balloons. Regular expression matching. Dungeon game.

**Common mistakes.** Filling intervals in the wrong order so `dp[i][k]` is still unset. Treating `dp[i][j]` as inclusive when the code used prefixes. Forgetting that regex `*` binds to the previous token, not the current one.

**Representative problems.** 251 Unique Paths, 253 Longest Common Subsequence, 255 Edit Distance, 257 Regular Expression Matching, 259 Burst Balloons.

## Bit Manipulation

**When to recognize it.** Flags, subsets as masks, XOR tricks, counting bits, reversing bits, adding without `+`.

**Typical complexity.** O(1) for word-size operations. O(n) to scan an array. O(2^n * n) for subset DP on masks.

**Interview signals.** Single number (XOR). Hamming distance. Sum of two integers without plus. Maximum XOR. Bitwise AND of a range.

**Common mistakes.** Using arithmetic right shift when you needed a logical 32-bit shift. Forgetting Python integers are unbounded, so mask with `0xFFFFFFFF` when the problem is 32-bit. `n & (n - 1)` off-by-one when counting bits.

**Representative problems.** 012 Single Number, 271 Number of 1 Bits, 272 Counting Bits, 274 Sum of Two Integers, 294 Bitwise AND of Numbers Range.

## Math

**When to recognize it.** Number theory, geometry on a plane, parsing numeric strings, primes, trailing zeros, robot on a plane.

**Typical complexity.** Depends: sieve is O(n log log n), gcd is logarithmic, geometry often O(n^2).

**Interview signals.** Count primes. Trailing zeroes of n!. Palindrome number without converting to a string. Max points on a line. Fraction to recurring decimal. Robot bounded in a circle.

**Common mistakes.** Integer overflow assumptions imported from Java/C++. Division truncating toward zero vs floor. Slope as a float instead of a reduced fraction. Forgetting that `0` is a palindrome and that negative numbers are not.

**Representative problems.** 281 Factorial Trailing Zeroes, 284 Max Points on a Line, 296 Valid Number, 297 Fraction to Recurring Decimal, 299 Count Primes, 300 Robot Bounded In Circle.

## Interview habits that transfer across patterns

1. Restate the constraint that makes the brute force illegal: n is 10^5, so O(n^2) dies.
2. Name the invariant before you code: "the stack is decreasing", "the window is always valid", "dp[i] uses the first i coins".
3. Pick a tiny example and walk it. If you cannot, you do not understand the transition yet.
4. After coding, hit empty input, one element, all duplicates, and the maximum constraint.

Then open the next problem with `python scripts/next_problem.py` and solve it on LeetCode before reading the reference.
