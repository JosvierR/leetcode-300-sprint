"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

from typing import Optional

class _DLNode:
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
