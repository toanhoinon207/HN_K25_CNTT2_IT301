# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str`: Chuỗi thời điểm đặt hàng | `int`: Giờ từ 0 đến 23 | Xóa khoảng trắng hai đầu; trả về `None` nếu sai định dạng hoặc ngoài phạm vi |
| `count_by_hour(times)` | `list[str]`: Danh sách thời điểm đặt hàng | `tuple[list[int], int]`: List 24 ô đếm và số dòng lỗi | Bỏ qua dòng lỗi và tăng biến đếm lỗi. Nếu không có đơn hợp lệ, 24 ô đều bằng 0 |
| `peak_hour_message(times)` | `list[str]`: Danh sách thời điểm đặt hàng | `str`: Thông báo giờ cao điểm, số đơn và số dòng lỗi | Chọn giờ sớm hơn khi bằng nhau; hiển thị giờ đủ hai chữ số; thông báo chưa có đơn hàng hợp lệ nếu không có đơn hợp lệ |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

| Giờ | Số đơn |
|:---:|:---:|
| 9 | 1 |
| 13 | 1 |
| 20 | 3 |
| 21 | 1 | 

## 3. Các bước kiểm tra trong parse_hour

1. Xóa khoảng trắng hai đầu bằng strip().
2. Kiểm tra chuỗi có đúng 5 ký tự.
3. Kiểm tra ký tự tại index 2 có phải dấu : hay không.
4. Kiểm tra hai ký tự giờ và hai ký tự phút đều là chữ số từ 0 đến 9.
5. Chuyển giờ và phút sang số nguyên bằng int().
6. Kiểm tra giờ nằm trong khoảng 0–23, phút nằm trong khoảng 0–59.
7. Nếu hợp lệ, trả về giờ; nếu không hợp lệ, trả về None.

## 4. Mã giả của peak_hour_message

```
FUNCTION peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    peak_hour = 0
    max_count = 0

    FOR hour FROM 0 TO 23:
        IF counts[hour] > max_count:
            max_count = counts[hour]
            peak_hour = hour

    IF max_count == 0:
        RETURN thông báo chưa có đơn hàng hợp lệ
               và số dòng lỗi

    RETURN thông báo giờ cao điểm,
           số đơn và số dòng lỗi
END FUNCTION
```

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: 

| Tiêu chí | Lưu tất cả giờ rồi sắp xếp | Sử dụng 24 ô đếm |
|---|---|---|
| Thời gian trong trường hợp xấu nhất | O(n log n) | O(n) |
| Bộ nhớ phụ | O(n) | O(1) |

## 6. Thêm khung giờ vắng nhất

Không cần thay đổi cấu trúc 24 ô đếm. Chỉ cần bổ sung hai biến:
- quiet_hour: lưu khung giờ có ít đơn nhất.
- min_count: lưu số đơn ít nhất.

Độ phức tạp không thay đổi:
- Thời gian: O(n).
- Bộ nhớ phụ: O(1).