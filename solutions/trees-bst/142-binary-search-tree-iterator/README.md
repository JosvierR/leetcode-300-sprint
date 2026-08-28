# 142. Binary Search Tree Iterator

LeetCode: https://leetcode.com/problems/binary-search-tree-iterator/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Build an iterator that yields a BST's values in sorted (inorder) order, one at a time. next returns the next smallest value; hasNext reports whether any remain. Do not dump the whole tree into an array up front if you can help it.

## Pattern Recognition

Controlled inorder with an explicit stack of the left spine. The stack top is the next node to emit. After emitting, push the left spine of that node's right child — the same move a recursive inorder would make.

## Brute Force Approach

Run a full inorder traversal in the constructor, store values in a list, and iterate an index. next and hasNext are O(1), but you pay O(n) time and space before the first call.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Constructor pushes the left spine from the root (O(h) nodes). next pops, then pushes the left spine of the popped node's right child, and returns the popped value. hasNext is whether the stack is nonempty. Across a full scan each node is pushed and popped once, so next is O(1) amortized.

## Why It Works

Inorder is left-node-right. The stack stores the deferred nodes along the path to the current leftmost. Popping emits the node after its left subtree is done; pushing the right child's left spine sets up the next leftmost. Height-bounded space follows because the stack is a root-to-leaf path, not the whole tree.

## Walkthrough

BST 8 with left 4 (2, 6) and right 12. Init pushes 8 then 4 then 2. Stack [8,4,2]. next: pop 2, 2 has no right, return 2. next: pop 4, push 6, return 4. next: pop 6, return 6. next: pop 8, push 12, return 8. next: pop 12, return 12. hasNext is false.

## Complexity

Time: O(1) amortized per next

Space: O(h)

## Alternative Approaches

Morris traversal can iterate with O(1) extra space by temporarily threading predecessors, but it mutates the tree during iteration.

## Edge Cases

- Empty tree: hasNext is false immediately
- Left-skewed tree: constructor stack is O(n), still correct
- Right-skewed tree: stack holds one node at a time
- Calling next exactly n times after hasNext is true each time

## Common Mistakes

- Pushing the full inorder in __init__ and missing the amortized-space point
- Forgetting to push the right child's left spine after a pop, which skips a subtree
- Using node values instead of node objects on the stack, losing child pointers

## Interview Takeaway

An inorder BST iterator is a left-spine stack: pop to emit, then push the left spine of the right child.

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
