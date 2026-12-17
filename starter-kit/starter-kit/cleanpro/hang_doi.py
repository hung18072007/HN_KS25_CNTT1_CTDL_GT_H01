class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:


    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        return self.head is None

    def peek(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self._size += 1

    def dequeue(self):
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        value = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return value

    def size(self):
        return self._size

    def roi_hang(self, value):
        if self.head is None:
            return False

        # Trường hợp đơn giặt cần rời nằm ở đầu hàng
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:  # Nếu đó là đơn duy nhất trong hàng
                self.tail = None
            self._size -= 1
            return True

        # Trường hợp đơn giặt nằm ở giữa hoặc cuối hàng
        prev = self.head
        current = self.head.next
        while current is not None:
            if current.value == value:
                prev.next = current.next
                if current is self.tail:  # Nếu là đơn cuối hàng thì cập nhật tail
                    self.tail = prev
                self._size -= 1
                return True
            prev = current
            current = current.next

        return False
    
    
    

