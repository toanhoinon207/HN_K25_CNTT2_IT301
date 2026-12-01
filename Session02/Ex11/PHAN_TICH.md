# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | price: int, percent: int | int: Giá sau giảm, làm tròn xuống nghìn đồng | Giá tối thiểu 1.000đ; báo `ValueError` nếu `percent` ngoài khoảng 1–90 |
| `apply_discount_in_place(prices, percent)` | prices: list[int], percent: int | None, cập nhật trực tiếp list gốc | Báo `ValueError` nếu `percent` sai; list rỗng giữ nguyên |
| `discounted_copy(prices, percent)` | prices: list[int], percent: int | list[int]: List giá mới, giữ nguyên thứ tự và list gốc | Báo `ValueError` nếu `percent` sai; trả về [] nếu list rỗng |
| `total_after_discount(prices, percent)` | prices: list[int], percent: int | int: Tổng giá sau giảm | Báo `ValueError` nếu `percent` sai; trả về 0 nếu list rỗng |

## 2. Công thức làm tròn xuống đến nghìn đồng
```python
new_price = price * (100 - percent) // 100
rounded_price = (new_price // 1000) * 1000
```

| Giá gốc | Giảm 15% | Sau làm tròn |
|---|---|---|
| 259.000 | 220.150	 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

Vì sao màn hình "Áp dụng" không dùng discounted_copy rồi gán đè: Chương trình phải tạo một list mới chứa toàn bộ 200.000 phần tử, gây tốn O(n) bộ nhớ phụ

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không
- Số lần kiểm tra là 200.001 lần.
- List không bị giảm giá dở dang khi percent không hợp lệ.