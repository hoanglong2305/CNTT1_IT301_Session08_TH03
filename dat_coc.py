"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách là danh sách liên kết đơn có head (khách đặt sớm nhất), tail (khách cuối). Mỗi node giữ mã khách "KH" + 3 chữ số.
Vị trí người dùng nhập đếm từ 1; chỉ số trong lớp đếm từ 0. Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        new_node = Node(value)
        if self.head is None:
            # Danh sách rỗng: node mới vừa là head vừa là tail
            self.head = new_node
            self.tail = new_node
        else:
            # Nối sau tail hiện tại và cập nhật tail
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Giá trị của node thứ index (đếm từ 0); ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        step = 0
        while current is not None and step < index:
            current = current.next
            step += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        return current.value

    def insert_at(self, index, value):
        """Chèn value để nó đứng ở chỉ số index (0 là trước head, count() là sau tail); ngoài 0..count() báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            # Chèn vào đầu danh sách
            new_node = Node(value, self.head)
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        # Duyệt tới node đứng ngay trước vị trí chèn (chỉ số index - 1)
        prev_node = self.head
        step = 0
        while prev_node is not None and step < index - 1:
            prev_node = prev_node.next
            step += 1
        if prev_node is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value, prev_node.next)
        prev_node.next = new_node
        if new_node.next is None:
            # Chèn ở cuối nên cập nhật tail
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node ở chỉ số index, trả về giá trị; ngoài 0..count()-1 báo IndexError("Chỉ số ngoài phạm vi")."""
        if index < 0 or self.head is None:
            raise IndexError("Chỉ số ngoài phạm vi")
        if index == 0:
            # Xóa node đầu danh sách
            removed_value = self.head.value
            self.head = self.head.next
            if self.head is None:
                # Danh sách trở nên rỗng nên xóa luôn tail
                self.tail = None
            return removed_value

        # Duyệt tới node đứng ngay trước node cần xóa (chỉ số index - 1)
        prev_node = self.head
        step = 0
        while prev_node is not None and step < index - 1:
            prev_node = prev_node.next
            step += 1
        if prev_node is None or prev_node.next is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        target_node = prev_node.next
        prev_node.next = target_node.next
        if target_node is self.tail:
            # Xóa node cuối nên lùi tail về prev_node
            self.tail = prev_node
        return target_node.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Mã khách viết hoa, bỏ khoảng trắng; sai dạng báo ValueError("Mã khách phải có dạng KH và 3 chữ số"),
    đã có báo ValueError("Khách <mã> đã có trong danh sách")."""
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("KH") or not (code[2:].isascii() and code[2:].isdigit()):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    # Kiểm tra trùng mã trong danh sách hiện tại
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Vị trí (số nguyên 1..largest). Không phải số nguyên: ValueError("Vị trí phải là số nguyên");
    ngoài khoảng: ValueError("Vị trí phải từ 1 đến <largest>")."""
    try:
        position = int(text.strip())
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return position


def deposit(customers, text):
    """Khách đặt cọc: thêm vào cuối; trả về (mã, vị trí)."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí 1..count()+1; trả về (mã, vị trí). Kiểm tra mã trước, vị trí sau."""
    code = check_code(customers, text)
    position = parse_position(position_text, customers.count() + 1)
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất ở vị trí 1..count(); trả về (mã, vị trí). Danh sách rỗng báo ValueError("Danh sách đặt cọc đang trống")."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, total)
    removed_code = customers.remove_at(position - 1)
    return removed_code, position


def page(customers, start_text):
    """Tối đa PAGE_SIZE khách từ vị trí start (1..count()): list các cặp (vị trí, mã)."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    start = parse_position(start_text, total)

    # Duyệt đến node bắt đầu (chỉ số start - 1) rồi lấy tối đa PAGE_SIZE khách
    current = customers.head
    step = 0
    while current is not None and step < start - 1:
        current = current.next
        step += 1

    items = []
    position = start
    while current is not None and len(items) < PAGE_SIZE:
        items.append((position, current.value))
        current = current.next
        position += 1
    return items
