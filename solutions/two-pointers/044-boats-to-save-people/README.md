# 044. Boats to Save People

LeetCode: https://leetcode.com/problems/boats-to-save-people/

Difficulty: Medium

Pattern: Two Pointers

Personal Status: TODO

## Problem in Plain English

Each person has a weight. A boat carries at most two people, and their combined weight cannot exceed a limit. Every person must be sent. Return the fewest boats. You may not put three light people in one boat even if they would fit by weight; the occupancy cap is two.

## Pattern Recognition

After sorting, the heaviest remaining person must go in some boat. Pair them with the lightest remaining person if they jointly fit; otherwise they go alone. Two pointers on the sorted array implement that greedy pairing. This is not a knapsack; the two-person cap makes the greedy choice locally obvious.

## Brute Force Approach

Search all partitions of the people into pairs and singles, checking weight. Exponential. Mention it only to justify greed: the search space is pairing.

### Complexity

Time: O(n!)

Space: O(n)

## Optimal Approach

Sort weights ascending. left is the lightest unused person, right the heaviest. Always board the person at right. If people[left] + people[right] <= limit, board left too and increment left. Always decrement right and increment the boat counter. When left == right, the last person still needs a boat; the <= in the loop covers that singleton.

## Why It Works

The heaviest remaining person is the hardest to pair. If they cannot sit with the current lightest, they cannot sit with anyone, so a solo boat is forced. If they can sit with the lightest, sending that pair is optimal: the lightest is the person most able to share, and saving them for later cannot reduce the boat count (they would only pair with someone easier). Sorting makes 'lightest' and 'heaviest' the two ends of the unused range.

## Walkthrough

people = [5, 3, 2, 2, 1], limit = 6. Sorted [1, 2, 2, 3, 5]. 1+5=6, they share a boat; left=1, right=3, boats=1. 2+3=5 <= 6, they share; left=2, right=2, boats=2. left == right, the remaining 2 goes alone, boats=3. Three boats.

## Complexity

Time: O(n log n)

Space: O(1)

## Edge Cases

- Everyone heavier than limit/2: no pairs, answer is n
- Everyone pairs perfectly with someone
- One person whose weight equals limit, plus many light people
- n == 1
- All weights equal to limit (solo boats) or equal to limit/2 (pairs if even n)

## Common Mistakes

- Trying to seat more than two people when several light weights sum to under the limit
- Looping while left < right and forgetting the last leftover person
- Pairing heaviest with next-heaviest instead of lightest
- Not sorting, then assuming the input ends are already min and max

## Interview Takeaway

With a two-person boat limit, sort and always try lightest-plus-heaviest; if they do not fit, the heaviest takes a boat alone.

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
