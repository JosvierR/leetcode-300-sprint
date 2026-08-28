# 132. Kth Smallest Element in a BST

LeetCode: https://leetcode.com/problems/kth-smallest-element-in-a-bst/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

In a BST, inorder visits values from smallest to largest. The k-th node you visit in that order is the k-th smallest value. Return it.

## Pattern Recognition

Inorder DFS with a countdown. The recursive calls do not return the answer; they RETURN nothing useful. A nonlocal `remaining` / `answer` pair is the accumulation: after finishing the left subtree you 'visit' this node, decrement, and maybe stop. Early `remaining == 0` cuts the rest of the walk. This is the opposite of maxDepth, where the return was the payload.

## Brute Force Approach

Inorder into a list of all n values, then index `k-1`. Simple, always O(n) extra memory. Fine for interviews if n is small; the countdown version can stop at k and uses O(h) stack only.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Walk left, process node, walk right. Processing means `remaining -= 1`; when it hits 0, store `node.val` and stop descending. The helper's return is unused (None). The global/nonlocal is the visit count and the captured value. Start remaining at k so the k-th visit is the answer.

## Why It Works

BST inorder is sorted by construction. The k-th visit is therefore the k-th smallest, with no extra selection logic. You do not need heap or sort. Stopping early is optional correctness-wise but is what interviewers expect when they mention 'inorder count'.

## Walkthrough

BST: 5, left 3 (left 2, right 4), right 7. k=4. Inorder hits 2 first: remaining 3. Then 3: remaining 2. Then 4: remaining 1. Then 5: remaining 0, answer=5, skip the right of 5. The calls on 7 never run. Recursive returns were all None; remaining and answer lived outside the frames.

## Complexity

Time: O(h + k)

Space: O(h)

## Alternative Approaches

Iterative inorder with an explicit stack: push left spine, pop, count, push right. Same early stop, O(h) space. Follow-up with node subtree sizes: jump left/right in O(h) per query after O(n) preprocess.

## Edge Cases

- k = 1: leftmost node
- k = n: rightmost node
- Skewed left tree: k=1 still walks to the leftmost leaf
- Root-only tree: k must be 1

## Common Mistakes

- Preorder or postorder counting, which is not sorted order
- Off-by-one: decrementing in the wrong place relative to the left recursion
- Building the full list when the interview asked for O(h) extra space
- Not stopping after finding k, which is only a performance miss, not always a bug

## Interview Takeaway

kth smallest: inorder visit count is GLOBAL; the recursive call returns nothing. Do not try to return height-style numbers here.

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
