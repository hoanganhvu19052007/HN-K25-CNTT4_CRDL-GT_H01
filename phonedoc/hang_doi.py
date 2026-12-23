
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
        """Thêm value vào cuối hàng trong O(1)."""
        new_value = Node(value)

        if self.is_empty():
            self.head = new_value
            self.tail = new_value
        else:
            self.tail.next = new_value
            self.tail = new_value

        self._size += 1

    def dequeue(self):
        """Lấy phần tử đầu hàng trong O(1)."""
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next

        if self.head is None:
            self.tail = None

        self._size -= 1
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        return self._size

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value."""
        current = self.head
        previous = None

        # Tìm node đầu tiên có giá trị cần xóa
        while current is not None:
            if current.value == value:

                # Trường hợp 1: Xóa node đầu hàng
                if previous is None:
                    self.head = current.next

                # Trường hợp 2: Xóa node ở giữa hoặc cuối
                else:
                    previous.next = current.next

                # Nếu xóa node cuối thì cập nhật tail
                if current == self.tail:
                    self.tail = previous

                # Giảm số lượng phần tử
                self._size -= 1

                return True

            previous = current
            current = current.next

        # Không tìm thấy value
        return False
