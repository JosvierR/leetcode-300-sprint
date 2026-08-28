# 145. Delete Node in a BST

LeetCode: https://leetcode.com/problems/delete-node-in-a-bst/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

Remove the node whose value equals key from a BST and return the (possibly new) root. The remaining nodes must still satisfy the search-tree order. If the key is missing, leave the tree unchanged.

## Pattern Recognition

BST delete by cases. Search as usual. A leaf or one-child node is replaced by its child (or null). A two-child node is replaced by its inorder successor — the minimum of the right subtree — then that successor is deleted from the right subtree.

## Brute Force Approach

Flatten the tree to a sorted list, drop the key, and rebuild a balanced BST. Correct but ignores the existing shape and costs a full rebuild.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Recurse left or right until the key matches (or hit null). Zero children: return null. One child: return that child. Two children: walk left from root.right to the successor, copy successor.val into the current node, then delete successor.val from the right subtree (that delete hits a 0-or-1-child case). Always assign the recursive result back to root.left or root.right.

## Why It Works

The inorder successor is the next larger key, so copying it into the deleted slot preserves inorder. Because it is the minimum of the right subtree it has no left child, so the follow-up delete is the easy 0/1-child case and cannot loop. Returning the child pointer is what actually unlinks the removed node; mutating without returning would leave the parent still pointing at a detached node.

## Walkthrough

BST 6 / 3 9 / 1 5 7 11. Delete key 6 (two children). Successor is min of right = 7. Copy 7 into the root. Delete 7 from the right subtree: 9.left is 7, a leaf, so 9.left becomes None. Result root 7 with left 3 (1, 5) and right 9 (null, 11). Delete key 1 instead: 3.left becomes None. Delete key 9: successor 11, copy 11 onto the 9-node, then drop the old 11 leaf.

## Complexity

Time: O(h)

Space: O(h)

## Alternative Approaches

Replace with the inorder predecessor (max of the left subtree) instead of the successor. Same reasoning, mirrored.

## Edge Cases

- Deleting the root, including a two-child root
- Key not present: tree unchanged
- Deleting a leaf vs a node with only a left or only a right child
- Successor that is the immediate right child (no further left walk)

## Common Mistakes

- Forgetting to return the new child after a 0/1-child delete, so the parent still links to the removed node
- Using a successor that still has two children (must be min of right, which has no left)
- Deleting successor.val from the left subtree instead of the right
- Breaking BST order by swapping with an arbitrary child

## Interview Takeaway

BST delete is three cases; the two-child case copies the inorder successor then deletes that successor as a 0/1-child node.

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
