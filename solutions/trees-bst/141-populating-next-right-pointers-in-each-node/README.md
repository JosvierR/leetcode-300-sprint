# 141. Populating Next Right Pointers in Each Node

LeetCode: https://leetcode.com/problems/populating-next-right-pointers-in-each-node/

Difficulty: Medium

Pattern: Trees & BST

Personal Status: TODO

## Problem in Plain English

The tree is perfect: every node has two children or none, and all leaves sit on one level. Each node has a next pointer that should point at the neighbor to its right on the same level, or null at the end of the level. Fill those next pointers and return the same root.

## Pattern Recognition

Level wiring using already-completed next links. Once a level is a linked list through next, you can walk it with a cursor and connect the children of the next level, using only a handful of pointers.

## Brute Force Approach

BFS by levels with a queue, and for each level stitch consecutive nodes via next. Correct, but the queue stores a whole level, so extra space is O(n) in a perfect tree.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Keep leftmost as the first node of the current level. While that node has a left child there is a next level. Walk the current level with cursor: always set cursor.left.next = cursor.right (siblings). If cursor.next exists, set cursor.right.next = cursor.next.left (the bridge between adjacent parents). Then cursor = cursor.next. After the walk, drop leftmost to leftmost.left.

## Why It Works

A perfect tree guarantees every parent has both children, so the sibling link is always valid and the only cross-parent gap is parent.right to parent.next.left. The previous level's next pointers are already finished, so they form the iterator for the current level without a queue. Leaves have no left child, which stops the outer loop.

## Walkthrough

Perfect tree 2 / 4 6 / 8 10 12 14. leftmost=2. cursor=2: 4.next=6; 2.next is null so no bridge. Drop to 4. cursor=4: 8.next=10, and 4.next is 6 so 10.next=12. cursor=6: 12.next=14, 6.next is null. Drop to 8, which has no left, stop. Levels read 2, then 4->6, then 8->10->12->14.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Recursive: connect(root.left) after setting root.left.next = root.right and root.right.next = root.next.left if root.next else None. Still O(h) stack space. BFS is simpler if O(n) space is allowed.

## Edge Cases

- Empty tree
- Single node, next stays null
- Two levels (root plus two children): only the sibling next is set
- Last node on each level must keep next as null

## Common Mistakes

- Using a queue and calling the extra space O(1)
- Forgetting the bridge cursor.right.next = cursor.next.left, which leaves a gap between subtrees
- Assuming this O(1) trick works on a non-perfect tree (missing children break the bridge)

## Interview Takeaway

On a perfect tree, next pointers of the current level are an implicit queue for wiring the next level in constant extra space.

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
