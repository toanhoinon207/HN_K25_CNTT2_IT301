- Với danh sách 4 đơn hôm nay, điều kiện `i < len(orders) - 1` cho biến `i` chạy những giá trị: 0, 1, 2. Đơn DH1004 không bao giờ được xét vì nó ở vị trí 3
- Bảng chạy tay lần tra `DH0903` trên danh sách tuần

| Lượt lặp | Đơn đang xét | i sau lượt | checked sau lượt |
|---|---|---|---|
| Khởi tạo | Chưa xét | 0 | 0 |
| 1 | DH0901 | 1 | 1 |
| 2 | DH0902 (Đã hủy) | 1 | 1 |
| 3 | DH0902 (Đã hủy) | 1 | 1 |
| 4 | DH0902 (Đã hủy) | 1 | 1 |
| ... | DH0902 (Đã hủy) | 1 | 1 |

- Từ lượt lặp thứ 2 trở đi, i không còn thay đổi
- Khi gặp đơn DH0902 có trạng thái "Đã hủy", chương trình thực hiện continue và quay lại đầu vòng lặp mà không tăng i. Điều kiện 1 < 2 luôn đúng nên vòng lặp không bao giờ dừng.
- Dòng lệnh nào `continue` làm vòng lặp bỏ qua lệnh `i += 1`

```python
    checked += 1

    if orders[i]["status"] != "Đã hủy":
        if orders[i]["code"] == code:
            return i, checked

    i += 1
```

- Trong mã hiện tại, đơn đã hủy không được cộng vào checked vì lệnh continue được thực hiện trước checked += 1.
- Tra mã `DH0902` (đơn đã hủy) phải trả về `(None, 3)`. Đơn này có trạng thái "Đã hủy" nên được coi như không tồn tại.
- **Trường hợp tốt nhất:** Đơn cần tìm nằm ở vị trí đầu tiên và không bị hủy. Số đơn đã xét là 1.
- **Trường hợp xấu nhất:** Đơn cần tìm nằm cuối danh sách, không tồn tại hoặc không có đơn hợp lệ mang mã cần tìm. Số đơn đã xét là n.
- Bộ 3 dữ liệu thử

| Test case | Danh sách | Mã cần tìm | Kết quả mong đợi |
|---|---|---|---|
| Mã có ở cuối | today | DH1004 | (3, 4) |
| Đơn đã huỷ | week | DH0902 | (None, 3) |
| Danh sách rỗng | [] | DH1001 | (None, 0) |