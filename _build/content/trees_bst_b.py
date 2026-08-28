"""Content for sprints 136-150."""

PROBLEMS = {
    136: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def mirrors(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
            if left is None or right is None:
                return left is right
            return (
                left.val == right.val
                and mirrors(left.left, right.right)
                and mirrors(left.right, right.left)
            )

        return root is None or mirrors(root.left, root.right)
""",
        "plain": "Decide whether a binary tree is a mirror of itself: the left subtree should look like the right subtree reflected across the root. Values must match in that mirrored pairing, not merely by level-order.",
        "pattern": "Two-pointer tree recursion. Instead of walking one subtree, walk two nodes at once: the candidate left twin and right twin. Each recursive call asks whether those two positions are mirrors of each other.",
        "brute": "Serialize the left subtree in a mirrored order (swap left/right when collecting) and the right subtree in normal order, then compare the two lists. That works but allocates extra arrays and still visits every node.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Compare the two children of the root as a pair. Two nodes mirror each other when both are missing, or both exist with the same value and (left.left mirrors right.right) and (left.right mirrors right.left). Recurse on those crossed pairs. An empty root is symmetric.",
        "why": "Symmetry is a local pairing invariant: if every opposite pair matches, the whole tree matches. Crossing the children is what encodes reflection. Short-circuiting when a value differs or when one side is null avoids extra work without missing a mismatch deeper down.",
        "walkthrough": "Tree 8, left child 3 (children 1 and 6), right child 3 (children 6 and 1). Start with pair (3, 3): values equal. Next pairs are (1, 1) from 3.left vs 3.right, and (6, 6) from 3.right vs 3.left. All four leaves are null-vs-null. Return true. If the right inner 6 were 9, the pair (6, 9) fails immediately.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree is symmetric",
            "Single node is symmetric",
            "Same values but crossed vs uncrossed children (1,2,2,null,3,null,3 is not symmetric)",
            "Left subtree deeper than the right",
        ],
        "mistakes": [
            "Comparing left.left with right.left instead of crossing",
            "Treating equal level-order lists as proof of symmetry",
            "Returning true when one node is null and the other is not",
        ],
        "takeaway": "Mirror checks walk two nodes with crossed children, not one node with swapped pointers in place.",
        "alternatives": "Iterative: push the root's two children onto a queue as a pair and keep dequeuing pairs, enqueueing (left.left, right.right) and (left.right, right.left). Same O(n) time, O(n) space for a wide level.",
    },
    137: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False
        remaining = targetSum - root.val
        if root.left is None and root.right is None:
            return remaining == 0
        return self.hasPathSum(root.left, remaining) or self.hasPathSum(
            root.right, remaining
        )
""",
        "plain": "Ask whether any root-to-leaf path adds up to a given target. A leaf is a node with no children; stopping at an internal node whose running sum already matches is not enough.",
        "pattern": "DFS with a shrinking remainder. Each call subtracts the current value and asks the children for the rest. The leaf is the only place the remainder is tested for zero.",
        "brute": "Enumerate every root-to-leaf path into a list, sum each path, and look for the target. Correct but copies full paths you do not need if the answer is only yes or no.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "If the node is missing, there is no path. Otherwise subtract its value. If it is a leaf, succeed only when the remainder is zero. Otherwise succeed if either child subtree has a completing path. Negative values are allowed, so you cannot prune when the remainder goes below zero.",
        "why": "The remainder is the unique amount still needed on the current path. At a leaf the path is complete, so the remainder must be exactly zero. Internal nodes pass the same remainder question to children; OR combines the independent branches.",
        "walkthrough": "Tree 7 with left 4 (children 2 and 5) and right 9 (right child 1). Target 16. At 7 remainder 9. Left: 4 leaves remainder 5; leaf 2 fails (3 left); leaf 5 hits 0 and returns true. The right branch 7-9-1 is 17 and is never required once the left leaf succeeds.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree is false even if target is 0",
            "Single node equal or not equal to the target",
            "Negative node values so the sum can move away from the target then come back",
            "Internal node whose path sum already equals the target but is not a leaf",
        ],
        "mistakes": [
            "Returning true at an internal node when remaining hits 0",
            "Treating a node with one child as a leaf",
            "Pruning when remaining is negative even though values can be negative",
        ],
        "takeaway": "Only a leaf may accept a remainder of zero; one child still means the path continues.",
    },
    138: {
        "imports": "from typing import List, Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def pathSum(
        self, root: Optional[TreeNode], targetSum: int
    ) -> List[List[int]]:
        result: List[List[int]] = []
        path: List[int] = []

        def dfs(node: Optional[TreeNode], remaining: int) -> None:
            if node is None:
                return
            path.append(node.val)
            remaining -= node.val
            if node.left is None and node.right is None:
                if remaining == 0:
                    result.append(path.copy())
            else:
                dfs(node.left, remaining)
                dfs(node.right, remaining)
            path.pop()

        dfs(root, targetSum)
        return result
""",
        "plain": "Collect every root-to-leaf path whose values add to the target, not just whether one exists. Each answer is the sequence of node values from the root down to that leaf.",
        "pattern": "Backtracking DFS. One shared path list records the current spine. When a leaf hits the target, copy the list into the answer. Pop on the way up so sibling branches see a clean prefix.",
        "brute": "Build all root-to-leaf paths first, then filter by sum. Same asymptotic visits, but you store failing paths you could have discarded at the leaf.",
        "brute_complexity": ("O(n^2)", "O(n^2)"),
        "optimal": "DFS with a mutable path and a remaining sum. Append the node, subtract, and if it is a leaf with remaining 0, append path.copy() to the result. Recurse into children otherwise. Always pop after exploring so the list stays aligned with the call stack.",
        "why": "The live path is the invariant prefix of the current root-to-node walk. Copying at a successful leaf freezes that snapshot; without copy, later pops mutate answers already stored. Pop restores the prefix for the next sibling. Remaining tracks the sum without rescanning the list.",
        "walkthrough": "Tree 6 with left 4 (children 2 and 5) and right 8 (right child 1). Target 15. Path starts []. Visit 6 then 4 then 2: path [6,4,2] remainder -1, discard, pop 2. Visit 5: [6,4,5] remainder 0 at a leaf, copy [6,4,5], pop 5 then 4. Visit 8 then 1: [6,8,1] remainder 0, copy. Result [[6,4,5],[6,8,1]].",
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "No completing path yields an empty list, not None",
            "Multiple leaves can share a prefix",
            "Single-node tree that matches or misses the target",
            "Negative values, so a path may overshoot then recover",
        ],
        "mistakes": [
            "Appending the path object itself instead of path.copy(), so later pops corrupt stored answers",
            "Forgetting to pop, which leaks values into sibling paths",
            "Recording a matching sum at a non-leaf",
        ],
        "takeaway": "Backtracking needs a copy of the path at the moment of success; the live list is only a scratch buffer.",
        "alternatives": "Pass a new list into each recursive call (path + [node.val]). Simpler but allocates a new list per node, same worst-case cost when many paths succeed.",
    },
    139: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode], so_far: int) -> int:
            if node is None:
                return 0
            so_far = so_far * 10 + node.val
            if node.left is None and node.right is None:
                return so_far
            return dfs(node.left, so_far) + dfs(node.right, so_far)

        return dfs(root, 0)
""",
        "plain": "Each root-to-leaf path is a decimal number formed by writing the node digits in order. Return the sum of those numbers. A two-node path 4 then 9 is the integer 49, not 4+9.",
        "pattern": "DFS that accumulates a running integer, not a running sum of values. The transition is so_far = so_far * 10 + node.val. Leaves contribute their finished number; internal nodes add the contributions of both children.",
        "brute": "Collect every path as a list of digits, convert each list to an int, and add. Extra allocations; the running integer already is that conversion.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Start dfs at the root with so_far 0. At each node, fold in its digit. If the node is a leaf, return that number. Otherwise return the sum of the left and right calls (a missing child returns 0). An empty tree yields 0.",
        "why": "Multiplying by 10 shifts every ancestor digit one place left, which is exactly how decimal place value works along the path. Summing child results is valid because each leaf number is independent and the problem asks for their total.",
        "walkthrough": "Tree 4 with left 9 (children 5 and 1) and right 0. dfs(4, 0) sets so_far=4. Left: dfs(9, 4) sets 49. Leaf 5 returns 495. Leaf 1 returns 491. Right: dfs(0, 4) is a leaf and returns 40. Total 495+491+40=1026.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Single node returns its own digit",
            "Right-only or left-only spines (the number still uses every digit on the path)",
            "Zero digits in the middle of a path, which must still occupy a decimal place",
        ],
        "mistakes": [
            "Adding node values instead of shifting by *10",
            "Counting an internal node as a finished number",
            "Returning so_far at a node that still has children",
        ],
        "takeaway": "The path is a place-value integer: multiply by 10 before adding the current digit, and only leaves donate that integer to the answer.",
    },
    140: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        prev: Optional[TreeNode] = None

        def dfs(node: Optional[TreeNode]) -> None:
            nonlocal prev
            if node is None:
                return
            dfs(node.right)
            dfs(node.left)
            node.right = prev
            node.left = None
            prev = node

        dfs(root)
""",
        "plain": "Rewrite the tree in place into a right-skewed linked list whose order is the original preorder (node, left, right). Every left pointer becomes null; each right pointer is the next node in that preorder.",
        "pattern": "Reverse preorder with a trailing pointer. Visit right, then left, then the node, and splice the already-flattened suffix onto this node's right. The global prev is the head of that suffix.",
        "brute": "Dump preorder nodes into an array, then walk the array wiring right pointers and clearing lefts. Easy, but O(n) extra memory and two passes.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Recurse on the right subtree first, then the left. After both return, prev already points at the first node of the flattened remainder of the preorder. Set node.right = prev, node.left = None, then move prev to this node. Processing right before left is what makes the list grow backward from the preorder tail toward the root.",
        "why": "Preorder is node-left-right, so the reverse visit order is right-left-node. Building the list from the tail means when you reach a node, everything that should follow it in preorder is already a linked list headed by prev. Wiring right to prev and clearing left is the only mutation needed.",
        "walkthrough": "Tree 8 with left 3 (children 1 and 6) and right 9. Reverse visits: 9, then 6, 1, 3, then 8. prev starts None. After 9: 9.right=None, prev=9. After 6: 6.right=9, prev=6. After 1: 1.right=6, prev=1. After 3: 3.right=1, prev=3. After 8: 8.right=3, lefts all None. List 8-3-1-6-9, which is preorder.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree and single node are already flat",
            "Left-only spine, which must become a right spine",
            "Right-only spine, which should stay a right spine with lefts still None",
        ],
        "mistakes": [
            "Flattening left before right, which reverses the preorder pieces",
            "Forgetting to null out left, leaving a cyclic or two-child node",
            "Saving left/right children after mutating right, so the original left is lost",
        ],
        "takeaway": "To flatten into preorder in place, walk reverse preorder and always attach the already-built tail with a prev pointer.",
        "alternatives": "Forward recursion: flatten left and right, then find the tail of the flattened left and hang the flattened right off that tail. Same O(n) time but the tail walk can make it O(n^2) unless you return the tail from each call. Morris-style predecessor threading can do it in O(1) extra space.",
    },
    141: {
        "imports": "from typing import Optional",
        "helpers": """class Node:
    def __init__(
        self,
        val: int = 0,
        left: "Node" = None,
        right: "Node" = None,
        next: "Node" = None,
    ):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
""",
        "code": """class Solution:
    def connect(self, root: Optional[Node]) -> Optional[Node]:
        if root is None:
            return None
        leftmost = root
        while leftmost.left is not None:
            cursor = leftmost
            while cursor is not None:
                cursor.left.next = cursor.right
                if cursor.next is not None:
                    cursor.right.next = cursor.next.left
                cursor = cursor.next
            leftmost = leftmost.left
        return root
""",
        "plain": "The tree is perfect: every node has two children or none, and all leaves sit on one level. Each node has a next pointer that should point at the neighbor to its right on the same level, or null at the end of the level. Fill those next pointers and return the same root.",
        "pattern": "Level wiring using already-completed next links. Once a level is a linked list through next, you can walk it with a cursor and connect the children of the next level, using only a handful of pointers.",
        "brute": "BFS by levels with a queue, and for each level stitch consecutive nodes via next. Correct, but the queue stores a whole level, so extra space is O(n) in a perfect tree.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Keep leftmost as the first node of the current level. While that node has a left child there is a next level. Walk the current level with cursor: always set cursor.left.next = cursor.right (siblings). If cursor.next exists, set cursor.right.next = cursor.next.left (the bridge between adjacent parents). Then cursor = cursor.next. After the walk, drop leftmost to leftmost.left.",
        "why": "A perfect tree guarantees every parent has both children, so the sibling link is always valid and the only cross-parent gap is parent.right to parent.next.left. The previous level's next pointers are already finished, so they form the iterator for the current level without a queue. Leaves have no left child, which stops the outer loop.",
        "walkthrough": "Perfect tree 2 / 4 6 / 8 10 12 14. leftmost=2. cursor=2: 4.next=6; 2.next is null so no bridge. Drop to 4. cursor=4: 8.next=10, and 4.next is 6 so 10.next=12. cursor=6: 12.next=14, 6.next is null. Drop to 8, which has no left, stop. Levels read 2, then 4->6, then 8->10->12->14.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty tree",
            "Single node, next stays null",
            "Two levels (root plus two children): only the sibling next is set",
            "Last node on each level must keep next as null",
        ],
        "mistakes": [
            "Using a queue and calling the extra space O(1)",
            "Forgetting the bridge cursor.right.next = cursor.next.left, which leaves a gap between subtrees",
            "Assuming this O(1) trick works on a non-perfect tree (missing children break the bridge)",
        ],
        "takeaway": "On a perfect tree, next pointers of the current level are an implicit queue for wiring the next level in constant extra space.",
        "alternatives": "Recursive: connect(root.left) after setting root.left.next = root.right and root.right.next = root.next.left if root.next else None. Still O(h) stack space. BFS is simpler if O(n) space is allowed.",
    },
    142: {
        "imports": "from typing import List, Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class BSTIterator:
    def __init__(self, root: Optional[TreeNode]):
        self.stack: List[TreeNode] = []
        self._push_left_spine(root)

    def _push_left_spine(self, node: Optional[TreeNode]) -> None:
        while node is not None:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._push_left_spine(node.right)
        return node.val

    def hasNext(self) -> bool:
        return bool(self.stack)
""",
        "plain": "Build an iterator that yields a BST's values in sorted (inorder) order, one at a time. next returns the next smallest value; hasNext reports whether any remain. Do not dump the whole tree into an array up front if you can help it.",
        "pattern": "Controlled inorder with an explicit stack of the left spine. The stack top is the next node to emit. After emitting, push the left spine of that node's right child — the same move a recursive inorder would make.",
        "brute": "Run a full inorder traversal in the constructor, store values in a list, and iterate an index. next and hasNext are O(1), but you pay O(n) time and space before the first call.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Constructor pushes the left spine from the root (O(h) nodes). next pops, then pushes the left spine of the popped node's right child, and returns the popped value. hasNext is whether the stack is nonempty. Across a full scan each node is pushed and popped once, so next is O(1) amortized.",
        "why": "Inorder is left-node-right. The stack stores the deferred nodes along the path to the current leftmost. Popping emits the node after its left subtree is done; pushing the right child's left spine sets up the next leftmost. Height-bounded space follows because the stack is a root-to-leaf path, not the whole tree.",
        "walkthrough": "BST 8 with left 4 (2, 6) and right 12. Init pushes 8 then 4 then 2. Stack [8,4,2]. next: pop 2, 2 has no right, return 2. next: pop 4, push 6, return 4. next: pop 6, return 6. next: pop 8, push 12, return 8. next: pop 12, return 12. hasNext is false.",
        "complexity": ("O(1) amortized per next", "O(h)"),
        "edges": [
            "Empty tree: hasNext is false immediately",
            "Left-skewed tree: constructor stack is O(n), still correct",
            "Right-skewed tree: stack holds one node at a time",
            "Calling next exactly n times after hasNext is true each time",
        ],
        "mistakes": [
            "Pushing the full inorder in __init__ and missing the amortized-space point",
            "Forgetting to push the right child's left spine after a pop, which skips a subtree",
            "Using node values instead of node objects on the stack, losing child pointers",
        ],
        "takeaway": "An inorder BST iterator is a left-spine stack: pop to emit, then push the left spine of the right child.",
        "alternatives": "Morris traversal can iterate with O(1) extra space by temporarily threading predecessors, but it mutates the tree during iteration.",
    },
    143: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def lowestCommonAncestor(
        self, root: Optional[TreeNode], p: TreeNode, q: TreeNode
    ) -> Optional[TreeNode]:
        if root is None or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left is not None and right is not None:
            return root
        return left if left is not None else right
""",
        "plain": "In a plain binary tree (not a BST), find the deepest node that has both p and q as descendants. A node is a descendant of itself, so if one target sits on the path to the other, that upper target is the answer. Identity is by node object, not by value.",
        "pattern": "Post-order search that returns a found node (or null). If both left and right searches return something, this root is the split point. If only one side returns a node, bubble that node up — it is either the LCA already or a target still looking for its partner.",
        "brute": "Record the parent of every node, then walk from p to the root marking ancestors, then walk from q until you hit a marked node. Extra maps and two passes.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "If the current node is null or is p or q, return it. Recurse left and right. If both calls are non-null, p and q live in different subtrees, so the current node is the LCA. Otherwise return the non-null side (or null if both missed).",
        "why": "The first node whose left and right searches are both hits is the lowest split: any ancestor would also see both hits, but we return at the split, so callers above see only one non-null value and keep bubbling. If one target is ancestor of the other, the ancestor returns itself before exploring below, and the other side of that node is null, so the ancestor bubbles up as the answer.",
        "walkthrough": "Tree 8 / 3 10, with 3 having 1 and 6, and 6 having 4 and 7. Query p=4, q=7. 8's left search: at 6 both children return 4 and 7, so 6 is returned. 8's right search returns null. 8 therefore returns 6. Query p=1, q=7: at 3, left returns 1 and right returns 7 (via 6), so 3 is the LCA. Query p=1, q=10: 8 sees both sides non-null and is the LCA.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "p is the ancestor of q (answer is p)",
            "p and q are the two children of the root",
            "p or q is the root",
            "Compare nodes with `is`, not val, if duplicates exist",
        ],
        "mistakes": [
            "Using the BST-value walk (go left if both smaller) on a non-BST",
            "Comparing .val instead of node identity",
            "Returning root whenever one child is non-null, which reports an ancestor that is too high",
        ],
        "takeaway": "In a binary tree, the LCA is the node where the searches for p and q first both succeed; bubble a single hit until that split.",
        "alternatives": "Parent pointers plus two walks to the root, or storing one path as a set. Same O(n) time, extra memory, and you must first parent-link the tree.",
    },
    144: {
        "imports": "from typing import List, Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(lo: int, hi: int) -> Optional[TreeNode]:
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = TreeNode(nums[mid])
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(nums) - 1)
""",
        "plain": "The input is a strictly increasing array, which is the inorder sequence of some BST. Build a height-balanced BST from it: for every node, the left and right subtree heights differ by at most one.",
        "pattern": "Divide and conquer on an inorder range. The middle element of a slice becomes the root of that subtree so each side gets about half the remaining keys.",
        "brute": "Insert values one by one into an empty BST in array order. That produces a right spine, height n, which is a valid BST but not balanced.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "On range [lo, hi], pick mid = (lo + hi) // 2 as the root, recurse on [lo, mid-1] for the left child and [mid+1, hi] for the right. Empty ranges (lo > hi) are null. Using the closed interval keeps indices honest without extra slices.",
        "why": "Inorder of a BST is sorted, so any element can be the root of a slice as long as left keys are smaller and right keys are larger. Choosing the midpoint equalizes the two sides, which is exactly the balanced-height condition. The recursion tree has log n depth because each call halves the range.",
        "walkthrough": "nums = [-8, -2, 0, 5, 9]. Full range mid is 0, root=0. Left [-8, -2] mid=-2, with left child -8. Right [5, 9] mid=5, with right child 9. Heights of 0's children are both 2, so the tree is balanced.",
        "complexity": ("O(n)", "O(log n)"),
        "edges": [
            "Empty array returns None",
            "Single element",
            "Even length: left and right sizes differ by one, still balanced",
            "Already-sorted input must not become a linked list",
        ],
        "mistakes": [
            "Inserting left-to-right and expecting balance",
            "Using lo + (hi - lo + 1) // 2 inconsistently without matching the empty-range test",
            "Slicing the array each call, which makes time O(n log n) extra copies",
        ],
        "takeaway": "A sorted array is an inorder dump: put the midpoint at the root of each slice to get a balanced BST in linear time.",
        "alternatives": "Pick mid = (lo + hi + 1) // 2 to bias the extra node to the left when the length is even. Still balanced. Either convention is accepted.",
    },
    145: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
            return root
        if key > root.val:
            root.right = self.deleteNode(root.right, key)
            return root
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        successor = root.right
        while successor.left is not None:
            successor = successor.left
        root.val = successor.val
        root.right = self.deleteNode(root.right, successor.val)
        return root
""",
        "plain": "Remove the node whose value equals key from a BST and return the (possibly new) root. The remaining nodes must still satisfy the search-tree order. If the key is missing, leave the tree unchanged.",
        "pattern": "BST delete by cases. Search as usual. A leaf or one-child node is replaced by its child (or null). A two-child node is replaced by its inorder successor — the minimum of the right subtree — then that successor is deleted from the right subtree.",
        "brute": "Flatten the tree to a sorted list, drop the key, and rebuild a balanced BST. Correct but ignores the existing shape and costs a full rebuild.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Recurse left or right until the key matches (or hit null). Zero children: return null. One child: return that child. Two children: walk left from root.right to the successor, copy successor.val into the current node, then delete successor.val from the right subtree (that delete hits a 0-or-1-child case). Always assign the recursive result back to root.left or root.right.",
        "why": "The inorder successor is the next larger key, so copying it into the deleted slot preserves inorder. Because it is the minimum of the right subtree it has no left child, so the follow-up delete is the easy 0/1-child case and cannot loop. Returning the child pointer is what actually unlinks the removed node; mutating without returning would leave the parent still pointing at a detached node.",
        "walkthrough": "BST 6 / 3 9 / 1 5 7 11. Delete key 6 (two children). Successor is min of right = 7. Copy 7 into the root. Delete 7 from the right subtree: 9.left is 7, a leaf, so 9.left becomes None. Result root 7 with left 3 (1, 5) and right 9 (null, 11). Delete key 1 instead: 3.left becomes None. Delete key 9: successor 11, copy 11 onto the 9-node, then drop the old 11 leaf.",
        "complexity": ("O(h)", "O(h)"),
        "edges": [
            "Deleting the root, including a two-child root",
            "Key not present: tree unchanged",
            "Deleting a leaf vs a node with only a left or only a right child",
            "Successor that is the immediate right child (no further left walk)",
        ],
        "mistakes": [
            "Forgetting to return the new child after a 0/1-child delete, so the parent still links to the removed node",
            "Using a successor that still has two children (must be min of right, which has no left)",
            "Deleting successor.val from the left subtree instead of the right",
            "Breaking BST order by swapping with an arbitrary child",
        ],
        "takeaway": "BST delete is three cases; the two-child case copies the inorder successor then deletes that successor as a 0/1-child node.",
        "alternatives": "Replace with the inorder predecessor (max of the left subtree) instead of the successor. Same reasoning, mirrored.",
    },
    146: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if root is None:
            return TreeNode(val)
        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)
        return root
""",
        "plain": "Insert a new value into a BST as a leaf in the unique place that preserves search order, and return the root. The value is guaranteed not to already exist.",
        "pattern": "BST search that bottoms out at null, then hangs a new node there. Recursion returns the (possibly new) child so the parent can attach it.",
        "brute": "Collect all values, add the new one, sort, and rebuild. Wasteful; a single walk already finds the insertion hole.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "If the current node is null, create TreeNode(val). If val is smaller, set left to the result of inserting on the left; otherwise insert on the right. Return the current node so the chain of assignments rewrites only the one null child.",
        "why": "In a BST the insertion site is unique: keep going left or right until you fall off the tree. That null is the only place the new key can sit without violating order. Returning the node lets the parent splice a newly created leaf without searching for the parent separately.",
        "walkthrough": "BST 8 / 3 10 / 1 6, insert 7. 7 < 8 go left to 3; 7 > 3 go right to 6; 7 > 6 go right, hit null, create 7. 6.right becomes 7. Root 8 is unchanged and returned all the way up.",
        "complexity": ("O(h)", "O(h)"),
        "edges": [
            "Empty tree: the new node is the root",
            "Insert as the new minimum (always left)",
            "Insert as the new maximum (always right)",
            "Right-skewed tree, O(n) height",
        ],
        "mistakes": [
            "Creating the node but not assigning it to parent.left/right",
            "Treating equal values as a left insert when the problem forbids duplicates",
            "Rebalancing (AVL/rotations) when the prompt only asks for a valid BST",
        ],
        "takeaway": "Insert walks until null and returns the new leaf so exactly one parent pointer is updated.",
        "alternatives": "Iterative: keep a parent pointer while walking; when you would step to null, attach the new node to that parent. O(1) extra space.",
    },
    147: {
        "imports": "from typing import Optional",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        if root is None:
            return 0
        if root.val < low:
            return self.rangeSumBST(root.right, low, high)
        if root.val > high:
            return self.rangeSumBST(root.left, low, high)
        return (
            root.val
            + self.rangeSumBST(root.left, low, high)
            + self.rangeSumBST(root.right, low, high)
        )
""",
        "plain": "Sum every node value that sits inside the closed interval [low, high] in a BST. Nodes outside the interval should be skipped, and whole subtrees can be ignored when the BST order proves they cannot contribute.",
        "pattern": "BST-pruned DFS. The key comparison tells you which child can still hold in-range values, so you do not walk the other child.",
        "brute": "Visit every node and add val if low <= val <= high. Correct, but you explore subtrees that the BST invariant already rules out.",
        "brute_complexity": ("O(n)", "O(h)"),
        "optimal": "Null returns 0. If the node is below low, nothing in its left subtree can be in range, so recurse only right. If it is above high, recurse only left. Otherwise add the node and recurse both sides. Inclusive bounds: a node equal to low or high is counted.",
        "why": "All left descendants are strictly smaller and all right descendants strictly larger. Once a node is too small, the entire left branch is smaller still; once too large, the entire right branch is larger still. That is the prune. When the node is inside, both branches might still contain in-range keys.",
        "walkthrough": "BST 12 / 6 18 / 4 8 null 22, low=8, high=18. 12 is in range, add 12. Left 6 is below 8, so skip 4 and only visit 8, add 8. Right 18 is in range, add 18, then 22 is above 18 so stop. Sum 12+8+18=38.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "low and high equal, so at most one node counts",
            "Entire tree inside the range (must visit all)",
            "Entire tree below low or above high (walk a spine only)",
            "Empty tree sums to 0",
        ],
        "mistakes": [
            "Using exclusive bounds and dropping nodes equal to low or high",
            "Always recursing both children, missing the point of a BST",
            "Pruning the wrong child (going left when val < low)",
        ],
        "takeaway": "Range sum on a BST prunes: too small means only the right child can help, too large means only the left.",
    },
    148: {
        "imports": "from collections import deque\nfrom typing import Dict, List, Optional, Set",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        parent: Dict[TreeNode, Optional[TreeNode]] = {}

        def mark_parents(
            node: Optional[TreeNode], par: Optional[TreeNode]
        ) -> None:
            if node is None:
                return
            parent[node] = par
            mark_parents(node.left, node)
            mark_parents(node.right, node)

        mark_parents(root, None)
        seen: Set[TreeNode] = {target}
        queue: deque[TreeNode] = deque([target])
        dist = 0
        while queue:
            if dist == k:
                return [node.val for node in queue]
            for _ in range(len(queue)):
                node = queue.popleft()
                for nei in (node.left, node.right, parent[node]):
                    if nei is not None and nei not in seen:
                        seen.add(nei)
                        queue.append(nei)
            dist += 1
        return []
""",
        "plain": "Given a binary tree, a target node object, and an integer k, return the values of every node whose path distance from the target is exactly k. Distance may walk through a parent, not only downward.",
        "pattern": "Convert the tree into an undirected graph by recording parents, then BFS from the target. Each BFS layer is distance +1; stop when the layer index equals k.",
        "brute": "For every node, compute its path to the target (via LCA or parent walks) and keep those at length k. Repeats a lot of ancestor work.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "DFS once to fill parent[node]. Then BFS from target, treating left, right, and parent as neighbors, with a seen set so you do not step back. After exactly k layer expansions, the queue is the answer (values). If the queue empties first, there are no such nodes.",
        "why": "Without parent links you can only go down, so nodes 'above' or in a sibling subtree are invisible. After parents exist, the tree is a graph of degree at most 3 and ordinary BFS distances are path lengths. The seen set is required because parent and child would otherwise bounce forever.",
        "walkthrough": "Tree 8 / 4 12 / 2 6 10 null, and 6 has left child 5. Target is 4, k=2. Parents: 4->8, 6->4, 5->6, 12->8, 10->12, 2->4. BFS from 4: dist 0 [4]; dist 1 [2, 6, 8]; dist 2 from 2 (none new), from 6 (5), from 8 (12). Queue at dist 2 is [5, 12]. 10 is distance 3.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "k is 0: answer is just the target value",
            "Target is the root, so the parent neighbor is null",
            "No node at distance k: empty list",
            "Target is a leaf and k walks only upward",
        ],
        "mistakes": [
            "Only walking children, missing nodes that sit across the parent",
            "Matching the target by value instead of node identity when values repeat",
            "Forgetting seen, which cycles between a node and its parent",
            "Collecting nodes at distance <= k instead of exactly k",
        ],
        "takeaway": "Distance-k in a tree is BFS on the undirected version: stash parents, then expand left, right, and parent.",
    },
    149: {
        "imports": "from collections import deque\nfrom typing import List, Optional, Tuple",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        cells: List[Tuple[int, int, int]] = []
        queue: deque[Tuple[TreeNode, int, int]] = deque([(root, 0, 0)])
        while queue:
            node, row, col = queue.popleft()
            cells.append((col, row, node.val))
            if node.left is not None:
                queue.append((node.left, row + 1, col - 1))
            if node.right is not None:
                queue.append((node.right, row + 1, col + 1))
        cells.sort()
        result: List[List[int]] = []
        current_col = cells[0][0]
        bucket: List[int] = []
        for col, _row, val in cells:
            if col != current_col:
                result.append(bucket)
                bucket = []
                current_col = col
            bucket.append(val)
        result.append(bucket)
        return result
""",
        "plain": "Report node values grouped by vertical column, left column to right. Inside a column, higher rows come first. If two nodes share the same column and the same row, the smaller value comes first. That last tie-break is what makes this harder than a plain vertical BFS.",
        "pattern": "Annotate every node with (row, col) during BFS, collect triples, then sort by col, then row, then value. Group the sorted stream by column. Left child is (row+1, col-1), right child is (row+1, col+1).",
        "brute": "BFS into a map of column to unsorted list, then for each column sort by (row, val). Same idea; sorting one global list of triples is simpler and equivalent.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Level-order walk recording (col, row, val) so a single Python sort uses exactly the required key order. Then scan the sorted triples and start a new output bucket whenever col changes. Root sits at (0, 0).",
        "why": "Column is the primary grouping. Row is the geometric top-to-bottom order within a column. Value is the remaining tie: two nodes can land on the same (row, col) when they are not parent/child — typically a left-child's right descendant and a right-child's left descendant meeting in the middle. BFS order alone is not a substitute for that value sort.",
        "walkthrough": "Tree 4 / 2 6 / 1 3 5 7. Positions: 4 at (row0,col0); 2 at (1,-1), 6 at (1,1); 1 at (2,-2), 3 at (2,0), 5 at (2,0), 7 at (2,2). 3 and 5 share row 2 col 0. Sort by (col,row,val): col -2 -> [1]; -1 -> [2]; 0 -> 4 then 3 then 5 (3<5); 1 -> [6]; 2 -> [7]. Output [[1],[2],[4,3,5],[6],[7]]. If 3 and 5 were swapped as values, the same positions would still list the smaller number first.",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "Single node: [[val]]",
            "Left-only spine: one node per column, columns decreasing",
            "Two nodes at the same (row, col): must sort by value, not by BFS discovery",
            "Negative columns from a long left chain; still report left to right",
        ],
        "mistakes": [
            "Using LC 314 vertical order (BFS left-to-right per column) and skipping the value tie-break",
            "Sorting by value before row, which mixes different depths",
            "Putting the left child at col+1",
            "Grouping by row instead of column",
        ],
        "takeaway": "Vertical traversal 987 is sort by column, then row, then value — BFS only assigns coordinates; it does not define the order.",
        "alternatives": "DFS with the same (row, col) annotations, then the same global sort. A dict[col] of lists also works if you sort each bucket by (row, val) and iterate columns from min to max.",
    },
    150: {
        "imports": "from typing import Optional, Tuple",
        "helpers": """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
""",
        "code": """class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode]) -> Tuple[int, int]:
            if node is None:
                return (0, 0)
            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)
            rob_this = node.val + left_skip + right_skip
            skip_this = max(left_rob, left_skip) + max(right_rob, right_skip)
            return (rob_this, skip_this)

        rob_root, skip_root = dfs(root)
        return max(rob_root, skip_root)
""",
        "plain": "Each tree node is a house with money. You may not rob two directly linked houses (parent and child). Maximize the total. Unlike the linear House Robber, the constraint is along tree edges, not along a line.",
        "pattern": "Tree DP returning a pair per node: the best total if you rob this node, and the best total if you skip it. Children are solved first (post-order).",
        "brute": "At each node, branch on rob vs skip and recurse, overlapping the same subtrees exponentially. Memoizing (node, robbed_parent) also works but stores two states per node explicitly in a map.",
        "brute_complexity": ("O(2^n)", "O(h)"),
        "optimal": "dfs returns (rob_this, skip_this). rob_this = node.val + skip of left + skip of right, because children cannot be robbed. skip_this = max(rob, skip) of left plus the same for right, because each child is chosen independently. The answer at the root is max of its two numbers. Null is (0, 0).",
        "why": "The pair is a complete summary of the subtree: every ancestor only needs to know the best-with-this-node and best-without. Robbing the node forces both children into their skip state. Skipping the node does not force the children to be robbed; each child still picks its own better option. Computing both numbers in one visit makes the work linear.",
        "walkthrough": "Tree 8 / 4 9 / 1 7 null 2. Leaves: 1 -> (1,0), 7 -> (7,0), 2 -> (2,0). Node 4: rob=4+0+0=4, skip=max(1,0)+max(7,0)=8, pair (4,8). Node 9: rob=9+0=9, skip=max(2,0)=2, pair (9,2). Root 8: rob=8+8+2=18, skip=max(4,8)+max(9,2)=17. Answer max(18,17)=18, which is 8+1+7+2 (root plus grandchildren, skipping 4 and 9).",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree returns 0",
            "Single node returns its value",
            "A rich parent with richer children: skip_this at the parent should win",
            "Negative values are not used in this problem; all house values are non-negative",
        ],
        "mistakes": [
            "Adding max of children into rob_this, which can rob a child along with the parent",
            "Setting skip_this to left_skip + right_skip, which refuses profitable children",
            "Returning only rob_this at the root",
            "Running linear House Robber on a level-order array, which allows parent-child pairs that sit on different levels but are still adjacent",
        ],
        "takeaway": "House Robber on a tree is a pair at each node: rob this (must skip children) vs skip this (take the max of each child's pair).",
        "alternatives": "Memoized recursion with a (node, parent_robbed) boolean. Same O(n) after caching, two calls per node instead of a returned pair.",
    },
}
