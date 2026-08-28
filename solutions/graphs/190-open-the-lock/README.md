# 190. Open the Lock

LeetCode: https://leetcode.com/problems/open-the-lock/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

A four-wheel lock shows digits 0000 through 9999. From any display you may roll one wheel one step forward or back (9 wraps to 0). Some codes are dead ends and must never be landed on, including the start if it is listed. Return the fewest rolls to reach the target, or -1 if it is impossible.

## Pattern Recognition

Unweighted shortest path on an implicit graph: 10^4 nodes, each with 8 neighbors (four wheels times two directions). BFS from 0000, skipping dead ends and already-seen codes.

## Brute Force Approach

DFS or recursive search of roll sequences. Without a distance map you do not know you have the shortest, and the 8-way branching is huge. You could Dijkstra with unit weights, which is BFS in disguise and slower.

### Complexity

Time: O(8^d)

Space: O(10^4)

## Optimal Approach

Put dead ends in a set. If 0000 is dead, return -1. BFS triples (code, turns) from 0000, marking a code seen when you enqueue it. For each of the four positions, produce the wrap-around plus-one and minus-one neighbors. First time you dequeue the target, turns is the answer. Empty queue means impossible.

## Why It Works

Every roll costs one, so the first time BFS reaches a code it has used the minimum rolls. Seen plus dead-end skips prevent revisiting a 4-digit string; with unit edges that is safe. Wrap-around is modular arithmetic on a single digit, not on the integer value of the code.

## Walkthrough

target '0002', deadends empty. Dequeue '0000' at 0 turns; not the target. Eight neighbors include '0001' (last wheel +1) and '0009' (last wheel -1), both enqueued at 1. Dequeue '0001'; last wheel +1 produces '0002' at 2 turns. Dequeue '0002' and return 2. If instead deadends contained '0001', that code would never enter the queue and the search would wrap the other way: 0000->0009->0008->...->0002 in 8 turns. If '0000' itself is dead, return -1 before searching.

## Complexity

Time: O(10^4)

Space: O(10^4)

## Alternative Approaches

Bidirectional BFS from 0000 and from target, meeting in the middle, same complexity, sometimes fewer expansions.

## Edge Cases

- target is 0000 and not a dead end: answer 0
- 0000 is in deadends: answer -1 even if target is 0000
- target itself is a dead end: unreachable, -1
- Wheel wrap 0<->9

## Common Mistakes

- Forgetting % 10 so 9+1 becomes 10 instead of 0
- Not treating 0000 as a dead end when it is listed
- Marking visited only on dequeue, which floods the queue with duplicate codes
- Mutating the string as a list of ints then joining wrong

## Interview Takeaway

Lock wheels are an implicit 8-regular graph on 10000 nodes; BFS from 0000 with a dead-end set is the shortest sequence of rolls.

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
