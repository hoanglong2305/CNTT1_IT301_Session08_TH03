# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách | Chọn cách xem (`str`: `1`/`2`); nếu `2` nhập vị trí bắt đầu (`str`, số nguyên `1..n`). | `1`: `<to_text>` và `Tổng: <n> khách`.<br>`2`: tối đa 3 dòng `<vị trí>. <mã>` (trang cuối ở `n - 1` có 2 khách). | Menu phụ sai: `Lựa chọn không hợp lệ.`<br>Rỗng: `Lỗi: Danh sách đặt cọc đang trống`<br>Sai kiểu: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2. Khách đặt cọc | Mã khách (`str`, chuẩn hóa bỏ trắng + viết hoa). | `Đã nhận cọc của <mã>, vị trí <n>.` | Sai dạng (`KH` + 3 số): `Lỗi: Mã khách phải có dạng KH và 3 chữ số`<br>Trùng mã: `Lỗi: Khách <mã> đã có trong danh sách` |
| 3. Chèn khách ưu tiên | Mã khách (`str`), vị trí `1..n+1` (`str`). Kiểm tra mã trước, vị trí sau. | `Đã chèn <mã> vào vị trí <k>.` | Mã sai / trùng: như mục 2.<br>Vị trí sai kiểu: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài `1..n+1`: `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4. Hủy suất theo vị trí | Vị trí `1..n` (`str`). | `Đã hủy suất của <mã> (vị trí <k>).` | Rỗng: `Lỗi: Danh sách đặt cọc đang trống`<br>Sai kiểu: `Lỗi: Vị trí phải là số nguyên`<br>Ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | `"5"` (`str`). | `Đã lưu danh sách đặt cọc. Tạm biệt!` | Menu chính ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `customers = make_list()` (`KH101` đến `KH105`).
2. Lặp vô hạn: in menu chính, đọc `choice`.
3. Xử lý theo `choice` (bọc `try/except ValueError` để in `Lỗi: <thông báo>`, không dừng chương trình):
   - `"1"`: đọc menu phụ -> `"1"` in `to_text()` và `count()`; `"2"` gọi `page()` và in từng khách; khác in `Lựa chọn không hợp lệ.`
   - `"2"`: đọc mã -> gọi `deposit()`.
   - `"3"`: đọc mã, vị trí -> gọi `prioritize()` (kiểm tra mã trước, vị trí sau).
   - `"4"`: đọc vị trí -> gọi `cancel_at()`.
   - `"5"`: in lời tạm biệt và thoát vòng lặp.
   - Khác: in thông báo chọn lại `1..5`.

## 3. Sơ đồ con trỏ khi chèn, hủy

Danh sách ban đầu: `head -> [A] -> [B] -> [C](tail) -> None`

- **Chèn `[X]` vào vị trí `1` (`index = 0`):**
  ```text
  [X].next -> [A] -> [B] -> [C](tail) -> None
  head = [X]
  ```
  - Đổi `next`: `X.next = head`.
  - Đổi `head`: **Có** (`head = X`). Đổi `tail`: **Không** (chỉ đổi `tail = X` khi danh sách rỗng).

- **Chèn `[X]` vào giữa (sau `prev = [B]`, trước `[C]`):**
  ```text
  head -> [A] -> [B](prev) -> [X] -> [C](tail) -> None
  ```
  - Đổi `next`: `X.next = prev.next` (`C`), sau đó `prev.next = X`.
  - Đổi `head`, `tail`: **Không**.

- **Chèn `[X]` vào vị trí `n + 1` (sau `prev = [C]`):**
  ```text
  head -> [A] -> [B] -> [C](prev) -> [X](tail) -> None
  ```
  - Đổi `next`: `X.next = None`, `prev.next = X`.
  - Đổi `head`: **Không** (trừ danh sách rỗng). Đổi `tail`: **Có** (`tail = X`).

- **Hủy ở vị trí `n` (xóa `target = [C]`, với `prev = [B]`):**
  ```text
  head -> [A] -> [B](prev, tail) -> None   (tách [C])
  ```
  - Đổi `next`: `prev.next = None`.
  - Đổi `head`: **Không** (nếu là node duy nhất thì `head = tail = None`). Đổi `tail`: **Có** (`tail = prev`).

## 4. Số node đi qua và Big-O

Với danh sách `n` node và vị trí nhập `k` (`1 <= k <= n`, chỉ số `index = k - 1`):

| Phương thức | Số node đi qua (vị trí `k`) | Big-O |
|---|---|---|
| `get(index)` | `k` node (`k - 1` bước `next`). | `O(n)` |
| `insert_at(index, value)` | `k = 1`: `0` bước (`O(1)`).<br>`k > 1`: `k - 1` node để tới `prev` (tại `k = n + 1` đi qua `n` node). | `O(n)` |
| `remove_at(index)` | `k = 1`: `0` bước (`O(1)`).<br>`k > 1`: `k - 1` node để tới `prev` (tại `k = n` đi qua `n - 1` node). | `O(n)` |
| `page(customers, start_text)` | `count()` qua `n` node + duyệt `k - 1` bước + lấy tối đa `3` node. | `O(n)` |

## 5. So với list Python

Khi **chèn vào vị trí 1 (`index = 0`)**:
- **Danh sách liên kết đơn**: chỉ tạo node mới, nối `new_node.next = head` và cập nhật `head = new_node` -> tốn **`O(1)`**, không phải dời phần tử nào.
- **List Python**: do lưu mảng liên tiếp nên phải dịch toàn bộ `n` phần tử sang phải 1 vị trí -> tốn **`O(n)`**.

Ngược lại, `list` Python truy cập ngẫu nhiên `a[i]` trong `O(1)` và xóa cuối `pop()` trong `O(1)`, còn danh sách liên kết đơn đều mất `O(n)` cho hai thao tác này.
