# 068. Asteroid Collision

LeetCode: https://leetcode.com/problems/asteroid-collision/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Asteroids move on a line. Positive values go right, negatives go left, magnitude is size. Two collide only if a right-going one is immediately followed (in the remaining line) by a left-going one. The smaller explodes; equal sizes both explode. Same-direction rocks never meet, and a left-goer followed by a right-goer fly apart.

## Pattern Recognition

The surviving prefix is a stack. A new left-moving rock can only collide with right-moving rocks at the top. Keep exploding the top while it is smaller, until the new rock dies, both die, or the top is left-moving / empty.

## Brute Force Approach

Repeatedly scan the array and remove the first colliding pair until a pass finds none. Each pass is O(n) and there can be O(n) explosions.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Push rocks as they come. Collision is possible only when the stack top is positive and the new rock is negative. Compare sizes: pop the top if it is smaller and keep going; if equal, pop and kill the new rock; if the top is larger, only the new rock dies. Otherwise append. Left-moving rocks and empty stack never collide with a new right-mover.

## Why It Works

After processing a prefix, the stack is a stable sequence: some number of left-movers, then right-movers (or one of those groups empty). A new right-mover just joins the right-going suffix. A new left-mover must fight that suffix from the nearest opponent outward. Each rock is pushed once and popped at most once.

## Walkthrough

asteroids = [4, 5, -3, -6, 2]

- 4: push. [4]
- 5: same direction, push. [4, 5]
- -3: collides with 5. 5 > 3, -3 dies. [4, 5]
- -6: collides with 5. 5 < 6, pop 5. Still alive, collides with 4. 4 < 6, pop 4. Stack empty, push -6. [-6]
- 2: opposite directions but they move apart (left then right). Push. [-6, 2]

Survivors [-6, 2].

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- All positive or all negative: no collisions.
- Equal magnitude: both explode, stack does not keep either.
- [-2, 1] does not collide.
- A large left-mover can destroy an entire right-going suffix.

## Common Mistakes

- Colliding when the top is negative and the new rock is positive.
- Comparing stack[-1] < rock instead of stack[-1] < -rock, mixing signed values.
- Breaking after one explosion instead of continuing the while loop.
- Pushing a rock that already died in an equal-size collision.

## Interview Takeaway

Only a right-going top versus a new left-going rock collides; resolve that duel in a loop before pushing.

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
