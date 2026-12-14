
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0
        self._next_id = 1

    def enqueue(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        value = self.head.value
        self.head = self.head.next
        self._size -= 1

        if self.head is None:
            self.tail = None

        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("hàng đợi rỗng")

        return self.head.value

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size


def make_queue():
    queue = LinkedQueue()

    queue.enqueue({
        "code": "CG001",
        "phone": "0901234567"
    })

    queue.enqueue({
        "code": "CG002",
        "phone": "0912000111"
    })

    queue.enqueue({
        "code": "CG003",
        "phone": "0388765432"
    })

    queue._next_id = 4

    return queue


def waiting(queue):
    result = []
    current = queue.head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result


def valid_phone(phone):
    return (
        isinstance(phone, str)
        and len(phone) == 10
        and phone.isdigit()
        and phone.startswith("0")
    )


def add_call(queue, phone):
    if not valid_phone(phone):
        return False, "Số điện thoại không hợp lệ."

    current = queue.head

    while current is not None:
        if current.value["phone"] == phone:
            return False, "Số điện thoại đang chờ, không thể xếp thêm."

        current = current.next

    code = f"CG{queue._next_id:03d}"
    queue._next_id += 1

    call = {
        "code": code,
        "phone": phone
    }

    queue.enqueue(call)

    return True, call


def receive_call(queue):
    return queue.dequeue()


def next_call(queue):
    return queue.peek()


def count_waiting(queue):
    return queue.size()
