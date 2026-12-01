class _Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    """Односвязный список."""

    def __init__(self):
        self._head = None
        self._size = 0

    def __len__(self):
        return self._size

    def push_front(self, value):
        self._head = _Node(value, self._head)
        self._size += 1

    def push_back(self, value):
        node = _Node(value)
        if self._head is None:
            self._head = node
        else:
            cur = self._head
            while cur.next:
                cur = cur.next
            cur.next = node
        self._size += 1

    def pop_front(self):
        if self._head is None:
            raise IndexError("list is empty")
        value = self._head.value
        self._head = self._head.next
        self._size -= 1
        return value

    def find(self, value):
        cur = self._head
        while cur:
            if cur.value == value:
                return True
            cur = cur.next
        return False

    def remove(self, value):
        """Удаляет первое вхождение. Возвращает True, если удалили."""
        prev, cur = None, self._head
        while cur:
            if cur.value == value:
                if prev is None:
                    self._head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def __iter__(self):
        cur = self._head
        while cur:
            yield cur.value
            cur = cur.next
