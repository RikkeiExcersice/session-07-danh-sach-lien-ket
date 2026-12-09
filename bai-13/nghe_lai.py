"""Nghe lại bài cách đây k lượt: nhật ký nghe là danh sách liên kết đơn, chỉ có node đầu (bài nghe sớm nhất)."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_log(values):
    """Có sẵn: tạo nhật ký nghe từ một list chuỗi, trả về node đầu (None nếu list rỗng)."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def kth_from_end_v1(head, k):
    """
    Giải pháp 1 (đếm độ dài - 2 lượt duyệt):
    Duyệt lượt 1 từ head để đếm tổng số node length. Nếu k hợp lệ (1 <= k <= length),
    duyệt lượt 2 đi đúng (length - k) bước từ head để tới node thứ k tính từ cuối.
    """
    if head is None or k <= 0:
        return None

    # Lượt 1: đếm tổng số lượt nghe trong nhật ký
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next

    if k > length:
        return None

    # Lượt 2: đi từ đầu tới vị trí (length - k)
    steps = length - k
    current = head
    for _ in range(steps):
        current = current.next
    return current.value


def kth_from_end_v2(head, k):
    """
    Giải pháp 2 (hai con trỏ fast/slow - 1 lượt duyệt):
    Cho con trỏ fast đi trước slow đúng k bước. Sau đó di chuyển đồng thời cả hai
    mỗi lần 1 bước cho đến khi fast chạm None; lúc đó slow dừng đúng tại node thứ k từ cuối.
    """
    if head is None or k <= 0:
        return None

    fast = head
    slow = head

    # Đưa fast đi trước k bước; nếu chạm None sớm hơn thì k lớn hơn độ dài nhật ký
    for _ in range(k):
        if fast is None:
            return None
        fast = fast.next

    # Giữ khoảng cách k bước giữa fast và slow cho đến khi fast tới cuối danh sách
    while fast is not None:
        fast = fast.next
        slow = slow.next

    return slow.value


def replay_message(head, k):
    """
    Trả về thông báo cho nút "Nghe lại" (xem đề, mục 2.2).
    Dùng giải pháp 2 (kth_from_end_v2 - hai con trỏ, 1 lượt duyệt, O(1) bộ nhớ).
    """
    if head is None:
        return "Nhật ký nghe đang trống."

    if k <= 0:
        return "Số lượt phải từ 1 trở lên."

    song = kth_from_end_v2(head, k)
    if song is None:
        return f"Không có bài cách đây {k} lượt nghe."

    return f"Bài cách đây {k} lượt nghe: {song}"


if __name__ == "__main__":
    log = build_log([
        "ZM001 - Bình minh trên phố",
        "ZM002 - Mưa đêm",
        "ZM003 - Đường về nhà",
        "ZM002 - Mưa đêm",
        "ZM004 - Phố cũ",
    ])
    for k in [1, 2, 5, 6, 0]:
        print(replay_message(log, k))
    print(replay_message(None, 1))
    print("Giải pháp 1:", kth_from_end_v1(log, 3), "| Giải pháp 2:", kth_from_end_v2(log, 3))
