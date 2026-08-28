"""Content for sprints 101-120."""

PROBLEMS = {
    101: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        return prev
""",
        "plain": "Given the head of a singly linked list, reverse every next pointer so the original tail becomes the new head and the original head points at None. Return the new head. The list may be empty or a single node.",
        "pattern": "In-place pointer reversal. Hold three references — previous, current, and the saved successor — so you can flip one node's next without losing the remainder of the chain. This is the building block for reorder, palindrome, k-group reverse, and several other list problems.",
        "brute": "Walk the list once, push every node onto a stack or collect values in an array, then rewrite next pointers (or rebuild nodes) in reverse order. Correct, but it uses linear extra memory and hides the pointer-rewiring skill an interviewer wants to see.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Start with prev = None and current = head. While current is not None: snapshot nxt = current.next, point current.next at prev, then slide prev to current and current to nxt. When current falls off the end, prev sits on the new head. No dummy node is required because the empty-list and single-node cases fall out of the loop naturally.",
        "why": "Each iteration permanently plants the current node behind the already-reversed prefix. The snapshot of nxt is the only thing that keeps the unreversed suffix reachable. When the loop ends, every node except the new head has been pointed at by a later node, and the original head's next is None.",
        "walkthrough": "Reverse 7 -> 9 -> 2. Start prev=None, current=7. Snapshot nxt=9, set 7.next=None, then prev=7, current=9. Snapshot nxt=2, set 9.next=7, then prev=9, current=2. Snapshot nxt=None, set 2.next=9, then prev=2, current=None. Return 2. The chain is 2 -> 9 -> 7.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list: return None immediately.",
            "Single node: the loop runs once and that node points at None.",
            "Two nodes: the classic swap; original head becomes the tail.",
        ],
        "mistakes": [
            "Forgetting to save current.next before rewiring, which orphans the rest of the list.",
            "Returning current (always None) instead of prev.",
            "Using a recursive reverse without noting the O(n) call-stack cost.",
        ],
        "takeaway": "Reverse a list with three pointers: save next, flip current, then advance prev and current.",
        "alternatives": "A recursive reverse (`head.next.next = head; head.next = None`) is elegant but uses O(n) stack space. Mention it; implement the iterative version in an interview unless asked otherwise.",
    },
    102: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def mergeTwoLists(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next
""",
        "plain": "You are given two lists that are already sorted in nondecreasing order. Splice their nodes into one sorted list and return its head. Reuse the existing nodes; do not allocate a fresh node per value.",
        "pattern": "Two-pointer merge with a dummy head. The dummy lets you append without a special case for the first node. After one list is exhausted, hang the leftover suffix on the tail in one assignment.",
        "brute": "Copy every value into an array, sort, and rebuild a list. That ignores the given sorted order, costs O((n+m) log(n+m)), and allocates new nodes. Interviewers expect you to merge in linear time using the existing links.",
        "brute_complexity": ("O((n+m) log(n+m))", "O(n+m)"),
        "optimal": "Create a dummy node and a tail pointer sitting on it. While both lists still have nodes, attach the smaller head to tail.next, advance that list, then move tail forward. When one list empties, set tail.next to whichever list remains. Return dummy.next. Tie-break with <= so equal values stay stable from list1.",
        "why": "Because both inputs are sorted, the global next value is always the min of the two current heads. The dummy isolates the caller from whether the first chosen node came from list1 or list2. The final splice is valid because the leftover chain is already sorted and already greater than or equal to everything already merged.",
        "walkthrough": "Merge 2 -> 5 -> 8 and 3 -> 4 -> 9. Dummy tail picks 2, then 3, then 4, then 5, then 8. list1 is empty, so tail.next becomes 9. Result: 2 -> 3 -> 4 -> 5 -> 8 -> 9. After each pick, tail sits on the node just attached.",
        "complexity": ("O(n+m)", "O(1)"),
        "edges": [
            "One list is None: the result is the other list (possibly also None).",
            "All values in one list are smaller than the other: one inner-loop phase then a single splice.",
            "Duplicate values across lists: <= keeps the merge deterministic.",
        ],
        "mistakes": [
            "Forgetting to advance tail after attaching a node, which overwrites the same next pointer.",
            "Allocating new nodes instead of relinking, which wastes time and memory.",
            "Returning dummy instead of dummy.next.",
        ],
        "takeaway": "Dummy plus tail turns a merge into a loop that always attaches the smaller remaining head.",
        "alternatives": "A recursive merge (`if list1.val <= list2.val: list1.next = merge(list1.next, list2); return list1`) is shorter but uses O(n+m) stack space.",
    },
    103: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        first = head
        second = prev
        while second:
            nxt_first = first.next
            nxt_second = second.next
            first.next = second
            second.next = nxt_first
            first = nxt_first
            second = nxt_second
""",
        "plain": "Rearrange a list in place so nodes alternate from the front and the back: first, last, second, second-last, and so on. You are not asked to return a value; mutate the given head's chain. Length 0 or 1 is already done.",
        "pattern": "Split at the middle, reverse the second half, then zipper-merge the two halves. Finding the middle with slow/fast (stop so slow is the last node of the front half) keeps the split balanced and makes the reverse start at the correct node.",
        "brute": "Store every node in an array. Use two indices i and j walking inward, appending nodes in the order i, j, i+1, j-1, ... Then relink sequentially. Correct but O(n) extra space, which the in-place three-pass version avoids.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "1) Slow/fast until fast cannot take two steps; slow is the end of the first half (for even length, the left middle). 2) Detach slow.next, reverse that suffix iteratively. 3) Merge: while the reversed half remains, splice one node from first then one from second, saving both successors first. The first half is never shorter than the second, so the leftover (middle node on odd length) already sits at the end.",
        "why": "The desired order is the first half left-to-right interleaved with the second half right-to-left. Reversing the second half converts 'right-to-left' into a simple forward scan. Cutting slow.next prevents a cycle when the two halves are woven. The merge loop is driven by the reversed half because that half is the same length or one node shorter.",
        "walkthrough": "Reorder 1 -> 2 -> 3 -> 4 -> 5. Slow/fast stop with slow on 3. Reverse 4 -> 5 into 5 -> 4 and cut 3.next. Merge: 1 with 5, then 2 with 4. first lands on 3, second is None. Result: 1 -> 5 -> 2 -> 4 -> 3.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Two nodes 1 -> 2: slow stays on 1, second half is 2, merge leaves 1 -> 2.",
            "Even length 1 -> 2 -> 3 -> 4 becomes 1 -> 4 -> 2 -> 3.",
            "Always null the first half's tail before reversing or the weave can cycle.",
        ],
        "mistakes": [
            "Letting fast run until it is None so slow lands on the second middle, leaving an unbalanced split and a possible cycle.",
            "Forgetting to save first.next and second.next before splicing.",
            "Connecting the reversed half without cutting the original middle link.",
        ],
        "takeaway": "Reorder is three standard pieces: middle, reverse second half, zipper merge.",
    },
    104: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast = dummy
        slow = dummy
        for _ in range(n + 1):
            fast = fast.next
        while fast:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next
        return dummy.next
""",
        "plain": "Delete the node that sits n positions from the end of a singly linked list (n is at least 1 and at most the length). Return the new head, which may change if you delete the original first node.",
        "pattern": "Dummy node plus two pointers with a fixed gap of n+1. After fast walks off the end, slow sits on the predecessor of the victim, so deletion is one next-pointer assignment. The dummy makes deleting the head the same as deleting any other node.",
        "brute": "Count the length in one pass, then walk length-n steps from the head (or from a dummy) and unlink. Two passes, still linear, but the gap trick is the one-pass version interviews prefer once you already know the length-count solution.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Hang a dummy in front of head. Advance fast n+1 steps from dummy so the gap between fast and slow is n+1 nodes. Then walk both until fast is None. Slow is now immediately before the nth-from-end node. Set slow.next = slow.next.next. Return dummy.next. Constraints guarantee n is valid, so fast never falls off during the initial gap setup.",
        "why": "If the list has L nodes, the node to delete is at 1-based index L-n+1, so its predecessor is at L-n. Starting slow at dummy (index 0 in a 1-based dummy numbering) and keeping fast n+1 ahead means when fast has taken L+1 steps and is None, slow has taken L-n steps and sits on the predecessor. Dummy is required so that predecessor exists even when n equals L.",
        "walkthrough": "Remove n=2 from 6 -> 1 -> 4 -> 8. Dummy -> 6 -> 1 -> 4 -> 8. Fast jumps n+1=3 steps onto 4. Then both walk: fast=8/slow=6, fast=None/slow=1. Unlink 1.next (the node 4). Result: 6 -> 1 -> 8. If n=4, fast's gap walk lands on 8; the second loop does not run; slow stays on dummy and dummy.next skips 6, deleting the head.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "n equals the length: delete the head via dummy.",
            "n is 1: delete the tail; slow ends on the second-to-last real node.",
            "Single node with n=1: dummy.next becomes None.",
        ],
        "mistakes": [
            "Gapping by n instead of n+1, so slow lands on the victim instead of its predecessor and you cannot unlink it cleanly.",
            "Omitting the dummy, then special-casing head deletion.",
            "Assuming n is 1-based from the tail but walking off the list when n is invalid (the problem guarantees it is valid).",
        ],
        "takeaway": "To delete from the end in one pass, park a predecessor pointer n+1 behind a leader, using a dummy so the head is not special.",
    },
    105: {
        "imports": "from typing import Optional",
        "helpers": """class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random
""",
        "code": """class Solution:
    def copyRandomList(self, head: Optional[Node]) -> Optional[Node]:
        if not head:
            return None
        current = head
        while current:
            copy = Node(current.val)
            copy.next = current.next
            current.next = copy
            current = copy.next
        current = head
        while current:
            if current.random:
                current.next.random = current.random.next
            current = current.next.next
        dummy = Node(0)
        tail = dummy
        current = head
        while current:
            copy = current.next
            current.next = copy.next
            tail.next = copy
            tail = copy
            current = current.next
        return dummy.next
""",
        "plain": "Deep-copy a list where each node has a next pointer and a random pointer that may land on any node or None. The clone must be a new graph of nodes with the same val, next shape, and random shape, sharing no objects with the original.",
        "pattern": "Interleave each copy immediately after its original (A -> A' -> B -> B'), wire randoms using the identity A'.random = A.random.next, then unweave the two lists. A hashmap original->copy is the extra-space alternative; interleaving keeps extra memory to the new nodes themselves.",
        "brute": "First pass: create every copy and store original -> copy in a dictionary. Second pass: for each original, set copy.next = map[original.next] and copy.random = map[original.random]. Clear and O(n) extra space besides the output. Perfectly acceptable; the interleave method is the O(1)-extra-space follow-up.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Pass 1: for each original node, insert a clone with the same val right after it. Pass 2: if original.random exists, original.next.random = original.random.next (the clone sitting beside the random target). Pass 3: walk originals, peel off each clone onto a dummy-headed result list, and restore original.next to skip the clone. After pass 3 both lists are independent.",
        "why": "Inserting the clone next to its source turns 'the clone of X' into the constant-time expression X.next while the lists are still woven. Random wiring then does not need a map. Unweaving must restore originals first (`current.next = copy.next`) before advancing, and attaching copies through a separate tail so copy.next becomes the next clone on the following iteration.",
        "walkthrough": "Original: A(7) -> B(13), with A.random=B and B.random=A. After interleave: A -> A' -> B -> B'. Random pass: A'.random = B' and B'.random = A'. Unweave restores A -> B and yields A' -> B' with the same randoms. Empty input returns None before any allocation.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list.",
            "Single node whose random is itself: after interleave, node.next.random = node.next.",
            "Random pointers that are None must stay None; skip the assignment.",
            "Random can skip ahead or point backward; the weave still finds the clone as target.next.",
        ],
        "mistakes": [
            "Forgetting to restore original.next, mutating the caller's list.",
            "Setting copy.random = original.random (aliasing the old node) instead of original.random.next.",
            "Advancing current by one during the random pass instead of two, which lands on a clone and reads the wrong random.",
        ],
        "takeaway": "Weave clones beside originals so 'the copy of X' is X.next, wire randoms, then split.",
        "alternatives": "Hash map original -> copy in two passes. Same time, O(n) extra space, fewer pointer-mutation bugs. Lead with the map if you want a clean first solution, then mention weaving.",
    },
    106: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def addTwoNumbers(
        self,
        l1: Optional[ListNode],
        l2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        carry = 0
        while l1 or l2 or carry:
            total = carry
            if l1:
                total += l1.val
                l1 = l1.next
            if l2:
                total += l2.val
                l2 = l2.next
            carry = total // 10
            tail.next = ListNode(total % 10)
            tail = tail.next
        return dummy.next
""",
        "plain": "Two numbers are stored digit-by-digit in reverse (least significant digit at the head). Add them and return the sum in the same reversed-digit list form. Digits are 0-9; the lists may have different lengths; a final carry can create an extra node.",
        "pattern": "Schoolbook addition on linked lists: one pass, a running carry, and a dummy tail for the result. Continue while either input or the carry remains so a trailing 1 is not dropped.",
        "brute": "Convert each list to an integer (or a string), add, then emit a new reversed list. Hidden overflow if you use fixed-width ints in other languages, and you walk the data three times. The digit-wise loop is simpler and portable.",
        "brute_complexity": ("O(n+m)", "O(n+m)"),
        "optimal": "Dummy + tail, carry starts at 0. Each step: total = carry plus l1.val if l1 else 0 plus l2.val if l2 else 0. Emit total % 10, set carry = total // 10, advance whichever inputs were used. Loop until both lists are exhausted and carry is 0. Return dummy.next. Never mutate the inputs.",
        "why": "Because digits are already least-significant-first, addition aligns naturally from the heads. The carry is at most 1 + 9 + 9 = 19, so a single digit plus a 0/1 carry always represents the next place. The loop condition includes carry so a sum like 5 + 5 produces 0 -> 1 rather than a lone 0.",
        "walkthrough": "Add 5 -> 6 (65) and 7 -> 4 -> 9 (947). Step: 5+7+0=12, emit 2, carry 1. Step: 6+4+1=11, emit 1, carry 1. Step: 0+9+1=10, emit 0, carry 1. Step: carry 1, emit 1. Result 2 -> 1 -> 0 -> 1, which is 1012.",
        "complexity": ("O(max(n, m))", "O(max(n, m))"),
        "edges": [
            "Different lengths: treat a missing digit as 0.",
            "Final carry after both lists end (5 + 5, or 9 -> 9 + 1).",
            "One list empty: the result is the other list plus possible carry (though LeetCode usually gives at least one node each).",
            "Leading zeros in the numeric sense are just high-order digits at the tail; do not strip them except the dummy.",
        ],
        "mistakes": [
            "Stopping when both lists end even if carry is still 1.",
            "Mutating l1 in place and returning it, which fails when l2 is longer or a new carry node is needed.",
            "Using total / 10 in Python 3 (float) instead of //.",
        ],
        "takeaway": "List addition is digit + digit + carry, looped until inputs and carry are gone.",
    },
    107: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
""",
        "plain": "Return whether a singly linked list contains a cycle — some node whose next chain can reach itself again. You do not need the cycle's start, only a yes/no. The list may be empty.",
        "pattern": "Floyd's tortoise and hare: two pointers on the same list, one moving one step and the other two. If there is a cycle they must meet; if the fast pointer hits None there is no cycle. Identity comparison (`is`), not value comparison.",
        "brute": "Walk the list with a set of seen node identities. If you try to insert a node already in the set, there is a cycle. O(n) extra memory. Floyd's algorithm answers the same question in constant space.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "slow and fast both start at head. While fast and fast.next exist, advance slow by one and fast by two, then check whether they refer to the same object. Meeting means a cycle. If fast cannot take a double step, the list is acyclic. Do not move before the first check on the initial head-equals-head; that would false-positive on every nonempty list. The check belongs after the advances.",
        "why": "On an acyclic list, fast reaches the end. On a cyclic list, once both are inside the loop of length C, the gap between them changes by one each iteration modulo C, so it becomes 0 in at most C steps. Starting together is fine because you only compare after they have moved. Object identity is required because two different nodes can share a val.",
        "walkthrough": "List 3 -> 8 -> 1 -> 8 (cycle back to the second node). Iteration 1: slow=8, fast=1. Iteration 2: slow=1, fast=8. Iteration 3: slow=8, fast=8. They meet, return True. Acyclic 3 -> 8 -> 1: fast becomes None after the second double-step, return False.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list or single node with next None: False.",
            "Single node pointing to itself: True after one iteration.",
            "Cycle that does not include the head (tail links to a middle node).",
        ],
        "mistakes": [
            "Comparing slow.val == fast.val instead of identity.",
            "Checking slow is fast before moving, which is always true at the start.",
            "Advancing fast with fast.next without guarding fast itself.",
        ],
        "takeaway": "Cycle detection is two speeds and an identity check after each move.",
        "alternatives": "Hash set of node ids. Simpler to write, linear space. Floyd is the expected constant-space answer.",
    },
    108: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
""",
        "plain": "You have an array of n+1 integers whose values all lie in 1..n. Exactly one value is repeated (it may appear more than twice). Find that repeated value without modifying the array and using only constant extra memory.",
        "pattern": "Treat the array as a functional graph: from index i there is an edge to nums[i]. Because values are in 1..n, index 0 has no incoming edge, and the duplicate value is the unique node with two incoming edges — the entrance of a cycle. Floyd's cycle-finding on this graph yields that entrance.",
        "brute": "Sort a copy and scan for a run of equal neighbors, or put values in a set until an insert fails. Both violate the spirit of the constraints (linear extra space, or extra memory plus not in-place). Binary search on the value range ('how many nums <= mid') is a valid O(n log n) / O(1) alternative that does not use the cycle view.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Phase 1: slow = nums[slow], fast = nums[nums[fast]] from nums[0] until they equal; they meet inside the cycle. Phase 2: reset slow to nums[0] and walk both one step at a time until they equal; that value is the duplicate. Use a do-while-style loop (always move before comparing) so the start does not count as a meeting.",
        "why": "Pigeonhole: n+1 entries, n possible values, at least one duplicate. In the next-index graph, the duplicate D is the only index pointed at twice, so a cycle starts at D. Floyd's second phase is the standard 'meeting point to cycle entrance' argument: distance from start to entrance equals distance from the first meeting point to the entrance around the cycle. Values, not indices, are what we return — and the entrance node is labeled with D.",
        "walkthrough": "nums = [2, 1, 3, 1] (n=3, duplicate 1). Graph: 0->2->3->1->1->... Cycle at 1. Phase 1: slow and fast start at 2; they walk until both sit on 1. Phase 2: slow resets to 2, fast stays at 1; next steps 2->3 and 1->1, then 3->1 and 1->1. They meet at 1, the duplicate.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Duplicate appears twice vs many times; Floyd still reports the cycle entrance.",
            "Duplicate is 1 or n, including nums like [1, 1].",
            "The cycle can be a self-loop (nums[d] == d) when the duplicate points at itself.",
        ],
        "mistakes": [
            "Starting Floyd at index 0 as the node rather than nums[0], mixing index space and value space inconsistently.",
            "Comparing before the first move, which always matches at the start.",
            "Sorting in place, which mutates the input against the usual interview constraint.",
        ],
        "takeaway": "A duplicate in 1..n stored in n+1 slots is a linked-list cycle; Floyd's entrance is the answer.",
        "alternatives": "Count how many values are <= mid in a binary search over [1, n]. O(n log n) time, O(1) space, no graph story. Bit marking or swapping into index positions mutates the array.",
    },
    109: {
        "imports": "from typing import Optional",
        "helpers": "",
        "code": """class _LRUNode:
    def __init__(self, key: int = 0, val: int = 0):
        self.key = key
        self.val = val
        self.prev: Optional["_LRUNode"] = None
        self.next: Optional["_LRUNode"] = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map: dict[int, _LRUNode] = {}
        self.head = _LRUNode()
        self.tail = _LRUNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node: _LRUNode) -> None:
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_tail(self, node: _LRUNode) -> None:
        prev_node = self.tail.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.tail
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_to_tail(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.val = value
            self._remove(node)
            self._add_to_tail(node)
            return
        node = _LRUNode(key, value)
        self.map[key] = node
        self._add_to_tail(node)
        if len(self.map) > self.capacity:
            lru = self.head.next
            self._remove(lru)
            del self.map[lru.key]
""",
        "plain": "Design a cache with a fixed capacity that supports get(key) and put(key, value) in average O(1). get returns the value or -1 on a miss. Both get and put count as a use: the least recently used key is the eviction victim when put would exceed capacity. Updating an existing key changes its value and marks it most recently used.",
        "pattern": "Hash map plus doubly linked list. The map gives O(1) lookup by key. The list stores recency: dummy head's next is LRU, dummy tail's prev is MRU. Move-to-end on every hit or update; evict from the front when over capacity. Store key inside the list node so eviction can delete from the map without a reverse lookup.",
        "brute": "Keep a list or array of (key, value, timestamp) pairs. get and put scan for the key, then scan again to find the oldest timestamp on eviction. Every operation is O(capacity). Fine for tiny caches, not for the O(1) requirement.",
        "brute_complexity": ("O(capacity) per operation", "O(capacity)"),
        "optimal": "Sentinel head and tail so insert/remove never special-case empty edges. get: miss returns -1; hit splices the node out and appends it before tail, then returns val. put: if the key exists, update val and move to tail; else create a node, map it, append to tail, and if len(map) > capacity remove head.next and delete that node's key from the map. Never use a mutable default. Capacity is at least 1 in typical prompts, but the eviction check is still written as a simple length compare.",
        "why": "O(1) recency updates need splice in the middle of a list, which a doubly linked list supports if you already hold the node (from the map). Dummies mean every real node has both neighbors, so _remove is four pointer writes with no branches. Keys live on nodes because the LRU victim is identified by list position, not by a map iteration.",
        "walkthrough": "capacity=2. put(1,10): list [1]. put(2,20): list [1,2] (2 is MRU). get(1) returns 10 and moves 1 to MRU: [2,1]. put(3,30) exceeds capacity, evicts LRU key 2, list [1,3]. get(2) is -1. get(1) returns 10 and list becomes [3,1].",
        "complexity": ("O(1) per get/put", "O(capacity)"),
        "edges": [
            "get of a missing key returns -1 and must not change recency.",
            "put on an existing key updates the value and refreshes recency without growing size.",
            "capacity 1: every new key evicts the only resident.",
            "Repeated get of the same key keeps that key MRU and never evicts it in favor of a colder key.",
        ],
        "mistakes": [
            "Using a singly linked list, which cannot splice out a middle node in O(1).",
            "Forgetting to store key on the node, then being unable to delete the map entry on eviction.",
            "Evicting before inserting when the key already exists, which can drop the wrong entry or shrink below capacity.",
            "Leaving the evicted node in the map, so later get returns a detached node.",
        ],
        "takeaway": "LRU is a hash map for lookup and a dummy-headed DLL for recency; move-to-tail on use, drop head.next on overflow.",
        "alternatives": "`collections.OrderedDict`: `move_to_end` on get/put, `popitem(last=False)` to evict. Cleaner in production Python; implement the DLL in an interview so you can talk through the pointers.",
    },
    110: {
        "imports": "import heapq\nfrom typing import List, Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap: list[tuple[int, int, ListNode]] = []
        unique = 0
        for node in lists:
            if node:
                heapq.heappush(heap, (node.val, unique, node))
                unique += 1
        dummy = ListNode(0)
        tail = dummy
        while heap:
            value, _, node = heapq.heappop(heap)
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, unique, node.next))
                unique += 1
        return dummy.next
""",
        "plain": "Merge k already-sorted linked lists into one sorted list. Some entries in the input array may be None. Reuse existing nodes. k can be large, so repeatedly scanning all k heads would be too slow.",
        "pattern": "Min-heap of the current head of each list. Each popped node is appended to the result, and if it has a successor that successor is pushed. Store (val, unique_id, node) so Python never compares ListNode objects when values tie.",
        "brute": "Merge lists one by one with the linear two-list merge. Cost is O(k n) if each merge walks a growing result: first merge 2n, then 3n, ... Pairwise divide-and-conquer merge is already O(n log k) and a strong alternative; a full sort of all values is O(n log n) extra memory.",
        "brute_complexity": ("O(k n)", "O(1)"),
        "optimal": "Push every nonempty list head as (val, unique, node) onto a heap, bumping unique each push. Dummy/tail for the output. Pop the smallest, attach it, and if node.next exists push (node.next.val, unique, node.next). The heap never holds more than k nodes. unique is a monotonic int so tied values compare ids, not nodes.",
        "why": "At every moment the next global minimum must be one of the k current heads. A heap extracts that minimum in O(log k). The unique id is required because heapq tuple-compares left to right and ListNode does not define <. Reusing list indices as the id also works while each list contributes at most one heap entry; a global counter also works if you push successors with a fresh id.",
        "walkthrough": "Lists: 1 -> 4, 2 -> 3, 0 -> 5. Heap starts with (1,a), (2,b), (0,c). Pop 0, push 5. Pop 1, push 4. Pop 2, push 3. Then 3, 4, 5. Result 0 -> 1 -> 2 -> 3 -> 4 -> 5. Empty input or all-None lists leave the heap empty and return dummy.next which is None.",
        "complexity": ("O(n log k)", "O(k)"),
        "edges": [
            "lists is empty or every head is None.",
            "k = 1: the heap just replays that one list.",
            "A list is a single node; after popping it nothing is pushed back.",
            "Equal values across lists: unique ids keep the heap comparison total.",
        ],
        "mistakes": [
            "Pushing (val, node) so heapq tries to order nodes and raises TypeError.",
            "Pushing all nodes up front, which still works but uses O(n) heap space instead of O(k).",
            "Forgetting to skip None heads at the start.",
        ],
        "takeaway": "k-way merge is a size-k min-heap of list heads; tie-break with an id so nodes are never compared.",
        "alternatives": "Divide and conquer: merge lists[i] with lists[j] in pairs until one list remains. Same O(n log k) time, O(log k) recursion (or iterative pairing) and no heap. Mention both.",
    },
    111: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
""",
        "plain": "Return the middle node of a nonempty singly linked list. If the length is even, return the second of the two middle nodes (the start of the back half).",
        "pattern": "Same slow/fast pairing as cycle detection, but the goal is position, not a meeting. Fast jumping two nodes for each slow step lands slow on the middle when fast can no longer move. Starting both at head yields the second middle on even length.",
        "brute": "Count n in one pass, then walk n//2 steps from the head (integer division gives the second middle when n is even). Two passes, still O(1) space. Slow/fast is the one-pass form.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "slow = fast = head. While fast is not None and fast.next is not None, slow = slow.next and fast = fast.next.next. Return slow. Empty head is not given; if it were, returning head is correct. No dummy needed.",
        "why": "Let n be the length. After k double-steps fast has taken 2k node hops. The loop stops when 2k >= n (fast is None) or 2k+1 >= n (fast.next is None). Then k = n//2, so slow has moved n//2 steps from the head — exactly the second middle when n is even (0-based index n//2).",
        "walkthrough": "1 -> 2 -> 3 -> 4 -> 5. Steps: slow2/fast3, slow3/fast5, then fast.next is None. Return 3. Even list 1 -> 2 -> 3 -> 4: slow2/fast3, slow3/fast None. Return 3, the second middle.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Single node: loop never runs, return head.",
            "Two nodes: one iteration, return the second node.",
            "Even vs odd length: this exact loop condition selects the second middle when even.",
        ],
        "mistakes": [
            "Starting fast at head.next to get the first middle on even length — that is a different problem (for example the split in merge sort).",
            "Using while fast.next and fast.next.next, which returns the first middle on even length.",
            "Returning slow.next by accident on odd lists.",
        ],
        "takeaway": "slow/fast from the same start returns the second middle when length is even.",
    },
    112: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return True
        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt
        left = head
        right = prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True
""",
        "plain": "Decide whether a linked list of values reads the same forward and backward. Typical follow-up: do it in O(n) time and O(1) extra memory, which means you may reverse part of the list in place.",
        "pattern": "Find the start of the second half (slow stops on the first-half tail), reverse that half, then compare values pairwise from the two heads. Odd length leaves a middle node that is skipped automatically because the reversed half is shorter.",
        "brute": "Copy every value into an array and check palindrome with two indices. O(n) extra space, trivial logic. The in-place reverse is what interviews ask after you mention the array.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Slow/fast with while fast.next and fast.next.next so slow is the last node of the front half. Reverse slow.next iteratively. Compare head vs the reversed head until the reversed half is exhausted. Optional (not required): reverse the second half again to restore the list. Mismatch on any pair is False; finishing the loop is True.",
        "why": "A palindrome's second half is the reverse of its first half (ignoring a middle node). Reversing the back half makes that comparison a forward walk. Stopping fast one step earlier than the 'second middle' finder keeps the first half at least as long as the second, so the compare loop is driven by the reversed side and never reads past the middle.",
        "walkthrough": "1 -> 8 -> 8 -> 1. Slow stops on the first 8. Reverse 8 -> 1 into 1 -> 8. Compare 1 vs 1, then 8 vs 8. True. Odd list 1 -> 4 -> 1: slow on 4, reverse 1, compare 1 vs 1, right ends, middle 4 is never compared. True. 1 -> 4 -> 2: compare 1 vs 2, False.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Length 0 or 1: True without reversing.",
            "Length 2: equal values True, otherwise False.",
            "Entire list equal values: True.",
            "Mismatch only at the center pair on even length.",
        ],
        "mistakes": [
            "Using the second-middle split so the first half is shorter and the compare loop needs extra guards.",
            "Comparing nodes with `is` instead of vals.",
            "Forgetting that reversing mutates the input; mention restoration if the interviewer cares.",
        ],
        "takeaway": "Palindrome list: reverse the back half and compare; O(1) space besides the nodes themselves.",
    },
    113: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def getIntersectionNode(
        self,
        headA: Optional[ListNode],
        headB: Optional[ListNode],
    ) -> Optional[ListNode]:
        if not headA or not headB:
            return None
        pointer_a = headA
        pointer_b = headB
        while pointer_a is not pointer_b:
            pointer_a = pointer_a.next if pointer_a else headB
            pointer_b = pointer_b.next if pointer_b else headA
        return pointer_a
""",
        "plain": "Two singly linked lists may share a suffix (the same node objects from some point to the tail). Return the first shared node, or None if they never join. Values may repeat; identity of nodes is what matters, not val.",
        "pattern": "Two pointers that switch heads when they fall off their list. After at most two passes, both have walked len(A)+len(B) steps and are aligned on the intersection, or both are None. No length precomputation, no set.",
        "brute": "Put every node of A in a hash set of ids, then walk B until a node is in the set. O(n+m) time and O(n) space. Measuring both lengths, advancing the longer list by the difference, then walking together is the O(1)-space two-pass classic. The switch-head trick is that idea with the difference encoded in the extra walk.",
        "brute_complexity": ("O(n+m)", "O(n)"),
        "optimal": "pointer_a, pointer_b start at the two heads. While they are not the same object, each steps to next, or to the other list's head when it is None. When they are equal, return that reference (possibly None). Use `is not`, never val equality. Do not splice the lists together.",
        "why": "Let a, b be the unique prefixes and c the shared suffix. Pointer A walks a+c then b; pointer B walks b+c then a. Both reach the first shared node after a+b+c steps. If c is empty they both hit None at the same time after a+b steps. Switching to the other head (not wrapping the same list) is what equalizes the remaining distance.",
        "walkthrough": "A: 4 -> 1 -> 8 -> 7, B: 5 -> 6 -> 1 -> 8 -> 7, sharing the node 8. Unique prefixes length 2 and 3. After pointer_a finishes A it continues on B; pointer_b finishes B and continues on A. They meet at 8. Disjoint lists: both become None together and the loop stops with a None return.",
        "complexity": ("O(n+m)", "O(1)"),
        "edges": [
            "No intersection: both pointers become None.",
            "Intersection at the head of one list (that head is a node on the other list).",
            "One list is a suffix of the other.",
            "Either head is None.",
        ],
        "mistakes": [
            "Comparing vals, which false-positives on duplicate numbers in disjoint lists.",
            "Writing `pointer_a = pointer_a.next if pointer_a.next else headB`, which never uses the None state and skips the alignment.",
            "Connecting tail of A to B, which mutates input and can create a cycle if they already intersect.",
        ],
        "takeaway": "Intersection is identity, not value; two pointers that swap lists cancel the prefix-length gap.",
    },
    114: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        while prev.next and prev.next.next:
            first = prev.next
            second = first.next
            first.next = second.next
            second.next = first
            prev.next = second
            prev = first
        return dummy.next
""",
        "plain": "Swap every two adjacent nodes in a linked list, by relinking nodes rather than copying values. A leftover last node when the length is odd stays in place. Return the new head.",
        "pattern": "Dummy plus a prev pointer sitting before each pair. Relink prev -> second -> first -> rest, then move prev to first (the new tail of the pair) for the next iteration. This is the k=2 case of reverse-in-k-group.",
        "brute": "Store nodes in an array and swap index 0 with 1, 2 with 3, then rebuild next pointers. Extra space. Value-swapping (`first.val, second.val = second.val, first.val`) cheats the 'swap nodes' requirement if the interviewer forbids it.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "dummy.next = head, prev = dummy. While a pair exists: first = prev.next, second = first.next. Then first.next = second.next, second.next = first, prev.next = second, prev = first. The leftover odd node is naturally left attached. Return dummy.next so a swap of the first pair still returns the correct head.",
        "why": "Three pointer writes invert a pair without a temporary list: the original first must point at what followed the pair, the original second must point at first, and the node before the pair must point at second. After the swap, first is the last node of the pair, so it is the prev for the next pair. Dummy makes the first pair identical to later ones.",
        "walkthrough": "1 -> 2 -> 3 -> 4. First pair: prev=dummy, first=1, second=2. Relink to dummy -> 2 -> 1 -> 3 -> 4, prev moves to 1. Second pair: first=3, second=4. Relink to dummy -> 2 -> 1 -> 4 -> 3. Odd leftover example 1 -> 2 -> 3 ends as 2 -> 1 -> 3 because the loop stops when prev.next.next is missing.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list or single node: return head unchanged.",
            "Exactly two nodes: dummy makes the new head the original second.",
            "Odd length: last node stays.",
        ],
        "mistakes": [
            "Moving prev to second after the swap; second is now the front, so the next search skips a node or cycles.",
            "Swapping values when asked to swap nodes.",
            "Losing second.next before first.next is reassigned.",
        ],
        "takeaway": "Pairs swap with a dummy and three rewires; prev then sits on the original first, now the pair's tail.",
        "alternatives": "Recursion: swap the first pair and set first.next = swapPairs(rest). O(n) stack.",
    },
    115: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy
        while True:
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next
            group_next = kth.next
            prev = group_next
            current = group_prev.next
            while current is not group_next:
                nxt = current.next
                current.next = prev
                prev = current
                current = nxt
            new_tail = group_prev.next
            group_prev.next = kth
            group_prev = new_tail
""",
        "plain": "Reverse the list in contiguous groups of exactly k nodes. If a trailing run has fewer than k nodes, leave that run in original order. Relink nodes; do not only swap values. k is at least 1.",
        "pattern": "Dummy-headed iteration: count k nodes from the node before the group; if you cannot, stop without reversing. Reverse that run by iterating until the node after the group (standard reverse with prev initialized to group_next). Then connect the previous group's tail to the new head (the old kth node) and slide the boundary to the new tail (the old group head).",
        "brute": "Dump nodes into an array, reverse each complete slice of length k, relink. Extra O(n) space. The in-place version is the interview target and is the general form of swap-pairs.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "dummy -> head, group_prev = dummy. Loop: walk k steps from group_prev to find kth; if any step is None, return dummy.next (leftover stays). group_next = kth.next. Reverse the open interval [group_prev.next, group_next) with prev starting at group_next so the new tail already points at the leftover. After reverse, the node that group_prev.next still references is the new tail; kth is the new head. Set group_prev.next = kth and group_prev = new_tail.",
        "why": "Reversing exactly k nodes is ordinary pointer reversal once you know the stop sentinel (group_next) and the predecessor of the group. Initializing prev to group_next — not None — is what attaches the reversed group to the unreversed suffix in the same pass. Not reversing a short tail is the only extra rule; it is implemented by bailing out when the k-count fails, before any mutation of that tail.",
        "walkthrough": "1 -> 2 -> 3 -> 4 -> 5, k=2. Dummy, group_prev=dummy. kth=2, group_next=3. Reverse 1,2 with prev=3: 2 -> 1 -> 3 -> 4 -> 5. new_tail=1, group_prev=1. Next kth=4, reverse 3,4: 2 -> 1 -> 4 -> 3 -> 5. Next k-count from 3 reaches None after one step; return. Leftover 5 is untouched. For k=3 the first group becomes 3 -> 2 -> 1 -> 4 -> 5 and 4 -> 5 stays.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k == 1: every group-count succeeds with no visible change (reverse of one node).",
            "k equals the length: the whole list reverses.",
            "n not divisible by k: last remainder stays in order.",
            "k greater than n: return the list unchanged.",
        ],
        "mistakes": [
            "Reversing the leftover short group.",
            "Setting prev = None when reversing a group, which detaches it from the suffix until a later fix-up (easy to forget).",
            "Advancing group_prev to kth (the new head) instead of the new tail, which then tries to reverse already-reversed nodes.",
            "Off-by-one when counting k from group_prev (must take k next-steps, not k-1).",
        ],
        "takeaway": "k-group reverse: only reverse when k nodes exist; reverse toward the next group's start; dummy + group_prev stitches groups.",
        "alternatives": "Recurse: if fewer than k nodes remain, return head; otherwise reverse the first k and set the old head's next to reverseKGroup(rest, k). O(n/k) stack frames.",
    },
    116: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head
        slow = head
        fast = head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        mid = slow.next
        slow.next = None
        left = self.sortList(head)
        right = self.sortList(mid)
        return self._merge(left, right)

    def _merge(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode],
    ) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 if list1 else list2
        return dummy.next
""",
        "plain": "Sort a singly linked list into nondecreasing order and return the new head. Aim for O(n log n) time. Interviewers often accept O(log n) recursion depth from top-down merge sort; bottom-up merge sort is the strict O(1)-extra variant.",
        "pattern": "Merge sort on lists: split at the middle (slow starts at head, fast at head.next so the cut is balanced), recursively sort each half, then merge two sorted lists with a dummy. Cutting slow.next before the recursive calls is mandatory so the halves are independent.",
        "brute": "Copy values to an array, sort, write them back. O(n) extra memory and you are sorting values, not nodes. Insertion sort on the list is O(n^2) and rarely asked except as a contrast.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Base case: 0 or 1 node. Split: slow = head, fast = head.next, then the usual double step; mid = slow.next; slow.next = None. Recurse on head and mid. Merge like mergeTwoLists (dummy, take the smaller head each time, splice leftover). Top-down uses O(log n) stack; mention bottom-up (iterating merge width 1, 2, 4, ...) if they insist on O(1) extra.",
        "why": "Merge sort's divide-and-conquer is pointer-friendly: splitting is a middle find, combining is the already-known two-list merge, and neither step needs random access. Starting fast one node ahead makes even-length lists split in half rather than n-1 vs 1, which keeps depth logarithmic. Stability follows from <= in the merge.",
        "walkthrough": "4 -> 1 -> 3 -> 2. Split after slow on 1, halves 4 -> 1 and 3 -> 2. Left splits into 4 and 1, merges to 1 -> 4. Right merges to 2 -> 3. Final merge: 1 -> 2 -> 3 -> 4. Single node and empty lists return immediately.",
        "complexity": ("O(n log n)", "O(log n)"),
        "edges": [
            "Empty or one node.",
            "Already sorted or reverse sorted.",
            "Duplicate values; <= keeps them stable.",
            "Even vs odd length splits (fast starts at head.next).",
        ],
        "mistakes": [
            "Forgetting to null slow.next, so the left half still reaches the right and recursion never bottoms out.",
            "Using the second-middle split (both pointers at head with while fast and fast.next) which unbalances even lists.",
            "Merging by creating new nodes instead of relinking, which blows the space budget.",
        ],
        "takeaway": "List sort is merge sort: balanced split, recurse, dummy-merge; cut the middle link.",
        "alternatives": "Bottom-up merge sort with a dummy and increasing run width is O(n log n) time and O(1) extra memory besides a few pointers. Quicksort is a poor fit without tail pointers and random access.",
    },
    117: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or not head.next or k == 0:
            return head
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1
        k %= length
        if k == 0:
            return head
        tail.next = head
        steps_to_new_tail = length - k
        new_tail = head
        for _ in range(steps_to_new_tail - 1):
            new_tail = new_tail.next
        new_head = new_tail.next
        new_tail.next = None
        return new_head
""",
        "plain": "Rotate a list right by k places: the last k nodes move to the front, in the same order. k may be larger than the length. Empty, single-node, and k=0 lists stay the same.",
        "pattern": "Measure length, reduce k modulo n, close the list into a ring, then break the ring after n-k nodes so the new head is the old (n-k+1)th node. Closing then breaking avoids a second full scan to find the tail later.",
        "brute": "For each of k steps, walk to the second-to-last node, move the tail to the front. O(k n) which is ugly when k is huge; always take k modulo n first even in a brute rotation.",
        "brute_complexity": ("O(k n)", "O(1)"),
        "optimal": "If the list has 0/1 nodes or k is 0, return head. Count n while finding the real tail. k %= n; if k is 0 return head. Set tail.next = head (ring). Walk n-k-1 steps from head to land on the new tail (the node that will sit just before the rotated prefix). new_head = new_tail.next, new_tail.next = None, return new_head.",
        "why": "Right rotate by k is the same as moving the split point n-k from the start: prefix of n-k nodes becomes the new suffix. A ring lets you treat that cut as 'open after this node' without stitching two sublists manually. k % n handles k=0 and k multiple of n, both of which must not close-and-break or you would drop a link incorrectly if you still broke.",
        "walkthrough": "1 -> 2 -> 3 -> 4 -> 5, k=12. n=5, k%=2. Ring 5->1. n-k=3, new_tail is 3, new_head is 4. Break 3.next. Result 4 -> 5 -> 1 -> 2 -> 3. For k=5 or k=0 after modulo, return the original head without forming a ring.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k is 0 or a multiple of n: no rotation.",
            "k larger than n: reduce modulo n.",
            "Two nodes, k odd: they swap roles as head/tail.",
            "Empty list.",
        ],
        "mistakes": [
            "Forgetting k %= n, then walking off the list.",
            "Closing the ring even when k % n == 0 and then breaking in the wrong place.",
            "Walking n-k steps instead of n-k-1 from head, so new_tail is actually the new head and you null the wrong link.",
            "Leaving the ring closed (tail still points at head).",
        ],
        "takeaway": "Rotate right by k: n, k%=n, make a ring, break after n-k nodes.",
    },
    118: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        less_dummy = ListNode(0)
        greater_dummy = ListNode(0)
        less = less_dummy
        greater = greater_dummy
        current = head
        while current:
            if current.val < x:
                less.next = current
                less = current
            else:
                greater.next = current
                greater = current
            current = current.next
        greater.next = None
        less.next = greater_dummy.next
        return less_dummy.next
""",
        "plain": "Stable-partition a list around a value x: every node with val < x comes before every node with val >= x, and relative order inside each group is unchanged. Nodes with val == x belong in the second group.",
        "pattern": "Two dummy lists (less-than, and greater-or-equal). One scan appends each node onto the matching tail. Join the less tail to the first greater node, and null the greater tail to avoid a cycle from old next pointers.",
        "brute": "Collect values into two arrays, then rebuild nodes. Extra memory and new objects. Relinking the original nodes with two tails is the expected O(1)-extra solution.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "less_dummy/greater_dummy with tails less/greater. For each current, attach it to less if val < x else to greater, and advance that tail. After the scan: greater.next = None (critical), less.next = greater_dummy.next, return less_dummy.next. If nothing was less than x, less_dummy.next is None until you join, and the result is just the greater chain. If nothing was >= x, you join None and the less chain is the full result.",
        "why": "Stability is automatic if you append in encounter order onto two queues. The two-dummy pattern avoids a special case for the first node of each bucket. greater.next = None is required because the last greater node may still point into a node that was later moved onto the less list, which would cycle or reorder. less.next overwrite is always safe because that tail should now point at the greater head rather than its old successor.",
        "walkthrough": "1 -> 4 -> 3 -> 2 -> 5 -> 2, x=3. Less collects 1,2,2. Greater collects 4,3,5. Null 5.next. Join 2 -> 4. Result 1 -> 2 -> 2 -> 4 -> 3 -> 5. Equals (3) stayed in the greater bucket, and 4 remained before 3.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "All nodes < x or all >= x.",
            "x smaller or larger than every value.",
            "Duplicates of x sit in the >= bucket.",
            "Empty list returns None.",
            "Single node: ends up on one dummy list; joining still works.",
        ],
        "mistakes": [
            "Forgetting greater.next = None, creating a cycle.",
            "Using <= for the less bucket, which pulls equals to the front against the usual spec.",
            "Returning greater_dummy.next when the less list is nonempty, dropping the small prefix.",
        ],
        "takeaway": "Stable list partition is two dummy chains plus a mandatory null on the greater tail.",
    },
    119: {
        "imports": "from typing import Optional",
        "helpers": "",
        "code": """class _DLNode:
    def __init__(self, val: int = 0):
        self.val = val
        self.prev: Optional["_DLNode"] = None
        self.next: Optional["_DLNode"] = None


class MyLinkedList:
    def __init__(self):
        self.size = 0
        self.head = _DLNode()
        self.tail = _DLNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, index: int) -> int:
        if index < 0 or index >= self.size:
            return -1
        return self._node_at(index).val

    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val: int) -> None:
        self.addAtIndex(self.size, val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return
        successor = self.tail if index == self.size else self._node_at(index)
        predecessor = successor.prev
        node = _DLNode(val)
        node.prev = predecessor
        node.next = successor
        predecessor.next = node
        successor.prev = node
        self.size += 1

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        node = self._node_at(index)
        node.prev.next = node.next
        node.next.prev = node.prev
        self.size -= 1

    def _node_at(self, index: int) -> _DLNode:
        if index < self.size // 2:
            node = self.head.next
            for _ in range(index):
                node = node.next
            return node
        node = self.tail.prev
        for _ in range(self.size - 1 - index):
            node = node.prev
        return node
""",
        "plain": "Implement a 0-indexed linked list with get, addAtHead, addAtTail, addAtIndex, and deleteAtIndex. get returns the value at index or -1 if the index is out of range. addAtIndex inserts before the current indexth node, or appends when index equals the length, and no-ops when index is past the length. deleteAtIndex no-ops on an invalid index.",
        "pattern": "Doubly linked list with sentinel head and tail plus an explicit size. Sentinels make empty-list insert and delete-at-ends the same pointer rewiring as the middle. Walk from the nearer end when locating an index. Size is the source of truth for bounds checks.",
        "brute": "Back the structure with a Python list: get, insert, and pop are straightforward but insert/delete at head are O(n). That misses the point of the exercise, which is to practice pointer updates and invalid-index handling.",
        "brute_complexity": ("O(n) per mutating index op", "O(n)"),
        "optimal": "Dummy head <-> dummy tail, size 0. _node_at(i) walks from head.next if i is in the front half, else from tail.prev. get: bounds [0, size), return val. addAtIndex: reject index < 0 or index > size; successor is tail when index == size else the current indexth node; splice a new node between successor.prev and successor; size += 1. deleteAtIndex: reject index < 0 or index >= size; unlink that node via its neighbors; size -= 1. addAtHead/Tail delegate to addAtIndex(0) and addAtIndex(size).",
        "why": "Sentinels guarantee every real node has both neighbors, so splice/unlink is four assignments with no None branches. Storing size avoids counting on every call and makes 'append when index == length' a cheap comparison. Walking from the closer end is optional micro-optimization; correctness only needs a consistent 0-based walk. Invalid indices must not mutate size or pointers.",
        "walkthrough": "Start empty. addAtHead(7): sentinels sandwich 7, size=1. addAtTail(9): 7 <-> 9, size=2. addAtIndex(1, 8): insert before 9, list 7 <-> 8 <-> 9. get(1) is 8. deleteAtIndex(0) unlinks 7, list 8 <-> 9. get(0) is 8. addAtIndex(3, 1) is a no-op (index > size). deleteAtIndex(2) is a no-op. get(-1) and get(2) return -1.",
        "complexity": ("O(n) per index walk, O(1) splice", "O(n)"),
        "edges": [
            "get/delete on an empty list: -1 / no-op.",
            "addAtIndex(0, val) on empty: becomes the sole node.",
            "addAtIndex(size, val): append (including size 0).",
            "addAtIndex(size+1, val) and negative index: no-op.",
            "deleteAtIndex(size-1): remove tail without touching sentinels incorrectly.",
            "deleteAtIndex(0): remove head; sentinels still linked through the new first node or to each other.",
        ],
        "mistakes": [
            "Using size as a walk bound but forgetting to update it, so later get hits a sentinel or None.",
            "Treating index == size as invalid for add (it must append).",
            "Deleting by walking size steps onto the tail sentinel.",
            "Singly linked deleteAtIndex without a predecessor pointer, which cannot unlink the target.",
            "Returning the sentinel's dummy val (0) on a bad get instead of -1.",
        ],
        "takeaway": "A designed list is sentinels + size + strict index checks; splice between predecessor and successor.",
        "alternatives": "Singly linked with a dummy head is enough if you always stop on the predecessor. Tail pointer makes addAtTail O(1) but deleteAtTail is still O(n) without a prev link.",
    },
    120: {
        "imports": "from typing import Optional",
        "helpers": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
""",
        "code": """class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        current = head
        while current:
            if current.next and current.val == current.next.val:
                duplicate_val = current.val
                while current and current.val == duplicate_val:
                    current = current.next
                prev.next = current
            else:
                prev = current
                current = current.next
        return dummy.next
""",
        "plain": "The list is sorted. Delete every value that appears more than once, so only values that occurred exactly once remain. If a value is duplicated, none of its nodes stay — unlike the easier 'keep one copy' variant. Return the new head.",
        "pattern": "Dummy predecessor plus a scan that, on seeing a duplicate run, advances past the entire run and hooks prev.next to the first node after it. prev only moves onto a node that has been proven unique (its next is different or None). Sorted order guarantees duplicates are adjacent.",
        "brute": "Count frequencies in a map, then build a new list of values whose count is 1. Extra memory and new nodes. Because the list is sorted you never need a map: adjacency is enough.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "dummy.next = head, prev = dummy, current = head. While current: if current.next exists and shares current.val, remember duplicate_val and walk current until it is None or a different val, then prev.next = current (do not move prev; the new current might itself start another duplicate run). Else the node is unique: prev = current, current = current.next. Return dummy.next. Dummy covers deleting a duplicate prefix, including the original head.",
        "why": "In a sorted list a duplicate group is a maximal consecutive equal run. Skipping the whole run implements 'keep zero copies.' prev must remain the last confirmed-unique node (or dummy) so several consecutive duplicate groups can be dropped in a row. Moving prev onto a duplicate, then unlinking, would leave one copy — that is the other problem (LC 83).",
        "walkthrough": "1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 5. Unique 1, prev=1; unique 2, prev=2; 3==3, skip all 3s, prev.next=4; 4==4, skip all 4s, prev.next=5; unique 5. Result 1 -> 2 -> 5. All-duplicates 7 -> 7 -> 7: prev stays dummy, current becomes None, dummy.next is None. Prefix duplicates 1 -> 1 -> 2: dummy.next becomes 2.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list.",
            "No duplicates: the list is unchanged; prev walks every node.",
            "Entire list is one duplicate value: return None.",
            "Duplicates at head, middle, and tail, including adjacent groups like 1,1,2,2.",
            "A unique node sitting between two duplicate groups.",
        ],
        "mistakes": [
            "Leaving one node from a duplicate group (solving 'sorted list I' by accident).",
            "Advancing prev after skipping a run, which can park prev on a node that is the start of the next duplicate group.",
            "Omitting dummy, then struggling when the head's value is duplicated.",
            "Comparing only current.val == current.next.val once and deleting a single node, which fails for triples (1,1,1).",
        ],
        "takeaway": "Sorted-list unique-only: dummy predecessor, skip entire equal runs, and do not advance prev onto a run.",
    },
}
