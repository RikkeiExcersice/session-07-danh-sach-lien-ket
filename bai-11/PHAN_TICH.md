# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

Mọi mã bài đầu vào đều được chuẩn hóa bằng cách xóa khoảng trắng hai đầu và chuyển thành chữ hoa (`code.strip().upper()`); tên bài được xóa khoảng trắng hai đầu (`title.strip()`).

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code: str`, `title: str` | `str`: `"Đã thêm: <MÃ> - <TÊN>"` (thêm vào cuối danh sách, tăng `size`, cập nhật `head`/`tail`) | Mã bài đã tồn tại trong danh sách: `"Bài <MÃ> đã có trong danh sách phát."` (không thêm, giữ nguyên danh sách) |
| `insert_after(after_code, code, title)` | `after_code: str`, `code: str`, `title: str` | `str`: `"Đã chèn: <MÃ> - <TÊN> (sau <MÃ_MỐC>)"` (chèn ngay sau bài mốc, tăng `size`, cập nhật `tail` nếu bài mốc là bài cuối) | **Bẫy 1** (mã `code` đã có, kiểm tra trước khi tìm bài mốc): `"Bài <MÃ> đã có trong danh sách phát."`<br>**Bẫy 2** (không có `after_code` hoặc danh sách trống): `"Không tìm thấy bài <MÃ_MỐC> để chèn sau."`<br>**Bẫy 3** (`after_code` là bài cuối): vẫn trả về chuỗi thành công nhưng phải dời `tail` sang node mới |
| `move_to_top(code)` | `code: str` | `str`: `"Đã đưa lên đầu: <MÃ> - <TÊN>"` (gỡ chính node đó và nối lên đầu, `size` không đổi, lùi `tail` nếu là bài cuối) | **Bẫy 4** (bài ở cuối): vẫn trả về chuỗi thành công, nhưng phải cập nhật `tail = prev_node` với `tail.next = None`<br>**Bẫy 5a** (bài đang ở đầu danh sách, kể cả khi `size == 1`): `"Bài <MÃ> đã ở đầu danh sách phát."`<br>**Bẫy 5b** (không tìm thấy hoặc danh sách trống): `"Không tìm thấy bài <MÃ> trong danh sách phát."` |
| `to_lines()` | Không có tham số | `list[str]`: danh sách các dòng đánh số từ 1 (`["1. <MÃ> - <TÊN>", ...]`) | Danh sách trống (`head is None`): `["Danh sách phát đang trống."]` |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Khi đã tìm thấy node mốc `anchor` và tạo `new_node`, cần gán **đúng thứ tự** hai liên kết:
1. Gán liên kết của node mới trước: `new_node.next = anchor.next`
2. Sau đó mới gán liên kết của node mốc: `anchor.next = new_node`
3. Nếu `anchor is self.tail`, cập nhật `self.tail = new_node`.

**Trường hợp gán ĐÚNG thứ tự** (chèn `ZM004` sau `ZM001`):

```text
Ban đầu:
  anchor
    |
  ZM001  --->  ZM002  --->  ZM003  --->  None

Bước 1: new_node.next = anchor.next
  anchor
    |
  ZM001  --->  ZM002  --->  ZM003  --->  None
                 ^
                 |
               ZM004 (new_node)

Bước 2: anchor.next = new_node
  ZM001  --->  ZM004  --->  ZM002  --->  ZM003  --->  None
```

**Chuyện gì xảy ra nếu gán NGƯỢC thứ tự** (`anchor.next = new_node` trước, rồi `new_node.next = anchor.next`):

```text
Bước 1 (SAI): anchor.next = new_node
  ZM001  --->  ZM004            ZM002  --->  ZM003  --->  None
                                (Bị mất liên kết trỏ tới, rơi mất phần sau!)

Bước 2 (SAI): new_node.next = anchor.next
  Vì lúc này anchor.next chính là new_node (ZM004),
  nên ZM004.next tự trỏ về chính nó tạo thành vòng lặp vô hạn!

  ZM001  --->  ZM004 --+
                 ^     |
                 +-----+
```

Kết quả là toàn bộ phần sau danh sách (`ZM002 -> ZM003`) bị rơi mất và danh sách bị vòng lặp vô hạn tại `ZM004`.

### move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)

Trong danh sách liên kết đơn không có con trỏ `prev` ngược về trước, để gỡ một node `current` khỏi vị trí hiện tại, ta **bắt buộc phải giữ node đứng ngay trước nó** (`prev_node`) trong quá trình duyệt sao cho luôn có `prev_node.next == current`.

**Trường hợp 1 — Bài cần đưa lên đầu nằm ở giữa** (đưa `ZM002` lên đầu):

```text
Ban đầu:
  head
   |
  ZM001  --->  ZM002  --->  ZM003  --->  None
  (prev)      (current)     (tail)

Các liên kết cần sửa:
  (1) prev.next = current.next      # ZM001.next trỏ sang ZM003 (gỡ ZM002)
  (2) current.next = head           # ZM002.next trỏ sang ZM001
  (3) head = current                # head chuyển sang ZM002
  (tail giữ nguyên là ZM003)

Kết quả:
  head                                   tail
   |                                      |
  ZM002  --->  ZM001  --->  ZM003  --->  None
```

**Trường hợp 2 — Bài cần đưa lên đầu nằm ở cuối** (đưa `ZM003` lên đầu):

```text
Ban đầu:
  head                       tail
   |                          |
  ZM001  --->  ZM002  --->  ZM003  --->  None
               (prev)      (current)

Các liên kết cần sửa:
  (1) prev.next = current.next      # ZM002.next trỏ sang None (gỡ ZM003)
  (2) tail = prev                   # lùi tail về ZM002 (vì current == tail)
  (3) current.next = head           # ZM003.next trỏ sang ZM001
  (4) head = current                # head chuyển sang ZM003

Kết quả:
  head                       tail
   |                          |
  ZM003  --->  ZM001  --->  ZM002  --->  None
```

## 3. Mã giả

### insert_after

```text
HÀM insert_after(after_code, code, title):
    norm_after <- chuẩn hóa after_code (strip, upper)
    norm_code  <- chuẩn hóa code (strip, upper)
    norm_title <- title.strip()

    // Bẫy 1: kiểm tra trùng mã trước khi tìm bài mốc
    NẾU tìm_node(norm_code) != None:
        TRẢ VỀ "Bài " + norm_code + " đã có trong danh sách phát."

    // Bẫy 2: tìm bài mốc
    anchor <- tìm_node(norm_after)
    NẾU anchor == None:
        TRẢ VỀ "Không tìm thấy bài " + norm_after + " để chèn sau."

    // Tạo node mới và gán liên kết đúng thứ tự
    song_value <- norm_code + " - " + norm_title
    new_node <- Node(song_value)
    new_node.next <- anchor.next
    anchor.next <- new_node

    // Bẫy 3: cập nhật tail nếu chèn sau bài cuối
    NẾU anchor là self.tail:
        self.tail <- new_node

    self.size <- self.size + 1
    TRẢ VỀ "Đã chèn: " + song_value + " (sau " + norm_after + ")"
```

### move_to_top

```text
HÀM move_to_top(code):
    norm_code <- chuẩn hóa code (strip, upper)

    // Bẫy 5: danh sách trống
    NẾU self.head == None:
        TRẢ VỀ "Không tìm thấy bài " + norm_code + " trong danh sách phát."

    // Bẫy 5: bài đã ở đầu danh sách (gồm cả danh sách 1 bài)
    NẾU mã_của(self.head) == norm_code:
        TRẢ VỀ "Bài " + norm_code + " đã ở đầu danh sách phát."

    // Duyệt tìm node cần chuyển đồng thời giữ prev_node
    prev_node <- self.head
    current_node <- self.head.next
    TRONG KHI current_node != None VÀ mã_của(current_node) != norm_code:
        prev_node <- current_node
        current_node <- current_node.next

    // Không tìm thấy
    NẾU current_node == None:
        TRẢ VỀ "Không tìm thấy bài " + norm_code + " trong danh sách phát."

    // Gỡ current_node khỏi vị trí cũ
    prev_node.next <- current_node.next

    // Bẫy 4: nếu gỡ bài cuối thì lùi tail về prev_node
    NẾU current_node là self.tail:
        self.tail <- prev_node

    // Nối chính current_node lên đầu danh sách (không đổi size)
    current_node.next <- self.head
    self.head <- current_node

    TRẢ VỀ "Đã đưa lên đầu: " + current_node.value
```

## 4. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(n) tổng thể (O(1) cho bước nối cuối) | Bước nối node mới vào sau `tail` tốn O(1) nhờ có con trỏ `tail`; tuy nhiên để kiểm tra trùng mã bài trên danh sách liên kết đơn cần duyệt tối đa n node nên tổng thời gian là O(n). |
| `insert_after` | O(n) | Cần duyệt danh sách để kiểm tra trùng mã bài (tối đa n node) và tìm bài mốc `after_code` (tối đa n node). Bước chèn node sau khi đã đứng ở bài mốc chỉ sửa 2 liên kết nên tốn O(1). |
| `move_to_top` | O(n) | Cần duyệt từ `head` để tìm node có mã `code` (tối đa n node); bước gỡ và nối lên đầu chỉ sửa vài liên kết nên tốn O(1). |
| `to_lines` | O(n) | Phải duyệt qua toàn bộ n node từ `head` đến `None` để tạo danh sách các dòng hiển thị. |

Trong `move_to_top`: phần tìm tốn **O(n)** (duyệt tuyến tính từ `head`), phần gỡ và nối tốn **O(1)** (chỉ sửa 3–4 con trỏ: `prev_node.next`, `tail` nếu cần, `current_node.next`, `head`).

So với list Python:
- **Điểm giống:** Phần tìm vị trí bài theo mã ở cả hai cấu trúc đều tốn O(n).
- **Điểm khác:** Với list Python, sau khi đã tìm thấy bài ở vị trí `i`, thao tác gỡ phần tử và chèn lên đầu (hoặc chèn một bài vào giữa) phải **dời (shift) hàng loạt phần tử** trong bộ nhớ liên tiếp nên phần gỡ/chèn vẫn tốn **O(n)**. Trong khi đó, với danh sách liên kết đơn, khi đã đứng ở đúng node (và có `prev_node`), thao tác chèn hoặc gỡ và nối lên đầu chỉ cần sửa vài liên kết với chi phí **O(1)**, không phải dịch chuyển dữ liệu.
