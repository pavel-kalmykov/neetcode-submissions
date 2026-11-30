class LinkedListNode:
    def __init__(self, val=None, nxt=None):
        self.val = val
        self.nxt = nxt


class LinkedList:
    def __init__(self):
        self.head = LinkedListNode()
        self.tail = self.head
        self.len = 0

    def _get_prev(self, index: int) -> LinkedListNode:
        curr = self.head
        for _ in range(index):
            curr = curr.nxt
        return curr

    def _insert_after(self, prev: LinkedListNode, val: int) -> None:
        prev.nxt = LinkedListNode(val, prev.nxt)
        self.len += 1
        if prev is self.tail:
            self.tail = prev.nxt

    def get(self, index: int) -> int:
        if index >= self.len:
            return -1
        return self._get_prev(index).nxt.val

    def insertHead(self, val: int) -> None:
        self._insert_after(self.head, val)

    def insertTail(self, val: int) -> None:
        self._insert_after(self.tail, val)

    def remove(self, index: int) -> bool:
        if index >= self.len:
            return False

        prev = self._get_prev(index)
        if prev.nxt is self.tail:
            self.tail = prev
        prev.nxt = prev.nxt.nxt
        self.len -= 1
        return True

    def getValues(self) -> List[int]:
        values = []

        curr = self.head.nxt
        while curr:
            values.append(curr.val)
            curr = curr.nxt
        return values
