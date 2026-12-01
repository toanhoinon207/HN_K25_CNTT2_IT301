- Với 7 đơn và 3 đơn mỗi trang, `7 // 3 = 2`.
- Công thức số trang làm tròn lên: `(n_orders + size - 1) // size`.

| Số đơn | Size | Số trang |
|---|---|---|
| 6 | 3 | 2 |
| 7 | 3 | 3 |
| 0 | 3 | 0 |

- Với trang 1, mã hiện tại tính `start` bằng 3. Đơn mới nhất DH8007 nằm tại index 0 trong newest_first. Sửa công thức: `start = (page - 1) * size`.
- Vì khi `page = 0`, `start = 0 * 3 = 0`, newest_first trả về 2 đơn mới nhất. Cần kiểm tra điều kiện trước khi lấy đơn: `if page <= 0 or page > total_pages(len(orders), size)`.
- Lát cắt `orders[::-1]` tạo ra một list mới chứa 50.000 phần tử.
- Bộ nhớ phụ của get_page hiện tại là O(n), với n là tổng số đơn hàng.
- Viết lại hàm get_page:

```python
def get_page(orders, page, size):
    if page <= 0 or page > total_pages(len(orders), size):
        return []

    start = len(orders) - 1 - (page - 1) * size
    result = []

    while start >= 0 and len(result) < size:
        result.append(orders[start])
        start -= 1

    return result
```
- Đơn mới nhất của trang `page` nằm ở vị trí `start = len(orders) - 1 - (page - 1) * size`.

| Lượt lặp | `start` trước | Đơn được lấy | `start` sau | Kết quả |
|---|:---:|---|:---:|---|
| Khởi tạo | 3 | Chưa lấy | 3 | [] |
| 1 | 3 | DH8004 | 2 | [DH8004] |
| 2 | 2 | DH8003 | 1 | [DH8004, DH8003] |
| 3 | 1 | DH8002 | 0 | [DH8004, DH8003, DH8002] |

- Bảng thời gian và bộ nhớ phụ (Big-O theo n và size) của `get_page` trước và sau khi sửa:

| Tiêu chí | Trước khi sửa | Sau khi sửa |
| --- | --- | --- |
| Thời gian | O(n + size) | O(size) |
| Bộ nhớ phụ | O(n + size) | O(size) |