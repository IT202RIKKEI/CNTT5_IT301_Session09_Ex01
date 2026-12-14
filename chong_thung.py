"""Chồng thùng hàng trên kệ kho Tiki, quản lý bằng ngăn xếp."""


class Node:
    def __init__(self, data, next=None) -> None:
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self) -> None:
        self.head = None
        self.tail = None
        self.size = 0

    # thêm Đơn mới
    def add_last(self, value):
        node = Node(value)
        current = self.head

        # TH: rỗng
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            # TH k rỗng
            self.tail.next = node
            self.tail = node
        self.size += 1

    # lấy ra ở cuối

    def remove_first(self):

        if self.head is None:
            raise IndexError("ngăn xếp rỗng")

        # th rỗng:
        if self.head is None:
            return None

        # TH danh sách có 1 phần tử
        removed_data = self.head.data
        if self.head == self.tail:
            self.head = None
            self.tail = None
        else:
            current = self.head
            self.head = current.next

        
        self.size -= 1
        return removed_data

    # kiểm tra số lượng đơn
    def check_size(self):
        return self.size

    def is_empty(self):
        return self.head is None

    # Xem phần tử trên đỉnh
    def peek(self):
        if self.head is None:
            raise IndexError("ngăn xếp rỗng")
        return self.head.data


class BoxStack:
    # Chồng thùng hàng ở một ô kệ kho Tiki: thùng đặt sau cùng nằm trên cùng, được lấy ra trước.
    # pop() lấy thùng trên cùng; peek() xem thùng trên cùng mà không lấy.
    # Chồng rỗng: pop() và peek() báo IndexError("ngăn xếp rỗng").
    def __init__(self):
        self._items = []

    def push(self, box):
        self._items.append(box)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    shelf = BoxStack()
    for box in ("TH01", "TH02", "TH03"):
        shelf.push(box)
    print("Thùng trên cùng:", shelf.peek())
    print("Lấy ra:", shelf.pop(), "| còn", shelf.size(),
          "thùng, trên cùng:", shelf.peek())
    print("Lấy tiếp:", shelf.pop(), shelf.pop(), "| rỗng:", shelf.is_empty())
    try:
        shelf.peek()
    except IndexError as error:
        print("Xem chồng rỗng:", error)
