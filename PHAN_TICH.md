# Phân tích lỗi: chồng thùng hàng trên kệ

## 1. Chạy tay kịch bản (mã hiện tại)

Giả sử mã gốc đặt đỉnh ở đầu danh sách (`push` dùng `insert(0, box)`, `peek` lấy `_items[0]`, nhưng `pop` lại gọi `_items.pop()` lấy ở cuối danh sách và không kiểm tra rỗng theo đặc tả):

| Thao tác                    | `_items` sau thao tác      | Trả về                                                             |
| --------------------------- | -------------------------- | ------------------------------------------------------------------ |
| `shelf = BoxStack()`        | `[]`                       | `None` (khởi tạo đối tượng)                                        |
| `shelf.push("TH01")`        | `['TH01']`                 | `None`                                                             |
| `shelf.push("TH02")`        | `['TH02', 'TH01']`         | `None`                                                             |
| `shelf.push("TH03")`        | `['TH03', 'TH02', 'TH01']` | `None`                                                             |
| `shelf.peek()`              | `['TH03', 'TH02', 'TH01']` | `'TH03'`                                                           |
| `shelf.pop()`               | `['TH03', 'TH02']`         | `'TH01'` _(Sai — lấy nhầm thùng dưới đáy thay vì `'TH03'`)_        |
| `shelf.size()`              | `['TH03', 'TH02']`         | `2`                                                                |
| `shelf.peek()`              | `['TH03', 'TH02']`         | `'TH03'` _(Sai — `'TH03'` vẫn kẹt lại trên đỉnh)_                  |
| `shelf.pop()`               | `['TH03']`                 | `'TH02'` _(Sai)_                                                   |
| `shelf.pop()`               | `[]`                       | `'TH03'` _(Sai — lấy ra sau cùng thay vì đầu tiên)_                |
| `shelf.is_empty()`          | `[]`                       | `True`                                                             |
| `shelf.peek()` _(khi rỗng)_ | `[]`                       | Ném `IndexError: list index out of range` _(Sai thông báo đặc tả)_ |

## 2. Đỉnh ở đầu hay cuối list; push và pop

- **Đỉnh ngăn xếp phải đặt ở cuối `list` (`index = -1`)**, đáy ngăn xếp nằm ở đầu `list` (`index = 0`).
- **Đồng bộ `push` và `pop` tại cùng một đầu (cuối `list`):**
  - `push(box)`: Gọi `self._items.append(box)` để đặt thùng mới lên cuối `list` (đỉnh).
  - `pop()`: Gọi `self._items.pop()` để lấy thùng ở cuối `list` (đỉnh) ra.
  - `peek()`: Trả về `self._items[-1]` để xem thùng ở cuối `list` mà không xóa.
- **Lý do:** Nếu đặt đỉnh ở đầu `list` (`insert(0, box)` và `pop(0)`), Python phải dịch chuyển toàn bộ các phần tử còn lại trong bộ nhớ mỗi lần thêm/xóa; còn nếu `push` một đầu và `pop` đầu kia thì cấu trúc biến thành hàng đợi (FIFO), vi phạm nguyên tắc vào sau ra trước (LIFO).

## 3. Số tham chiếu dịch; Big-O trước và sau khi sửa

Trong Python, `list` là mảng động lưu các **tham chiếu (con trỏ)** trỏ tới đối tượng trong bộ nhớ:

- **Trước khi sửa (thêm/xóa ở đầu `list` bằng `insert(0, x)` hoặc `pop(0)`):**
  - **Số tham chiếu phải dịch chuyển:** Với ngăn xếp có $n$ phần tử, mỗi lần thêm vào đầu phải dịch toàn bộ **$n$ tham chiếu** sang phải 1 ô; mỗi lần xóa ở đầu phải dịch **$n - 1$ tham chiếu** sang trái 1 ô.
  - **Độ phức tạp thời gian:** **$O(n)$** cho mỗi thao tác `push` / `pop` (đẩy $n$ thùng liên tiếp tốn $\frac{n(n-1)}{2}$ phép dịch $\rightarrow$ **$O(n^2)$**).
- **Sau khi sửa (thêm/xóa ở cuối `list` bằng `append(x)` và `pop()`):**
  - **Số tham chiếu phải dịch chuyển:** **$0$ tham chiếu** (thêm hoặc cắt trực tiếp tại cuối mảng).
  - **Độ phức tạp thời gian:** **$O(1)$** (trung bình/khấu hao cho `push` và $O(1)$ tuyệt đối cho `pop`, `peek`, `size`, `is_empty`).
  - **Độ phức tạp bộ nhớ phụ:** **$O(1)$** cho mỗi thao tác.

## 4. peek trên chồng rỗng

- **Vấn đề ở mã lỗi:** Nếu `peek()` truy cập thẳng `self._items[-1]` (hoặc `self._items[0]`) mà không kiểm tra rỗng trước, Python sẽ ném lỗi mặc định `IndexError: list index out of range`, không khớp với thông báo nghiệp vụ `"ngăn xếp rỗng"`.
- **Cách xử lý chuẩn:** Kiểm tra `if self.is_empty():` ngay đầu hàm `peek()` (tương tự `pop()`) và chủ động `raise IndexError("ngăn xếp rỗng")`. Thao tác này giữ nguyên trạng thái ngăn xếp và chạy trong thời gian $O(1)$.

## 5. Các thứ tự lấy ra có thể với 3 thùng

Khi nạp 3 thùng theo thứ tự `TH01` $\rightarrow$ `TH02` $\rightarrow$ `TH03` (cho phép xen kẽ `push` và `pop` bất kỳ lúc nào), trong tổng số $3! = 6$ hoán vị, có **5 thứ tự hợp lệ** (số Catalan $C_3 = 5$) và **1 thứ tự không thể xảy ra**:

1. **`TH03, TH02, TH01`**: `push(TH01)` $\rightarrow$ `push(TH02)` $\rightarrow$ `push(TH03)` $\rightarrow$ `pop()` $\rightarrow$ `pop()` $\rightarrow$ `pop()`.
2. **`TH02, TH03, TH01`**: `push(TH01)` $\rightarrow$ `push(TH02)` $\rightarrow$ `pop()` $\rightarrow$ `push(TH03)` $\rightarrow$ `pop()` $\rightarrow$ `pop()`.
3. **`TH02, TH01, TH03`**: `push(TH01)` $\rightarrow$ `push(TH02)` $\rightarrow$ `pop()` $\rightarrow$ `pop()` $\rightarrow$ `push(TH03)` $\rightarrow$ `pop()`.
4. **`TH01, TH03, TH02`**: `push(TH01)` $\rightarrow$ `pop()` $\rightarrow$ `push(TH02)` $\rightarrow$ `push(TH03)` $\rightarrow$ `pop()` $\rightarrow$ `pop()`.
5. **`TH01, TH02, TH03`**: `push(TH01)` $\rightarrow$ `pop()` $\rightarrow$ `push(TH02)` $\rightarrow$ `pop()` $\rightarrow$ `push(TH03)` $\rightarrow$ `pop()`.

- **Thứ tự không thể xảy ra (`TH03, TH01, TH02`):** Để rút được `TH03` ra đầu tiên, cả `TH01` và `TH02` bắt buộc phải nằm sẵn trong ngăn xếp với `TH02` nằm trên `TH01`, nên không thể lấy `TH01` ra trước `TH02`.

## 6. Bộ dữ liệu thử

| Dữ liệu                                                                                    | Kết quả mong đợi                                                   | Sau khi sửa                                                              |
| ------------------------------------------------------------------------------------------ | ------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| Đẩy lần lượt `("TH01", "TH02", "TH03")`, sau đó gọi `peek()`                               | Trả về `"TH03"`, `size() == 3`                                     | Trả về `"TH03"`, `size() == 3` (Đạt)                                     |
| Đẩy `("TH01", "TH02", "TH03")`, gọi `pop()` 3 lần liên tiếp                                | Lần lượt trả về `"TH03"`, `"TH02"`, `"TH01"`; `is_empty() == True` | Lần lượt trả về `"TH03"`, `"TH02"`, `"TH01"`; `is_empty() == True` (Đạt) |
| Thao tác xen kẽ: `push("TH01")`, `push("TH02")`, `pop()`, `push("TH03")`, `pop()`, `pop()` | Lần lượt trả về `"TH02"`, `"TH03"`, `"TH01"`                       | Lần lượt trả về `"TH02"`, `"TH03"`, `"TH01"` (Đạt)                       |
| Ngăn xếp mới khởi tạo (rỗng), gọi `pop()`                                                  | Ném `IndexError` với thông báo `"ngăn xếp rỗng"`                   | Ném `IndexError("ngăn xếp rỗng")` (Đạt)                                  |
| Ngăn xếp sau khi đã `pop()` hết toàn bộ phần tử, gọi `peek()`                              | Ném `IndexError` với thông báo `"ngăn xếp rỗng"`                   | Ném `IndexError("ngăn xếp rỗng")` (Đạt)                                  |
| Ngăn xếp chỉ có 1 thùng `push("TH99")`, gọi `peek()` 2 lần liên tiếp                       | Cả 2 lần đều trả về `"TH99"`, `size() == 1`                        | Cả 2 lần đều trả về `"TH99"`, `size() == 1` (Đạt)                        |
