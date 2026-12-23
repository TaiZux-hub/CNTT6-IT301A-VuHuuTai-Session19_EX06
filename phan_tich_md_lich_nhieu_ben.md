# Phân tích lỗi `merge_all` (`lich_nhieu_ben.py`)

## 1. Chạy tay mã hiện tại với ba bến

Đầu vào:
- `schedules[0]` (`mien_dong`) = `['05:30', '09:15', '22:00']`
- `schedules[1]` (`mien_tay`) = `['06:00', '13:00']`
- `schedules[2]` (`an_suong`) = `['07:00', '10:30', '23:00']`

Khởi tạo: `result = schedules[0]` -> `['05:30', '09:15', '22:00']`.
Vòng lặp: `range(1, len(schedules) - 1)` = `range(1, 2)` -> chỉ có `k = 1`.

| `k` | Hai list đem trộn | `result` sau vòng |
| :---: | :--- | :--- |
| `1` | `['05:30', '09:15', '22:00']` và `['06:00', '13:00']` | `['05:30', '06:00', '09:15', '13:00', '22:00']` |

- **Bến không bao giờ được trộn:** `an_suong` (`schedules[2]`).
- **Vì sao:** `range(1, len(schedules) - 1)` trong Python không lấy cận trên, nên chỉ duyệt đến chỉ số `len(schedules) - 2`, bỏ sót phần tử cuối cùng `len(schedules) - 1`.

## 2. Giá trị `k` của `range(1, len(schedules) - 1)`

- `1` bến (`len = 1`): `range(1, 0)` -> **rỗng** (không có giá trị `k` nào).
- `2` bến (`len = 2`): `range(1, 1)` -> **rỗng** (không có giá trị `k` nào).
- `3` bến (`len = 3`): `range(1, 2)` -> `[1]`.
- `4` bến (`len = 4`): `range(1, 3)` -> `[1, 2]`.

## 3. Vì sao lịch gốc bị thêm `21:00` khi chỉ có 1 bến?

- Khi chỉ có 1 bến, `result = schedules[0]` chỉ **gán tham chiếu** (hai tên `result` và `only` cùng trỏ tới một list trong bộ nhớ). Vòng lặp `for` không chạy nên `merge` không được gọi, hàm trả thẳng list gốc ra ngoài. Khi bảng điện tử gọi `board.append("21:00")`, lịch gốc `only` cũng bị thay đổi theo.
- Khi có từ 2 bến trở lên (ở mã đã sửa, hoặc khi `merge` có chạy), `merge(result, schedules[k])` luôn **tạo và trả về một list mới** (`result = []` bên trong `merge`), nên `board` trỏ tới list mới, tách biệt hoàn toàn khỏi lịch gốc của các bến.

## 4. Dòng gây `IndexError` và giá trị khởi đầu đúng

- **Dòng gây lỗi:** `result = schedules[0]` (khi `schedules == []`, chỉ số `0` không tồn tại).
- **Cách sửa để cả ba lỗi cùng biến mất:**
  ```python
  result = []
  for schedule in schedules:
      result = merge(result, schedule)
  return result
  ```
- **Giải thích:**
  1. `schedules` rỗng: vòng `for` không chạy, trả về list mới rỗng `[]` (hết `IndexError`).
  2. `schedules` có 1 bến: `merge([], schedules[0])` tạo ra **list mới** chứa các chuyến của bến đó, không làm đổi lịch gốc khi `append`.
  3. Duyệt qua mọi phần tử trong `schedules` (tương đương `range(len(schedules))`), không bao giờ bỏ sót bến cuối cùng.

## 5. Các lần gọi `merge` và số phép so sánh sau khi sửa (kịch bản 3 bến)

1. `merge([], ['05:30', '09:15', '22:00'])`
   -> `['05:30', '09:15', '22:00']` — **0** phép so sánh (một bên rỗng).
2. `merge(['05:30', '09:15', '22:00'], ['06:00', '13:00'])`
   - `'05:30' <= '06:00'` (lấy `'05:30'`)
   - `'09:15' <= '06:00'` (sai, lấy `'06:00'`)
   - `'09:15' <= '13:00'` (lấy `'09:15'`)
   - `'22:00' <= '13:00'` (sai, lấy `'13:00'`)
   -> `['05:30', '06:00', '09:15', '13:00', '22:00']` — **4** phép so sánh.
3. `merge(['05:30', '06:00', '09:15', '13:00', '22:00'], ['07:00', '10:30', '23:00'])`
   - `'05:30' <= '07:00'` (lấy `'05:30'`)
   - `'06:00' <= '07:00'` (lấy `'06:00'`)
   - `'09:15' <= '07:00'` (sai, lấy `'07:00'`)
   - `'09:15' <= '10:30'` (lấy `'09:15'`)
   - `'13:00' <= '10:30'` (sai, lấy `'10:30'`)
   - `'13:00' <= '23:00'` (lấy `'13:00'`)
   - `'22:00' <= '23:00'` (lấy `'22:00'`)
   -> `['05:30', '06:00', '07:00', '09:15', '10:30', '13:00', '22:00', '23:00']` — **7** phép so sánh.

**Tổng cộng:** `0 + 4 + 7 = 11` phép so sánh.

## 6. Số phép so sánh nhiều nhất với `k` bến, mỗi bến `m` chuyến

Trộn hai list độ dài `a` và `b` tốn tối đa `a + b - 1` phép so sánh.
Với cách trộn lần lượt `k` bến (mỗi bến `m` chuyến):
- Bến 1 vào `[]`: `0`
- Bến 2: tối đa `2m - 1`
- Bến 3: tối đa `3m - 1`
- ...
- Bến `k`: tối đa `km - 1`

Tổng tối đa:
$$\sum_{i=2}^{k} (im - 1) = m \cdot \left(\frac{k(k+1)}{2} - 1\right) - (k - 1)$$

- **Với `k = 3, m = 50`:** `50 * (6 - 1) - 2 = 250 - 2 = 248` phép so sánh.
- **Với `k = 30, m = 50`:** `50 * (465 - 1) - 29 = 23.200 - 29 = 23.171` phép so sánh.

## 7. So sánh với nối mọi list rồi gọi Merge sort

- Gọi tổng số chuyến là $N = k \cdot m$.
- Nối mọi list tốn $O(N)$, sau đó chạy Merge sort tốn $O(N \log N) = O(km \log(km))$.
- Trộn lần lượt tốn $O(k^2 m) = O(kN)$.
- **Khi nào cách nối rồi Merge sort tốt hơn?** Khi số bến `k` lớn (vượt xa $\log N$). Lúc đó $O(N \log N)$ tăng chậm hơn rất nhiều so với $O(kN)$. Ngược lại, nếu chỉ có vài bến (`k` rất nhỏ, ví dụ `k = 2, 3`), trộn lần lượt đơn giản và tiết kiệm chi phí chia/đệ quy.

## 8. Bốn bộ dữ liệu thử cho `merge_all`

| Trường hợp | Input `schedules` | Kết quả mong đợi | Kết quả thật |
| :--- | :--- | :--- | :--- |
| Không bến | `[]` | `[]` | `[]` |
| Một bến | `[['08:00', '20:00']]` | `['08:00', '20:00']` (list mới) | `['08:00', '20:00']` |
| Hai bến | `[['05:30', '09:15'], ['06:00', '13:00']]` | `['05:30', '06:00', '09:15', '13:00']` | `['05:30', '06:00', '09:15', '13:00']` |
| Có bến rỗng ở giữa | `[['05:30', '09:15'], [], ['07:00', '10:30']]` | `['05:30', '07:00', '09:15', '10:30']` | `['05:30', '07:00', '09:15', '10:30']` |