"""Content for sprints 121-135."""

TREE_NODE = """class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""

PROBLEMS = {
    121: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root
""",
        "plain": "Swap every node's left and right children so the whole tree is mirrored. The shape is the same, just flipped left-to-right at every level.",
        "pattern": "Post-order or pre-order DFS on a binary tree. Each call handles one node: exchange its two child pointers, then ask the same question of whatever now sits on the left and right. Nothing is accumulated globally; the recursive calls exist only to visit every node. The return value is the (same) root so the public API can hand back the inverted tree.",
        "brute": "Build a brand-new tree. For each original node, allocate a copy whose left child is a clone of the original right subtree and whose right child is a clone of the original left. That also works, but it uses extra node allocations and is unnecessary when the problem allows mutating the input.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "If the node is missing, return None. Otherwise swap `left` and `right`, recurse on both children (already swapped), and return this node. Swapping before the recursive calls is equivalent to swapping after them; either order mirrors the whole subtree. Each recursive call returns the root of the inverted subtree so a caller that wanted to re-link children could use the return; with in-place swaps we mainly return `root` for the top-level signature.",
        "why": "A mirror is defined independently at every node: the left subtree of the result must be the mirror of the original right, and vice versa. After exchanging the two pointers, the problem on each child is identical and smaller. There is no global best-so-far: the answer is fully determined by returning (and mutating) each subtree.",
        "walkthrough": "Tree: 5, left 3 (left child 1), right 8. Call on 5 swaps 3 and 8, then recurses. Call on 8 finds two empty children and returns 8. Call on 3 swaps 1 with None, so 1 hangs off the right of 3, then both child calls hit None. Returning up, the tree is 5, left 8, right 3 (right child 1). Each call returned the node it inverted; nothing else was stored outside the stack.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree: return None",
            "Single node: swap two Nones, return the node",
            "Left-only chain: becomes a right-only chain",
            "Already-symmetric shape still has every child pair swapped",
        ],
        "mistakes": [
            "Swapping children but forgetting to recurse, so only the root is mirrored",
            "Recursing on the original left after it was already overwritten without saving a pointer",
            "Returning None at the root instead of the mutated root",
        ],
        "takeaway": "Inverting a tree is a local swap plus two identical recursive calls; the return is the inverted subtree root, not a global score.",
        "alternatives": "BFS: enqueue the root, swap children of each dequeued node, and enqueue those children. Same O(n) work, O(width) extra memory instead of O(height).",
    },
    122: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
""",
        "plain": "The depth of a tree is the longest root-to-leaf path, counting nodes. An empty tree has depth 0; a leaf has depth 1.",
        "pattern": "Bottom-up DFS. The recursive call returns a single number: the height of that subtree. There is no global variable. Combine the two child heights with `1 + max(...)`.",
        "brute": "Walk every root-to-leaf path while tracking the current length, and keep a running maximum. That still visits each node once if you DFS, but you mix path state with a global answer. The height-return version is the same work with a cleaner contract: children report heights, the parent only adds one.",
        "brute_complexity": ("O(n)", "O(h)"),
        "optimal": "Null returns 0. A node returns one more than the taller child. That returned integer is the answer for the subtree rooted here; the original call on the real root is the tree's max depth. Nothing is written to a nonlocal accumulator.",
        "why": "Height is defined recursively: height(node) = 1 + max(height(left), height(right)). The invariant is that each call's return is exactly that definition for its argument. Because the function is a pure fold over the tree, a global max would be redundant unless you were answering a different question (like diameter).",
        "walkthrough": "Tree: 7, left 4 (left 2), right 9. Call on 2: both children None, returns 1. Call on 4: max(1, 0)+1 = 2. Call on 9: returns 1. Call on 7: max(2, 1)+1 = 3. Each stack frame only consumed the integers its children returned.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree: 0",
            "Single node: 1",
            "Skewed chain of n nodes: depth n, recursion depth n",
            "Perfect tree: depth is floor(log2(n))+1",
        ],
        "mistakes": [
            "Returning 1 for None (off-by-one that inflates every path)",
            "Using + instead of max, which sums both branches instead of taking the longer one",
            "Confusing depth-in-edges with depth-in-nodes; this problem counts nodes",
        ],
        "takeaway": "Max depth is the textbook 'return height' recursion: the call's return is the answer for that subtree, and there is no global.",
        "alternatives": "Level-order BFS: increment a counter once per level until the queue is empty. Time O(n), space O(width).",
    },
    123: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def height(node: Optional[TreeNode]) -> int:
            nonlocal diameter
            if node is None:
                return 0
            left_h = height(node.left)
            right_h = height(node.right)
            diameter = max(diameter, left_h + right_h)
            return 1 + max(left_h, right_h)

        height(root)
        return diameter
""",
        "plain": "The diameter is the number of edges on the longest path between any two nodes. That path does not have to pass through the root; it bends at whatever node has the tallest left plus tallest right.",
        "pattern": "Single post-order DFS with two different jobs. The recursive call RETURNS the height of this subtree (same contract as maxDepth). A NONLOCAL/global tracks the best `left_h + right_h` seen at any node. You cannot return the diameter from the helper, because the parent needs height, not diameter.",
        "brute": "For every node, compute left height and right height with separate recursive scans, add them, and take the max over all nodes. Each height scan can walk O(n) nodes, so this is O(n^2) on a skewed tree.",
        "brute_complexity": ("O(n^2)", "O(h)"),
        "optimal": "One DFS. At node u, first get `left_h` and `right_h` from the two child calls (those returns are heights). The longest path that bends at u has `left_h + right_h` edges; update `diameter`. Then return `1 + max(left_h, right_h)` so the parent can treat u as one edge plus the taller side. After the walk, `diameter` is the answer; the height returned at the root is discarded.",
        "why": "Any path has a unique highest node (the bend). For that node the path length in edges is exactly left height plus right height, using the 'null height = 0, leaf height = 1' convention. Computing height bottom-up already has both numbers in hand, so the extra global is a constant-time max. Returning both height and diameter as a pair also works; the global is just a lighter way to stash the second value.",
        "walkthrough": "Tree: 4, left 2 (left 1, right 3), right 6. height(1)=1, height(3)=1. At 2: left_h+right_h = 2, diameter becomes 2, return 2. height(6)=1. At 4: left_h+right_h = 2+1 = 3, diameter becomes 3, return 3. The helper's return at 4 is the tree height; the answer is the global 3 (path 1-2-4-6 or 3-2-4-6).",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Single node: diameter 0",
            "Two nodes: diameter 1",
            "Straight line: diameter is n-1, equal to height-1",
            "Longest path entirely in a left subtree, not through the root",
        ],
        "mistakes": [
            "Returning the height from the public method instead of the global diameter",
            "Updating diameter with 1+left+right (that counts nodes, this problem wants edges)",
            "Recomputing child heights with extra recursive calls, sliding back to O(n^2)",
            "Forgetting nonlocal so the inner function writes a local name and the outer diameter stays 0",
        ],
        "takeaway": "Diameter helper RETURNS height; the path length left_h + right_h is GLOBAL. Mixing those two numbers is the classic tree-DP split.",
        "alternatives": "Return a `(height, diameter)` pair from each call and drop the nonlocal. Same linear pass, slightly more packing.",
    },
    124: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def height_or_unbalanced(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            left_h = height_or_unbalanced(node.left)
            if left_h == -1:
                return -1
            right_h = height_or_unbalanced(node.right)
            if right_h == -1:
                return -1
            if abs(left_h - right_h) > 1:
                return -1
            return 1 + max(left_h, right_h)

        return height_or_unbalanced(root) != -1
""",
        "plain": "A tree is height-balanced when every node has left and right subtree heights differing by at most one. The whole tree fails if any single node is lopsided.",
        "pattern": "Post-order DFS with a sentinel. The recursive call normally RETURNS height, exactly like maxDepth. If this subtree (or a descendant) is unbalanced, it RETURNS -1 instead. That sentinel is a second channel packed into the same integer so you do not need a separate global boolean. Seeing -1 from a child means abort and propagate failure.",
        "brute": "At each node, run a full maxDepth on left and right, check the difference, then recurse `isBalanced` on both children. Balanced trees still pay O(n) height work per node, which is O(n^2) in the worst case.",
        "brute_complexity": ("O(n^2)", "O(h)"),
        "optimal": "One pass. Null returns 0. If either child returns -1, this node returns -1 immediately. If `|left_h - right_h| > 1`, return -1. Otherwise return the real height `1 + max(left_h, right_h)`. The public method only checks whether the root call returned -1. Height is the useful return; -1 is failure bubbling up, not a global.",
        "why": "Balance is a local constraint at every node, but it depends on heights. Computing height already visits children, so the same stack frame can enforce the |L-R|<=1 rule. The sentinel lets a deep failure skip remaining work without a second data structure. A global `balanced = False` plus returning height is equivalent; the -1 trick just folds that flag into the return.",
        "walkthrough": "Unbalanced chain: 1 -> left 2 -> left 3. Call on 3: returns 1. Call on 2: left_h=1, right_h=0, difference 1, returns 2. Call on 1: left_h=2, right_h=0, difference 2, returns -1. Public method sees -1, False. Balanced tree 8 / 5 11: both children return 1, difference 0, root returns 2, not -1, True. Returns are heights or the sentinel; no extra accumulator.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Empty tree: balanced, height 0",
            "Single node: balanced",
            "Complete tree of height 3: balanced",
            "Root with a left chain of length 2 and a missing right child: not balanced",
        ],
        "mistakes": [
            "Only comparing heights at the root, ignoring a deep unbalanced node",
            "Using 0 as the failure sentinel (collides with a real empty-tree height)",
            "Not propagating -1, so a bad left child is ignored after you still compute the right height and return a positive number",
        ],
        "takeaway": "Balanced-tree checks RETURN height on success and -1 on failure; the sentinel is the 'global flag' compressed into the return.",
        "alternatives": "Keep `self.ok = True` and a normal height function that sets `ok = False` when |L-R|>1. Same complexity; the sentinel version avoids extra mutable state.",
    },
    125: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None or q is None:
            return p is q
        return (
            p.val == q.val
            and self.isSameTree(p.left, q.left)
            and self.isSameTree(p.right, q.right)
        )
""",
        "plain": "Two trees are the same when they have identical shape and the same value at every corresponding node.",
        "pattern": "Lockstep DFS on two roots. Each call RETURNS a boolean for the pair of subtrees it was given. There is no global: the answer is the AND of 'values match' and both child-pair calls. Structure is encoded by the None cases.",
        "brute": "Serialize both trees (for example preorder with null markers) and compare the strings. Correct, but extra memory and a second pass. The lockstep recursion compares in place.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "If either node is None, they match only when both are None (`p is q`). Otherwise values must be equal and the left pair and right pair must each be the same tree. Short-circuiting AND stops as soon as a mismatch appears. Every recursive return is a yes/no for that pair; nothing is stored outside the stack.",
        "why": "Equality of trees is the conjunction of local value equality and equality of the two child pairs. The None test is the base of the induction: two empty trees match, one empty and one not do not. That is why you must not treat `p.val == q.val` before checking None.",
        "walkthrough": "p = 6 with left 2 and right 9. q is identical. Root values match; left call on (2,2) has two empty children and returns True; right call on (9,9) returns True; root returns True. If q's right is 8 instead, the right call gets 9 vs 8, returns False, and the AND at the root is False. Each call only returned a boolean.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Both empty: True",
            "One empty: False",
            "Same values but different shapes (left child vs right child)",
            "Values equal in-order but positions swapped",
        ],
        "mistakes": [
            "Comparing p.val before None checks and crashing",
            "Checking only values and ignoring that one tree has an extra child",
            "Using `p == q` which compares object identity, not structure",
        ],
        "takeaway": "Same-tree is a boolean returned from each paired recursive call; shape lives in the None cases.",
        "alternatives": "Iterative two-stack or two-queue BFS comparing nodes in lockstep, including explicit None placeholders so missing children are noticed.",
    },
    126: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None:
            return True
        if root is None:
            return False
        if self._same(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def _same(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None or q is None:
            return p is q
        return (
            p.val == q.val
            and self._same(p.left, q.left)
            and self._same(p.right, q.right)
        )
""",
        "plain": "Ask whether some node in the first tree is the root of a region that is identical in shape and values to the second tree. A subtree here means a node plus all of its descendants, not an arbitrary connected piece.",
        "pattern": "Two nested recursions. `_same` is the previous problem: it RETURNS a boolean for one candidate pair. `isSubtree` walks the host tree and RETURNS whether this node matches or either child host does. No global accumulator; both helpers communicate only through boolean returns.",
        "brute": "At every node of the host, run a full same-tree check against `subRoot`. That is what the optimal code does; a slower brute would serialize the host and the pattern with unique null tokens and search for the pattern string as a substring, which is easy to get wrong if you omit delimiters (e.g. 12 matching inside 2).",
        "brute_complexity": ("O(n * m)", "O(n + m)"),
        "optimal": "If the pattern is empty, True. If the host is empty and the pattern is not, False. Otherwise: if `_same(root, subRoot)` then True; else try the left host and the right host. `_same` never writes globals; it returns whether these two roots start identical trees. `isSubtree` returns an OR of 'match here' and 'match in a child'.",
        "why": "A matching subtree, if it exists, is rooted at some host node. Checking identity only at that candidate is necessary and sufficient. Sharing one `_same` helper keeps the two concerns apart: identity of a pair versus search among candidate roots.",
        "walkthrough": "Host: 8, left 4 (left 2, right 6), right 9. Pattern: 4 with left 2 and right 6. isSubtree at 8: _same(8,4) is False (values differ). Recurse left: _same(4,4) compares 2 vs 2 and 6 vs 6, all Nones match, returns True. isSubtree returns True without looking at 9. If the pattern were 4 with only left 2, _same would fail at 4 because the host still has right 6, and both child searches would fail too.",
        "complexity": ("O(n * m)", "O(h)"),
        "edges": [
            "Empty pattern: True (vacuous empty subtree)",
            "Empty host, nonempty pattern: False",
            "Pattern equal to the entire host",
            "Host contains the pattern values in a different shape",
            "Repeated values so the first candidate fails and a later one succeeds",
        ],
        "mistakes": [
            "Treating 'contains the values' as enough without a full same-tree match",
            "Matching a partial region that is not a complete descendant tree",
            "Forgetting that a failed match at the current node must still search children",
            "Naive string contains without encoding nulls and separators",
        ],
        "takeaway": "Subtree search RETURNS a boolean; the same-tree helper also RETURNS a boolean. One walks candidates, the other certifies a candidate.",
        "alternatives": "Serialize both with explicit null sentinels and unique separators, then search the host encoding for the pattern encoding. Linear with KMP, more fiddly to encode.",
    },
    127: {
        "imports": "",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        current = root
        while current:
            if p.val < current.val and q.val < current.val:
                current = current.left
            elif p.val > current.val and q.val > current.val:
                current = current.right
            else:
                return current
""",
        "plain": "In a BST, the lowest common ancestor of p and q is the deepest node that still sits on both search paths. It is the first node where p and q are not both strictly left or both strictly right.",
        "pattern": "BST search-path walk from the root, using values only. No parent pointers, no extra recursion stack beyond a loop. There is no 'return from a recursive call' here: you move `current` down until the split (or until you land on p or q). The node you stop on is the answer.",
        "brute": "Ignore the BST and solve general-tree LCA: DFS to record the path to p and the path to q, then take the last shared node. Correct on any binary tree, but extra memory and extra work. The BST order lets you decide the next step from three numbers.",
        "brute_complexity": ("O(n)", "O(h)"),
        "optimal": "Start at the root. If both targets are smaller, the LCA is in the left subtree. If both are larger, go right. Otherwise the paths split here, or one target equals `current`: this node is the LCA (a node is allowed to be an ancestor of itself). Walk, do not recurse, unless you prefer a recursive one-liner with the same branches.",
        "why": "BST inorder is sorted. All values in the left subtree are < current, all in the right are > current. If p and q lie on different sides (or one equals current), no deeper node can sit on both paths. If they lie on the same side, current is a common ancestor but not the lowest, so you must descend.",
        "walkthrough": "BST: 6, left 2 (left 0, right 4), right 9. p=0, q=4. Both < 6, walk left to 2. 0 < 2 < 4, neither both-left nor both-right, stop at 2. p=2, q=9: 2 < 6 < 9, stop immediately at 6. Each step only compared values; nothing was returned from a child call because the walk is iterative.",
        "complexity": ("O(h)", "O(1)"),
        "edges": [
            "p is an ancestor of q: answer is p",
            "p and q are the two children of the root: answer is the root",
            "p and q are the min and max in the tree: answer is the root",
            "Skewed BST: walk can be O(n)",
        ],
        "mistakes": [
            "Using the general-tree LCA that looks at left/right presence instead of values",
            "Stopping only when current equals p or q, missing the split-at-internal-node case (actually the else branch covers split too; the bug is requiring current in {p,q})",
            "Assuming p.val < q.val and writing a one-sided comparison without covering both orders",
            "Recursing into both children as if it were an unsorted tree",
        ],
        "takeaway": "BST LCA is a walk from the root: descend while both values sit on one side; the split node is the answer. No subtree return value, no global.",
        "alternatives": "Recursive: `return self.lowestCommonAncestor(root.left, p, q)` when both are smaller, similarly for right, else `return root`. Same O(h) time, O(h) stack.",
    },
    128: {
        "imports": "from collections import deque\nfrom typing import List, Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        levels: List[List[int]] = []
        queue = deque([root])
        while queue:
            level = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            levels.append(level)
        return levels
""",
        "plain": "Group the nodes of a binary tree by depth, left to right, and return a list of those groups. Depth 0 is the root alone.",
        "pattern": "BFS with a level-size snapshot. The queue holds exactly one frontier at a time. There is no recursive return: the answer list is built by appending each finished level. `len(queue)` at the start of a round is the count of nodes that belong to this depth.",
        "brute": "DFS while passing depth, appending `node.val` into `levels[depth]`. That also works and uses the call stack instead of a queue. The BFS version makes the 'one list per level' structure obvious and matches how interviewers usually want this written.",
        "brute_complexity": ("O(n)", "O(h)"),
        "optimal": "If the tree is empty, return []. Seed a deque with the root. While the deque is not empty, n = current length. Pop n nodes, record their values, and push their children. Those children will be processed in the next round, which is the next depth. The outer list is the accumulated answer; each inner list is one level.",
        "why": "BFS visits nodes in order of distance from the root. Freezing the queue length isolates one distance class even though you are already enqueueing the next class. Left-then-right children preserve left-to-right order inside a level.",
        "walkthrough": "Tree: 4, left 2 (left 1, right 3), right 7. Queue starts [4]. Size 1: pop 4, level [4], push 2 then 7. Size 2: pop 2, then 7, level [2, 7], push 1, 3 (7 has no children). Size 2: pop 1, then 3, level [1, 3]. Queue empty. Result [[4], [2, 7], [1, 3]]. No recursive returns; the queue and `levels` are the only state.",
        "complexity": ("O(n)", "O(w)"),
        "edges": [
            "Empty tree: []",
            "Single node: [[val]]",
            "Left-only chain: one node per level",
            "Wide complete last level: queue holds about n/2 nodes",
        ],
        "mistakes": [
            "Using a list and `pop(0)`, which makes the whole walk quadratic",
            "Forgetting to snapshot `len(queue)`, so inner and outer levels mix",
            "Pushing children before finishing the current level's pops without using a size counter",
        ],
        "takeaway": "Level order is BFS with a frozen queue size per depth; the answer is accumulated in a list, not returned from recursion.",
        "alternatives": "DFS with depth index: grow `levels` when `depth == len(levels)`, then append. Same O(n) time.",
    },
    129: {
        "imports": "from collections import deque\nfrom typing import List, Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        view: List[int] = []
        queue = deque([root])
        while queue:
            level_size = len(queue)
            for index in range(level_size):
                node = queue.popleft()
                if index == level_size - 1:
                    view.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return view
""",
        "plain": "Stand to the right of the tree and list the first node you see on each depth, from top to bottom. If a right child is missing, a left child at that depth becomes visible.",
        "pattern": "Same BFS-by-level as level order, but keep only the last node processed in each level (left-to-right order makes the last one the rightmost). The view list is a global accumulation; there is no recursive return.",
        "brute": "Compute full level-order lists and take `level[-1]` from each. Correct, extra lists. DFS from the right, recording the first visit at each depth, is another complete solution.",
        "brute_complexity": ("O(n)", "O(w)"),
        "optimal": "BFS. For each level, iterate `index` from 0 to size-1. When `index == size-1`, that node is the rightmost on this depth; append it to `view`. Always enqueue left then right so order stays left-to-right. Empty tree yields [].",
        "why": "The right-side view is exactly the last occupant of each BFS layer when children are queued left-to-right. A missing right child simply means some left descendant is last in that layer. You do not need coordinates or a camera model.",
        "walkthrough": "Tree: 4, left 2 (left 1, right 3), right 7. Level size 1: index 0 is last, view=[4], enqueue 2, 7. Size 2: index 0 is 2 (not last), index 1 is 7 (last), view=[4, 7], enqueue 1, 3. Size 2: index 1 is 3, view=[4, 7, 3]. If 7 had no children, the last level would still contribute 3 from the left subtree.",
        "complexity": ("O(n)", "O(w)"),
        "edges": [
            "Empty tree: []",
            "Right spine only: every node is visible",
            "Left spine only: every node is still visible (each is last on its level)",
            "A deep left leaf below a short right child: that leaf appears after the right child in the view",
        ],
        "mistakes": [
            "Always taking `node.right` and skipping left-only depths",
            "Enqueuing right before left and then still treating the last index as rightmost (inconsistent)",
            "DFS left-first without overwriting, which records the leftmost node per depth",
        ],
        "takeaway": "Right side view is BFS last-in-level. Accumulate those values; do not confuse with 'follow right pointers only'.",
        "alternatives": "DFS visit right child first, append when `depth == len(view)` so the first time you reach a depth is the rightmost. Time O(n), stack O(h).",
    },
    130: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: Optional[TreeNode], path_max: int) -> int:
            if node is None:
                return 0
            good = 1 if node.val >= path_max else 0
            next_max = max(path_max, node.val)
            return good + dfs(node.left, next_max) + dfs(node.right, next_max)

        return dfs(root, root.val)
""",
        "plain": "A node is 'good' when no value on the path from the root down to that node is strictly larger than it. Count how many nodes satisfy that. The root is always good.",
        "pattern": "DFS with a running max passed DOWN as a parameter, and a count returned UP. The recursive call RETURNS the number of good nodes in that subtree (under the path max it received). The running max is not a global; each path has its own. You could instead increment a nonlocal counter; the return-sum version makes the split explicit.",
        "brute": "For every node, walk back toward the root (or store parent pointers) and scan the path for a larger value. That repeats path prefixes and can be O(n^2). Passing the max downward reuses the prefix in O(1).",
        "brute_complexity": ("O(n^2)", "O(h)"),
        "optimal": "dfs(node, path_max): if node is None, return 0. If `node.val >= path_max`, this node contributes 1, else 0. Recurse left and right with `next_max = max(path_max, node.val)`. Return the local 0/1 plus both child returns. Start with `dfs(root, root.val)` so the root always counts. Child calls return subtree counts; they do not write a shared total unless you choose a global instead.",
        "why": "Goodness depends only on the maximum above you, not on siblings. That maximum is a prefix property, so it can be threaded down the call stack. Subtree counts add because every node belongs to exactly one subtree of the current node. Equality counts as good (`>=`), so a plateau along the path still qualifies.",
        "walkthrough": "Tree: 3, left 1 (left 4), right 5 (left 0, right 2). Start dfs(3, 3): 3>=3, good=1, next_max=3. Left dfs(1, 3): 1>=3 is false, good=0, next_max still 3. dfs(4, 3): 4>=3, good=1, children 0. Left subtree returns 0+1+0=1. Right dfs(5, 3): 5>=3, next_max=5. dfs(0,5) and dfs(2,5) both 0. Right subtree returns 1. Root returns 1+1+1=3 (nodes 3, 4, 5). Returns are counts; the running max only travels downward as an argument.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Single node: 1",
            "Strictly decreasing path: only the root is good",
            "Strictly increasing path: every node is good",
            "Negatives: compare with the actual max, do not assume 0",
            "Duplicates on the path: still good because of >=",
        ],
        "mistakes": [
            "Using > instead of >= and dropping nodes equal to the prefix max",
            "Passing a global max instead of a per-path max, so a large left value poisons the right branch",
            "Forgetting to update path_max when the current node is larger",
            "Returning only the local 0/1 and dropping child counts",
        ],
        "takeaway": "Good nodes: running max goes down as a parameter; the good-count comes up as the return (or a separate global increment). Do not share one max across sibling paths.",
        "alternatives": "Same DFS with `nonlocal total` incremented when the node is good, helper returns None. Identical complexity.",
    },
    131: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node: Optional[TreeNode], low: float, high: float) -> bool:
            if node is None:
                return True
            if not (low < node.val < high):
                return False
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        return valid(root, float("-inf"), float("inf"))
""",
        "plain": "A binary search tree requires every node to be strictly greater than the entire left subtree and strictly less than the entire right subtree, not merely greater than its left child and less than its right child.",
        "pattern": "DFS with a legal open interval (low, high) passed DOWN. The recursive call RETURNS whether that subtree respects the interval. Bounds tighten at each step: left child inherits (low, node.val), right child inherits (node.val, high). There is no global except the constant infinities at the root. Comparing only to the parent is the trap this pattern exists to avoid.",
        "brute": "Inorder traversal into an array, then check that the array is strictly increasing. Correct because BST inorder is sorted. Uses O(n) extra memory (or O(h) if you only keep the previous value). The bounds method certifies as you go and can fail early.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "valid(node, low, high): empty is True. If `node.val` is not strictly inside (low, high), False. Both children must be valid with the narrowed windows. Start from (-inf, inf), or use `None` sentinels and skip a side of the comparison when that bound is missing. The return is a boolean for the whole subtree; the bounds are arguments, not return values.",
        "why": "A value deep on the right of a left child can still be larger than some ancestor. Parent-only checks miss that. The interval is exactly the constraint inherited from all ancestors: everything left of an ancestor A must be < A.val, everything right must be > A.val. Tightening high on the left and low on the right maintains that invariant.",
        "walkthrough": "Invalid tree: 5, left 3, right 7 (left 4). valid(5, -inf, inf) ok. Left valid(3, -inf, 5) ok. Right valid(7, 5, inf) ok. Then valid(4, 5, 7): 4 is not > 5, return False. A parent-only check would have accepted 4 < 7 and wrongly said True. Valid tree 5 / 3 / 7 with 7's left 6: valid(6, 5, 7) succeeds. Each call returned a boolean; bounds only moved downward.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Single node: True",
            "Duplicates: False (strict BST)",
            "Node that is fine vs parent but violates a grandparent bound",
            "Integer extremes: use inf or None so you do not collide with INT_MIN/MAX as node values",
            "Right child equal to root: invalid",
        ],
        "mistakes": [
            "Only checking left.val < node.val < right.val",
            "Using <= in the bound test when the tree must be strict",
            "Reusing a mutable bound object incorrectly across sibling calls",
            "Inorder solution that allows equal neighbors",
        ],
        "takeaway": "Validate a BST with min/max bounds passed down; the call RETURNS a boolean. Parent comparison alone is not a BST test.",
        "alternatives": "Inorder with `prev` held in a nonlocal: visit left, require node.val > prev, set prev, visit right. Returns boolean via a flag or via the recursion. O(n) time, O(h) space.",
    },
    132: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        remaining = k
        answer = 0

        def inorder(node: Optional[TreeNode]) -> None:
            nonlocal remaining, answer
            if node is None or remaining == 0:
                return
            inorder(node.left)
            if remaining == 0:
                return
            remaining -= 1
            if remaining == 0:
                answer = node.val
                return
            inorder(node.right)

        inorder(root)
        return answer
""",
        "plain": "In a BST, inorder visits values from smallest to largest. The k-th node you visit in that order is the k-th smallest value. Return it.",
        "pattern": "Inorder DFS with a countdown. The recursive calls do not return the answer; they RETURN nothing useful. A nonlocal `remaining` / `answer` pair is the accumulation: after finishing the left subtree you 'visit' this node, decrement, and maybe stop. Early `remaining == 0` cuts the rest of the walk. This is the opposite of maxDepth, where the return was the payload.",
        "brute": "Inorder into a list of all n values, then index `k-1`. Simple, always O(n) extra memory. Fine for interviews if n is small; the countdown version can stop at k and uses O(h) stack only.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Walk left, process node, walk right. Processing means `remaining -= 1`; when it hits 0, store `node.val` and stop descending. The helper's return is unused (None). The global/nonlocal is the visit count and the captured value. Start remaining at k so the k-th visit is the answer.",
        "why": "BST inorder is sorted by construction. The k-th visit is therefore the k-th smallest, with no extra selection logic. You do not need heap or sort. Stopping early is optional correctness-wise but is what interviewers expect when they mention 'inorder count'.",
        "walkthrough": "BST: 5, left 3 (left 2, right 4), right 7. k=4. Inorder hits 2 first: remaining 3. Then 3: remaining 2. Then 4: remaining 1. Then 5: remaining 0, answer=5, skip the right of 5. The calls on 7 never run. Recursive returns were all None; remaining and answer lived outside the frames.",
        "complexity": ("O(h + k)", "O(h)"),
        "edges": [
            "k = 1: leftmost node",
            "k = n: rightmost node",
            "Skewed left tree: k=1 still walks to the leftmost leaf",
            "Root-only tree: k must be 1",
        ],
        "mistakes": [
            "Preorder or postorder counting, which is not sorted order",
            "Off-by-one: decrementing in the wrong place relative to the left recursion",
            "Building the full list when the interview asked for O(h) extra space",
            "Not stopping after finding k, which is only a performance miss, not always a bug",
        ],
        "takeaway": "kth smallest: inorder visit count is GLOBAL; the recursive call returns nothing. Do not try to return height-style numbers here.",
        "alternatives": "Iterative inorder with an explicit stack: push left spine, pop, count, push right. Same early stop, O(h) space. Follow-up with node subtree sizes: jump left/right in O(h) per query after O(n) preprocess.",
    },
    133: {
        "imports": "from typing import List, Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index_of = {value: i for i, value in enumerate(inorder)}
        pre_index = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            nonlocal pre_index
            if left > right:
                return None
            root_val = preorder[pre_index]
            pre_index += 1
            node = TreeNode(root_val)
            mid = index_of[root_val]
            node.left = build(left, mid - 1)
            node.right = build(mid + 1, right)
            return node

        return build(0, len(inorder) - 1)
""",
        "plain": "Given a tree's preorder and inorder value lists (unique values), rebuild the original binary tree. Preorder tells you the next root; inorder tells you which values belong to its left versus right subtree.",
        "pattern": "Divide and conquer on an inorder range. A hashmap maps value -> inorder index so splits are O(1). A shared `pre_index` walks the preorder array once. Each recursive call RETURNS the TreeNode for that inorder slice (or None if the slice is empty). `pre_index` is the only global cursor; it must advance in preorder (root, then whole left, then whole right), which is why you build left before right.",
        "brute": "For each root, linearly scan inorder to find it, slice the two arrays, and recurse. Finding the root is O(n) per node, so O(n^2). Slicing also copies arrays. The hashmap plus index bounds removes both costs.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "Build a value-to-index map from inorder. `build(left, right)` consumes `preorder[pre_index]` as this subtree's root, bumps `pre_index`, looks up `mid` in inorder, then `node.left = build(left, mid-1)` and `node.right = build(mid+1, right)`. Empty range (`left > right`) returns None. The returned node is linked by the caller. After the top call, `pre_index` should equal n.",
        "why": "Preorder's first unused value is always the root of the current subtree. In inorder, that value sits between its left subtree values and its right subtree values. The two child ranges are contiguous, so the same preorder cursor can fill left completely before right. The hashmap is valid because values are unique.",
        "walkthrough": "preorder = [8, 3, 1, 6, 10], inorder = [1, 3, 6, 8, 10]. index_of[8]=3. build(0,4) makes node 8, pre_index=1. Left build(0,2): takes 3, mid=1, left build(0,0) takes 1 (leaf), right build(2,2) takes 6 (leaf). Right of 8 is build(4,4): takes 10. Recursion returns nodes upward: 1 and 6 hang off 3, 3 and 10 hang off 8. Each call returned a subtree root; pre_index was the shared scan position, not a return value.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Single value: one node",
            "Left-only tree: inorder is reversed preorder",
            "Right-only tree: inorder matches preorder",
            "Empty lists: None (if the judge allows)",
        ],
        "mistakes": [
            "Building the right child before the left, which steals preorder values from the left subtree",
            "Scanning inorder every time instead of hashing",
            "Using array slices that desynchronize preorder from inorder lengths",
            "Assuming values may duplicate (the index map would collide)",
        ],
        "takeaway": "buildTree RETURNS a node for an inorder range; a hashmap plus a preorder cursor is the global scan. Left recursion must run before right.",
        "alternatives": "Consume preorder with a deque popleft instead of an index. Same algorithm. Postorder+inorder is the symmetric problem: consume roots from the end and build right before left.",
    },
    134: {
        "imports": "from typing import Optional",
        "helpers": TREE_NODE,
        "code": """class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float("-inf")

        def max_gain(node: Optional[TreeNode]) -> int:
            nonlocal best
            if node is None:
                return 0
            left_gain = max(0, max_gain(node.left))
            right_gain = max(0, max_gain(node.right))
            best = max(best, left_gain + right_gain + node.val)
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return int(best)
""",
        "plain": "A path in this problem is any non-empty chain of connected nodes (no branching). Values may be negative. Find the path whose values sum to the largest possible number. It can start and end anywhere; it does not have to include the root.",
        "pattern": "Hard tree DP, same split as diameter. The recursive call RETURNS the best gain you can still offer a parent: this node's value plus at most one child (the better one), and only if that child gain is positive (`max(0, child)`). A GLOBAL `best` tracks the best path that BENDS here, using both children plus the node. Returning both children to the parent would create a fork, which is not a path.",
        "brute": "Enumerate every pair of nodes, find the unique path between them, and sum it. That is exponential or at best quadratic with extra LCA work. Negatives make 'skip a subtree' decisions that brute pairs still have to recompute.",
        "brute_complexity": ("O(n^2)", "O(h)"),
        "optimal": "Post-order `max_gain(node)`. Null contributes 0. Recurse first. Clamp each child return with `max(0, ...)` so a negative child is treated as 'do not extend that way'. Candidate path through this node as the high point: `left_gain + right_gain + node.val` (either gain may be 0). Update `best`. Return to the parent only `node.val + max(left_gain, right_gain)` — one side, never both. The public answer is `best`, not the height-style return at the root. If every number is negative, `best` still sees each node alone because both gains can be 0.",
        "why": "Any path has a unique highest node. At that node you may take left extension, right extension, both, or neither, but from the parent's perspective you are only allowed to continue one chain. That is why the return (upward gain) drops a child and why the global (bend) may keep both. Clamping at 0 is 'optional edge': including a negative child cannot help a simple path sum.",
        "walkthrough": "Tree: 9, left -2 (left 3), right 4 (left 1, right -3). max_gain(3): both children 0, best=3, return 3. max_gain(-2): left_gain=max(0,3)=3, right=0, best=max(3, 3-2+0)=3, return -2+3=1. max_gain(1): best stays at least 1, return 1. max_gain(-3): best at least -3, return -3. max_gain(4): left_gain=1, right_gain=max(0,-3)=0, bend=1+0+4=5, return 4+1=5. max_gain(9): left_gain=max(0,1)=1, right_gain=5, bend=1+5+9=15, return 9+5=14. Answer is the global 15, not the returned 14. The return dropped the weaker side so a parent could continue a single path; the global kept both sides at 9.",
        "complexity": ("O(n)", "O(h)"),
        "edges": [
            "Single node, possibly negative: that value",
            "All negative: the largest (least negative) node, not 0",
            "Linear chain: same as maximum subarray on the chain",
            "High-gain left and right of the root: the bend at the root uses both",
            "Child with huge negative: clamp to 0 so it is not taken upward",
        ],
        "mistakes": [
            "Returning left_gain + right_gain + node.val to the parent (forks the path; this is the main bug)",
            "Forgetting max(0, child) and being forced to take a harmful child",
            "Initializing best to 0, which is wrong when all nodes are negative",
            "Using the root's returned gain as the answer instead of the global bend tracker",
            "Allowing a path to skip the current node but still use both subtrees",
        ],
        "takeaway": "Hard: max path sum RETURNS a one-sided upward gain; GLOBAL is left+right+val at the bend. Never put both children in the returned gain.",
        "alternatives": "Return a pair `(upward_gain, best_in_subtree)` and drop `nonlocal`. Same recurrence, slightly heavier unpacking.",
    },
    135: {
        "imports": "from typing import List, Optional",
        "helpers": TREE_NODE,
        "code": """class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        tokens: List[str] = []

        def preorder(node: Optional[TreeNode]) -> None:
            if node is None:
                tokens.append("#")
                return
            tokens.append(str(node.val))
            preorder(node.left)
            preorder(node.right)

        preorder(root)
        return ",".join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        tokens = iter(data.split(","))

        def build() -> Optional[TreeNode]:
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = build()
            node.right = build()
            return node

        return build()
""",
        "plain": "Turn a binary tree into a string and later rebuild an identical tree from that string. Null children must be recorded; otherwise you cannot tell a missing left child from a missing right child.",
        "pattern": "Preorder with explicit null sentinels, joined by commas. serialize walks the tree and APPENDS to a token list (accumulation, the helper returns None). deserialize consumes the same token stream: the recursive call RETURNS a node (or None) for the next token, then builds left, then right, matching the write order. The iterator is shared global cursor, analogous to `pre_index` in construct-from-preorder.",
        "brute": "Level-order serialize with positions or lots of trailing nulls so every complete layer is present. Works, but the string can be huge on skewed trees if you pad like a heap array. Preorder plus sentinels is O(n) tokens for any shape.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "serialize: DFS preorder. Real node -> append its value, then left, then right. Null -> append `#` and stop. Join with commas. deserialize: split on commas, iterate. `build` reads one token; `#` returns None; otherwise construct a node, set left to `build()`, set right to `build()`, return the node. The recursive return is the reconstructed subtree. Do not join without sentinels: `1,2` cannot distinguish left child vs right child.",
        "why": "Preorder records the root before its subtrees, so the reader can allocate the node before recursively filling children. Null markers are the same information as 'this child range is empty' in the construct-tree problem. Because every child slot emits exactly one token (value or `#`), the iterator never needs extra lengths. Commas keep multi-digit and negative numbers unambiguous.",
        "walkthrough": "Tree: 2, left 1, right 4 (left 3). serialize visits 2, 1, None, None, 4, 3, None, None, None -> '2,1,#,#,4,3,#,#,#'. deserialize: token 2 makes a node, left build reads 1, its left `#` None, its right `#` None; right build reads 4, left build reads 3 (two `#`), right of 4 reads `#`. Each build() returned a node or None; the token iterator was the shared scan. Round-trip equals the original shape, including that 4 has no right child.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Empty tree: serialize to '#' and deserialize to None",
            "Single node: '7,#,#'",
            "Negative and multi-digit values: commas, not concatenation",
            "Skewed left chain: many '#' on the right slots",
            "Values that look like the sentinel: use '#' not a number, or a token that cannot appear as int text",
        ],
        "mistakes": [
            "Omitting null markers so left vs right is lost",
            "Using BFS join without encoding missing children",
            "Building right before left on deserialize while serialize wrote left first",
            "Splitting on empty string or not handling a lone '#'",
            "Returning the token list from serialize instead of a single joined string",
        ],
        "takeaway": "Hard: serialize accumulates preorder tokens (including '#'); deserialize's recursive call RETURNS each rebuilt node while a shared iterator consumes the string.",
        "alternatives": "BFS serialize with '#' for missing children, deserialize with a queue of parents. Same O(n). Parentheses encoding is possible but harder to parse.",
    },
}
