from typing import Self
from dataclasses import dataclass


@dataclass
class DequeNode:
    value: int | None = None
    prev: Self | None = None
    next: Self | None = None


class Deque:
    
    def __init__(self):
        self.head = DequeNode()
        self.tail = DequeNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    def isEmpty(self) -> bool:
        return self.head.next is self.tail

    def append(self, value: int) -> None:
        new_node = DequeNode(value, self.tail.prev, self.tail)
        self.tail.prev.next = new_node
        self.tail.prev = new_node

    def appendleft(self, value: int) -> None:
        new_node = DequeNode(value, self.head, self.head.next)
        self.head.next.prev = new_node
        self.head.next = new_node

    def pop(self) -> int:
        if self.isEmpty():
            return -1
        node = self.tail.prev
        node.prev.next = node.next
        node.next.prev = node.prev
        return node.value

    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        node = self.head.next
        node.next.prev = node.prev
        node.prev.next = node.next
        return node.value
