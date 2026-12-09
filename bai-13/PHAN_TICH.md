# Phân tích và thiết kế: nút "Nghe lại bài cách đây k lượt"

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_from_end_v1(head, k)` | `head: Node \| None`, `k: int` | `str`: `value` của node thứ `k` tính từ cuối (VD: `k = 2` -> `"ZM002 - Mưa đêm"`; `k = n` -> node đầu) | **Bẫy 1** (`k > n`): `None`<br>**Bẫy 2** (`k <= 0`): `None`<br>**Bẫy 3** (`head is None`): `None` với mọi `k`; danh sách 1 node với `k = 1` trả về node đó, `k = 2` trả về `None`<br>**Bẫy 4**: không sửa bất kỳ liên kết nào của nhật ký |
| `kth_from_end_v2(head, k)` | `head: Node \| None`, `k: int` | `str`: `value` của node thứ `k` tính từ cuối (cho kết quả giống hệt `kth_from_end_v1`) | Giống hệt `kth_from_end_v1`: trả về `None` khi `head is None`, `k <= 0`, hoặc `k > n`; giữ nguyên nhật ký |
| `replay_message(head, k)` | `head: Node \| None`, `k: int` | `str`: `"Bài cách đây <k> lượt nghe: <MÃ> - <TÊN>"` | **Bẫy 3** (`head is None`, ưu tiên kiểm tra trước kể cả khi `k <= 0`): `"Nhật ký nghe đang trống."`<br>**Bẫy 2** (`k <= 0` khi nhật ký không trống): `"Số lượt phải từ 1 trở lên."`<br>**Bẫy 1** (`k > n`): `"Không có bài cách đây <k> lượt nghe."` |

## 2. Giải pháp 1: Đếm độ dài rồi đi tiếp (2 lượt duyệt)

**Ý tưởng:**
Duyệt qua toàn bộ nhật ký một lần từ `head` đến `None` để đếm tổng số lượt nghe `length`. Nếu `k` lớn hơn `length` thì trả về `None`. Ngược lại, node thứ `k` tính từ cuối chính là node cách `head` đúng `length - k` bước, nên ta duyệt lại từ `head` đúng `length - k` bước rồi trả về `value` của node đó.

**Hình minh họa** (ví dụ 5 lượt nghe, `k = 2`):

```text
Nhật ký:
  [0]ZM001 -> [1]ZM002 -> [2]ZM003 -> [3]ZM002 -> [4]ZM004 -> None

Lượt 1 (đếm độ dài):
  current đi từ [0] đến None  ==>  length = 5

Tính số bước từ đầu:
  steps = length - k = 5 - 2 = 3

Lượt 2 (đi 3 bước từ head):
  head -> bước 1 ([1]ZM002) -> bước 2 ([2]ZM003) -> bước 3 ([3]ZM002)
                                                              ^
                                                   Trả về "ZM002 - Mưa đêm"
```

**Mã giả:**

```text
HÀM kth_from_end_v1(head, k):
    NẾU head == None HOẶC k <= 0:
        TRẢ VỀ None

    // Lượt 1: đếm độ dài danh sách
    length <- 0
    current <- head
    TRONG KHI current != None:
        length <- length + 1
        current <- current.next

    NẾU k > length:
        TRẢ VỀ None

    // Lượt 2: đi đúng (length - k) bước từ head
    steps <- length - k
    current <- head
    LẶP steps LẦN:
        current <- current.next

    TRẢ VỀ current.value
```

## 3. Giải pháp 2: Hai con trỏ cách nhau k bước (1 lượt duyệt)

**Ý tưởng:**
Dùng hai con trỏ `fast` và `slow` cùng xuất phát từ `head`. Cho `fast` đi trước đúng `k` bước (nếu chưa đi đủ `k` bước mà `fast` đã là `None` thì `k` vượt quá độ dài nhật ký, trả về `None`). Sau đó cho cả `fast` và `slow` cùng tiến mỗi lần 1 bước cho đến khi `fast` chạm `None`; vì luôn duy trì khoảng cách đúng `k` bước nên lúc này `slow` đứng chính xác tại node thứ `k` tính từ cuối.

**Hình minh họa** (ví dụ 5 lượt nghe, `k = 2`):

```text
Khởi tạo:
  slow, fast
     |
   ZM001 -> ZM002 -> ZM003 -> ZM002 -> ZM004 -> None

Sau khi cho fast đi trước k = 2 bước:
   slow              fast
     |                 |
   ZM001 -> ZM002 -> ZM003 -> ZM002 -> ZM004 -> None

Tiến đồng thời fast và slow cho đến khi fast == None (3 bước):
                               slow              fast
                                 |                 |
   ZM001 -> ZM002 -> ZM003 -> ZM002 -> ZM004 -> None
                                 ^
                      Trả về "ZM002 - Mưa đêm"
```

**Mã giả:**

```text
HÀM kth_from_end_v2(head, k):
    NẾU head == None HOẶC k <= 0:
        TRẢ VỀ None

    fast <- head
    slow <- head

    // Đưa fast đi trước k bước
    LẶP k LẦN:
        NẾU fast == None:
            TRẢ VỀ None
        fast <- fast.next

    // Tiến đồng thời cả hai cho đến khi fast chạm None
    TRONG KHI fast != None:
        fast <- fast.next
        slow <- slow.next

    TRẢ VỀ slow.value
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 (Đếm độ dài) | Giải pháp 2 (Hai con trỏ `fast`/`slow`) |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ dùng thêm (Big-O) | O(1) | O(1) |
| Số lượt duyệt qua nhật ký | 2 lượt (tối đa `2n - k` bước di chuyển con trỏ) | 1 lượt (tối đa `n` bước cho `fast`, `n - k` bước cho `slow`, chỉ đi qua danh sách một lần) |
| Dễ đọc, dễ bảo trì | Rất trực quan, dễ hiểu ngay lập tức | Gọn gàng, quen thuộc với kỹ thuật two pointers; cần chú ý tránh lệch 1 bước ở điều kiện dừng |
| Phù hợp với bối cảnh | Đáp ứng đủ ràng buộc bộ nhớ O(1) nhưng phải đọc lại nhật ký từ đầu lần thứ hai | Rất phù hợp cho nhật ký nghe dài hàng nghìn lượt và dữ liệu kiểu luồng (stream) chỉ muốn duyệt một lượt duy nhất |

**Giải pháp được chọn cho `replay_message` và lý do:**
Chọn **Giải pháp 2 (`kth_from_end_v2` — hai con trỏ `fast`/`slow`)**. Dựa trên bảng so sánh, cả hai giải pháp đều đạt độ phức tạp thời gian O(n) và bộ nhớ dùng thêm O(1) (không sao chép nhật ký ra cấu trúc phụ), nhưng Giải pháp 2 chỉ cần **1 lượt duyệt** qua danh sách thay vì 2 lượt như Giải pháp 1. Trong bối cảnh ứng dụng nghe nhạc có nhật ký dài hàng nghìn lượt và chỉ có con trỏ `head`, việc tìm ra bài cách đây `k` lượt ngay trong một lần duyệt (và dừng sớm ngay khi phát hiện `k > n` ở vòng lặp đầu) hiệu quả hơn về truy cập bộ nhớ và phù hợp hơn với bài toán thực tế.

## 5. Chạy tay

Ký hiệu ngắn các node trong nhật ký ở mục 1 để dễ theo dõi:
- `N1 = "ZM001 - Bình minh trên phố"`
- `N2 = "ZM002 - Mưa đêm"` (lượt 2)
- `N3 = "ZM003 - Đường về nhà"`
- `N4 = "ZM002 - Mưa đêm"` (lượt 4)
- `N5 = "ZM004 - Phố cũ"`

Danh sách: `N1 -> N2 -> N3 -> N4 -> N5 -> None`.

### Giải pháp 1, k = 2

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `head = N1`, `k = 2` (hợp lệ); `length = 0`, `current = N1` |
| Lượt 1 - bước 1 | `length = 1`, `current = N2` |
| Lượt 1 - bước 2 | `length = 2`, `current = N3` |
| Lượt 1 - bước 3 | `length = 3`, `current = N4` |
| Lượt 1 - bước 4 | `length = 4`, `current = N5` |
| Lượt 1 - bước 5 | `length = 5`, `current = None` (kết thúc lượt 1) |
| Kiểm tra & tính bước | `k <= length` (`2 <= 5`); `steps = 5 - 2 = 3`; `current = N1` |
| Lượt 2 - bước 1 | `current = N2` |
| Lượt 2 - bước 2 | `current = N3` |
| Lượt 2 - bước 3 | `current = N4` (đủ 3 bước) |
| Kết thúc | Trả về `current.value = "ZM002 - Mưa đêm"` |

### Giải pháp 1, k = 6

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `head = N1`, `k = 6` (hợp lệ); `length = 0`, `current = N1` |
| Lượt 1 - bước 1 | `length = 1`, `current = N2` |
| Lượt 1 - bước 2 | `length = 2`, `current = N3` |
| Lượt 1 - bước 3 | `length = 3`, `current = N4` |
| Lượt 1 - bước 4 | `length = 4`, `current = N5` |
| Lượt 1 - bước 5 | `length = 5`, `current = None` (kết thúc lượt 1) |
| Kiểm tra `k > length` | `6 > 5` là Đúng -> trả về `None` |

### Giải pháp 2, k = 2

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `head = N1`, `k = 2`; `fast = N1`, `slow = N1` |
| Đưa `fast` đi trước - bước 1 | `fast != None` -> `fast = N2`, `slow = N1` |
| Đưa `fast` đi trước - bước 2 | `fast != None` -> `fast = N3`, `slow = N1` (xong vòng lặp `k = 2`) |
| Tiến đồng thời - bước 1 | `fast != None` -> `fast = N4`, `slow = N2` |
| Tiến đồng thời - bước 2 | `fast != None` -> `fast = N5`, `slow = N3` |
| Tiến đồng thời - bước 3 | `fast != None` -> `fast = None`, `slow = N4` |
| Kiểm tra dừng | `fast == None` -> dừng vòng lặp, trả về `slow.value = "ZM002 - Mưa đêm"` |

### Giải pháp 2, k = 6

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo | `head = N1`, `k = 6`; `fast = N1`, `slow = N1` |
| Đưa `fast` đi trước - bước 1 | `fast = N1 != None` -> `fast = N2` |
| Đưa `fast` đi trước - bước 2 | `fast = N2 != None` -> `fast = N3` |
| Đưa `fast` đi trước - bước 3 | `fast = N3 != None` -> `fast = N4` |
| Đưa `fast` đi trước - bước 4 | `fast = N4 != None` -> `fast = N5` |
| Đưa `fast` đi trước - bước 5 | `fast = N5 != None` -> `fast = None` |
| Đưa `fast` đi trước - bước 6 | `fast == None` -> dừng sớm và trả về `None` |
