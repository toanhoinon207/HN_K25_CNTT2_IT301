# Phân tích và thiết kế: hoạt động mới nhất trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `latest_first_v1(events)` | `events`: list chứa các sự kiện, xếp từ cũ đến mới | List mới chứa toàn bộ sự kiện theo thứ tự mới nhất trước | List rỗng trả `[]`; một sự kiện trả list mới chứa sự kiện đó; không sửa `events` |
| `latest_first_v2(events)` | `events`: list chứa các sự kiện, xếp từ cũ đến mới | List mới, cùng kết quả với v1 | Xử lý giống v1; không sửa `events` |
| `recent_message(events, k)` | `events`: list sự kiện; `k`: số nguyên chỉ số sự kiện cần hiển thị | Chuỗi thông báo chứa tối đa `k` sự kiện mới nhất | `events` rỗng: `"Chưa có hoạt động nào."`; `k <= 0`: `"Số sự kiện cần hiện phải lớn hơn 0."`; `k` lớn hơn số sự kiện: hiển thị tất cả và đếm đúng số thực tế |

## 2. Giải pháp 1

Ý tưởng: Tạo một list kết quả mới, duyệt từng sự kiện từ đầu đến cuối. Với mỗi sự kiện, sử dụng insert(0, event) để chèn vào vị trí đầu tiên của list kết quả. Vì sự kiện mới hơn được đọc sau nên nó sẽ đứng trước sự kiện cũ.

Minh họa trên ví dụ ở mục 1:

Nhật ký ban đầu:

`["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`



Quá trình chèn:

```
Bước 1: ["Đặt GrabBike"]
Bước 2: ["Thanh toán 25.000đ", "Đặt GrabBike"]
Bước 3: ["Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
Bước 4: ["Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
Bước 5: ["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]
```

Mã giả:
```text
result = []

FOR mỗi event trong events:
    CHÈN event vào vị trí đầu tiên của result

RETURN result
```

## 3. Giải pháp 2

Ý tưởng: Tạo một list kết quả mới, duyệt nhật ký từ chỉ số cuối cùng về chỉ số 0. Mỗi sự kiện được thêm vào cuối list kết quả bằng append(). Cách này không cần dịch chuyển các phần tử đã có.

Minh họa trên ví dụ ở mục 1:

Nhật ký ban đầu:

`["Đặt GrabBike", "Thanh toán 25.000đ", "Đánh giá 5 sao", "Đặt GrabFood", "Nhận ưu đãi"]`



Thứ tự duyệt: `Nhận ưu đãi -> Đặt GrabFood -> Đánh giá 5 sao -> Thanh toán 25.000đ -> Đặt GrabBike.`

Kết quả:
`["Nhận ưu đãi", "Đặt GrabFood", "Đánh giá 5 sao", "Thanh toán 25.000đ", "Đặt GrabBike"]`

Mã giả:

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| | | | | |

Phiên bản Python và máy đo: 3.12.10 - Windows-11-10.0.26300-SP0

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n^2), do chèn vào đầu list phải dịch chuyển phần tử | O(n), duyệt mỗi phần tử đúng một lần |
| Bộ nhớ phụ (Big-O) | O(n), tạo list kết quả mới | O(n), tạo list kết quả mới |
| Kết quả đo | Thời gian tăng nhanh khi số sự kiện tăng | Thời gian tăng gần tuyến tính theo số sự kiện |
| Dễ đọc, dễ bảo trì | Dễ hiểu, cách làm trực tiếp nhưng thao tác chèn đầu tốn chi phí | Dễ đọc, vòng lặp duyệt ngược rõ ràng, ít thao tác hơn |
| Phù hợp với bối cảnh | Không phù hợp với nhật ký có hàng trăm nghìn sự kiện | Phù hợp với nhật ký lớn và yêu cầu hiệu năng |

Giải pháp được chọn và lý do:

Chọn giải pháp 2 – duyệt từ cuối về đầu và sử dụng append().

Lý do:
- Có độ phức tạp thời gian O(n), tốt hơn O(n^2) của giải pháp 1.
- Không phải dịch chuyển các tham chiếu đã có trong list kết quả.
- Không làm thay đổi nhật ký gốc và luôn tạo list mới.
- Phù hợp với dữ liệu lớn lên đến 200.000 sự kiện.
- Với recent_message(events, k), có thể duyệt ngược trực tiếp tối đa k phần tử để lấy sự kiện mới nhất, không cần đảo toàn bộ nhật ký.

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Đọc A -> `["A"]` | Đọc D -> `["D"]` |
| 2 | Đọc B -> `["B", "A"]` | Đọc C -> `["D", "C"]` |
| 3 | Đọc C -> `["C", "B", "A"]` | Đọc B -> `["D", "C", "B"]` |
| 4 | Đọc D -> `["D", "C", "B", "A"]` | Đọc A -> `["D", "C", "B", "A"]` |

Số tham chiếu phải dịch: giải pháp 1: 6, giải pháp 2: 0