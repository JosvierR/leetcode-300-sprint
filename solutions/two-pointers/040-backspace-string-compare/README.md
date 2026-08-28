# 040. Backspace String Compare

LeetCode: https://leetcode.com/problems/backspace-string-compare/

Difficulty: Easy

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Two strings are typed on a keyboard where '#' means backspace. A backspace erases the previous remaining character if there is one, and does nothing at the start of the line. Decide whether the two strings produce the same final text. Compare them using constant extra memory, not by rebuilding both strings.

## Pattern Recognition

A backspace deletes a character that was written earlier, so the survivors are easiest to discover from the right: each '#' skips one upcoming (leftward) kept character. Two reverse pointers plus a skip counter per string simulate the typing without a stack. That is the O(1)-space two-pointer version of a stack simulation.

## Brute Force Approach

Replay each string into a stack: push letters, pop on '#'. Compare the two stacks. Clear and correct, but O(n) extra space, which this sprint is meant to avoid.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Start i at the end of s and j at the end of t. To find the next character that actually remains in a string, walk left: increment skip on '#', decrement skip and keep walking when skip is positive (that character is deleted), and stop on a character with skip == 0. After both strings have a candidate, they must be equal (or both exhausted). Then step one more index left and repeat. A mismatch or one string running out early is false.

## Why It Works

Reading right to left, a run of k backspaces deletes the next k ordinary characters you meet. Characters beyond that run survive, which is exactly the final string in reverse. Comparing those surviving characters pairwise from the tail is necessary and sufficient for equality. The skip counter is the number of deletions still owed, so you never store the surviving prefix.

## Walkthrough

s = 'bx#y#z', t = 'bz'. i starts at 'z', skip 0, keep z. j starts at 'z', keep z. Match; step left. i is now '#': skip=1, next is 'y' consumed, next is '#': skip=1, next is 'x' consumed, next is 'b' with skip 0, keep b. j is now 'b', keep b. Match. Both next_kept calls fall off the left end. True. Final texts are both 'bz'.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Stack (or a Python list used as one) for each string is the straightforward O(n) space solution and a good fallback if constant space is not required.

## Edge Cases

- Leading backspaces that erase nothing
- A string of only '#' characters: empty result
- One string empty after processing, the other not
- Backspaces that cancel the entire prefix, leaving a suffix that must still match
- Identical raw strings that are trivially equal

## Common Mistakes

- Building the cleaned strings and claiming O(1) space
- Scanning forward: you cannot know whether a character will be deleted later
- Forgetting to consume skip when you pass an ordinary character
- Comparing lengths of the raw strings instead of the surviving streams

## Interview Takeaway

Backspaces delete earlier characters, so compare the two strings from the right with a skip count instead of allocating stacks.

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
