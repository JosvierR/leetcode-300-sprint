# 300. Robot Bounded In Circle

LeetCode: https://leetcode.com/problems/robot-bounded-in-circle/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

A robot starts at the origin facing north and repeats a string of G (advance), L (turn left 90°), and R (turn right 90°) forever. Decide whether its path stays inside some circle of finite radius. If it walks off to infinity in a straight-ish drift, the path is unbounded.

## Pattern Recognition

Simulate one cycle, then use the net pose. The infinite path is bounded iff after one copy of the string the robot is back at the origin or is not facing north. A heading change of 90° or 270° closes after four cycles; 180° closes after two; a net translation while still facing north never comes back.

## Brute Force Approach

Run the instructions many times (for example four, or thousands) and see whether coordinates stay small. Four cycles is actually enough, but you have to argue why; simulating one cycle and applying the heading rule is the same fact without extra loops.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Encode headings as 0=N, 1=E, 2=S, 3=W with step vectors (0,1), (1,0), (0,-1), (-1,0). Walk the string once, turning with ±1 mod 4 and stepping on G. After the cycle, return True if (x, y) is (0, 0) or heading is not 0. That is the entire predicate.

## Why It Works

Repeating a rigid motion on the plane: translation T composed with rotation R. If R is a 90°/270° turn, R^4 is identity and the four translations cancel into a closed parallelogram (the robot returns to the origin facing north after four cycles). If R is 180°, two cycles suffice. If R is 0° (still north) then the motion is pure translation T; that is bounded only when T is the zero vector. Hence 'origin or not facing north' after one cycle. Facing south with a nonzero offset still bounds because the second cycle inverts the offset.

## Walkthrough

'GL': G to (0,1) facing north, L to face west. Not origin, heading != north -> True (it will cycle a square). 'GG': end at (0,2) facing north -> False, it marches up the y-axis. 'GGLLGG': G,G to (0,2) north, L,L to face south, G,G back to (0,0) south. Origin -> True even though heading is south. 'GR': G to (0,1), R face east, bounded (circles).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Execute the string four times and check that the pose is origin facing north, or that the Manhattan displacement after four cycles is 0. Same O(n), slightly more work, same theorem.

## Edge Cases

- Empty instruction string: stay at origin, bounded
- Only turns, no G: stay at origin
- Only G: unbounded unless the string is empty
- Net 180° turn with a leftover offset
- Net 0° turn that happens to return to origin (a self-cancelling out-and-back)

## Common Mistakes

- Requiring a return to the origin after one cycle, missing the 'turned but displaced' case
- Requiring the original heading, missing that a 90° turn still bounds
- Using a 4-cycle simulation but comparing floating positions with error
- Mixing up L/R so heading 1 is west instead of east; the boundedness test still often works, but walkthroughs fail
- Simulating forever without a termination argument

## Interview Takeaway

One cycle of the robot is enough: bounded iff it is back home or no longer facing north, because a residual rotation folds the path into a loop.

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
