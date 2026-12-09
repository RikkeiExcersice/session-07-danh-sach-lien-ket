"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    @staticmethod
    def _normalize_code(code):
        """Xóa khoảng trắng hai đầu và chuyển mã bài thành chữ hoa."""
        return code.strip().upper()

    @staticmethod
    def _extract_code(song_value):
        """Tách phần mã bài từ chuỗi 'MÃ_BÀI - TÊN_BÀI'."""
        return song_value.split(" - ", 1)[0]

    def _find_node(self, normalized_code):
        """Tìm và trả về node có mã bài khớp normalized_code, hoặc None nếu không có."""
        current_node = self.head
        while current_node is not None:
            if self._extract_code(current_node.value) == normalized_code:
                return current_node
            current_node = current_node.next
        return None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        normalized_code = self._normalize_code(code)
        normalized_title = title.strip()

        if self._find_node(normalized_code) is not None:
            return f"Bài {normalized_code} đã có trong danh sách phát."

        song_value = f"{normalized_code} - {normalized_title}"
        new_node = Node(song_value)

        if self.head is None:
            # Danh sách đang trống: node mới vừa là đầu vừa là cuối
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới vào sau tail rồi dời tail sang node mới
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_value}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        normalized_after = self._normalize_code(after_code)
        normalized_code = self._normalize_code(code)
        normalized_title = title.strip()

        # Kiểm tra trùng mã trước khi tìm bài mốc (Bẫy 1)
        if self._find_node(normalized_code) is not None:
            return f"Bài {normalized_code} đã có trong danh sách phát."

        anchor_node = self._find_node(normalized_after)
        if anchor_node is None:
            return f"Không tìm thấy bài {normalized_after} để chèn sau."

        song_value = f"{normalized_code} - {normalized_title}"
        new_node = Node(song_value)

        # Gán liên kết của node mới trước để không làm rơi phần sau danh sách
        new_node.next = anchor_node.next
        # Sau đó mới nối node mốc sang node mới
        anchor_node.next = new_node

        # Nếu chèn sau bài cuối thì dời tail sang node mới (Bẫy 3)
        if anchor_node is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {song_value} (sau {normalized_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        normalized_code = self._normalize_code(code)

        if self.head is None:
            return f"Không tìm thấy bài {normalized_code} trong danh sách phát."

        if self._extract_code(self.head.value) == normalized_code:
            return f"Bài {normalized_code} đã ở đầu danh sách phát."

        prev_node = self.head
        current_node = self.head.next
        while current_node is not None and self._extract_code(current_node.value) != normalized_code:
            prev_node = current_node
            current_node = current_node.next

        if current_node is None:
            return f"Không tìm thấy bài {normalized_code} trong danh sách phát."

        # Gỡ current_node khỏi vị trí hiện tại bằng cách nối prev_node sang node sau current_node
        prev_node.next = current_node.next

        # Nếu gỡ bài cuối thì lùi tail về prev_node (lúc này prev_node.next đã là None) (Bẫy 4)
        if current_node is self.tail:
            self.tail = prev_node

        # Nối chính current_node vào đầu danh sách và cập nhật head
        current_node.next = self.head
        self.head = current_node

        return f"Đã đưa lên đầu: {current_node.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        current_node = self.head
        index = 1
        while current_node is not None:
            lines.append(f"{index}. {current_node.value}")
            current_node = current_node.next
            index += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
