# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lượt quẹt gần nhất | Số lượt cần xem `k` (số nguyên dương) | In danh sách các lượt quẹt mới nhất trước, theo định dạng `STT. HH:MM \| Mã thẻ` | `Lỗi: Số lượt phải là số nguyên dương` |
| 2. Ghi lượt quẹt mới | Mã thẻ (chuỗi VT và 4 chữ số), giờ quẹt (HH:MM) | In thông báo ghi lượt thành công và tổng số lượt hiện có | `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`; `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`; `Lỗi: Giờ quẹt không được sớm hơn lượt trước (HH:MM)` |
| 3. Tra cứu (2 chức năng) | Lựa chọn tra cứu; mã thẻ nếu chọn đếm lượt | In số lượt quẹt của thẻ hoặc giờ có nhiều lượt quẹt nhất | Mã thẻ sai định dạng sẽ báo lỗi; lựa chọn menu phụ sai in `Lựa chọn không hợp lệ.` |
| 4. Đo hiệu năng | Không cần nhập dữ liệu | In bảng thời gian thực hiện hai thao tác với 20.000, 40.000 và 80.000 lượt | Không có dữ liệu đầu vào cần kiểm tra |
| Menu chính, menu phụ | Lựa chọn chức năng (chuỗi nhập từ bàn phím) | Chuyển đến chức năng tương ứng | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

- Khi bắt đầu chương trình, hệ thống tạo nhật ký quẹt thẻ mẫu bằng hàm `make_logs()`.
- Chương trình hiển thị menu chính gồm 5 lựa chọn.
- Người dùng chọn chức năng tương ứng:

**Chức năng 1: Xem lượt quẹt gần nhất**
- Nhập số lượt cần xem `k`.
- Kiểm tra `k` phải là số nguyên dương.
- Gọi hàm `latest()` để lấy các lượt mới nhất theo thứ tự từ mới đến cũ.
- Chuyển số phút thành giờ `HH:MM` và in kết quả.

**Chức năng 2: Ghi lượt quẹt mới**
- Nhập mã thẻ và giờ quẹt.
- Kiểm tra định dạng mã thẻ và giờ quẹt.
- Kiểm tra giờ mới không được sớm hơn lượt quẹt cuối cùng.
- Nếu hợp lệ, thêm lượt quẹt vào cuối danh sách và thông báo tổng số lượt.
- Nếu không hợp lệ, in thông báo lỗi và không thay đổi nhật ký.

**Chức năng 3: Tra cứu**
- Chọn một trong hai chức năng:
  - Đếm lượt quẹt: nhập mã thẻ, gọi `count_card()` để đếm số lượt của thẻ đó.
  - Tìm giờ đông nhất: gọi `busiest_hour()` để tìm giờ có số lượt quẹt nhiều nhất. Nếu nhiều giờ bằng nhau thì chọn giờ sớm hơn.

**Chức năng 4: Đo hiệu năng**
- Gọi `benchmark()` với các kích thước 20.000, 40.000 và 80.000 lượt.
- Đo thời gian thực hiện thao tác đếm lượt một thẻ và tìm giờ đông nhất.
- In kết quả ra bảng để so sánh.

**Chức năng 5: Thoát**
- In thông báo `Đã lưu nhật ký. Tạm biệt!`.
- Kết thúc chương trình.

Nếu người dùng nhập lựa chọn không hợp lệ, chương trình hiển thị thông báo lỗi và quay lại menu chính.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt quẹt gần nhất (`latest`) | O(k) | O(k) | Duyệt ngược tối đa k phần tử và tạo danh sách kết quả mới. |
| Ghi lượt quẹt mới (`add_swipe`) | O(1) trung bình | O(1) | Kiểm tra dữ liệu và thêm một phần tử vào cuối danh sách bằng `append()`. |
| Đếm lượt theo mã thẻ (`count_card`) | O(n) | O(1) | Duyệt toàn bộ n lượt quẹt để đếm số lần xuất hiện của mã thẻ. |
| Tìm giờ đông nhất (`busiest_hour`) | O(n) | O(1) | Duyệt n lượt quẹt và sử dụng danh sách cố định gồm 24 bộ đếm giờ. |

Trong đó, n là tổng số lượt quẹt và k là số lượt gần nhất cần xem.

Nhận xét: Hàm `busiest_hour()` chỉ sử dụng 24 bộ đếm tương ứng với 24 giờ trong ngày. Vì số lượng bộ đếm luôn cố định nên bộ nhớ phụ là O(1), không tăng theo số lượt quẹt.

## 4. Số đo trên máy của bạn

Phiên bản Python: Điền kết quả lệnh `python --version`.

Máy đo: Máy tính cá nhân chạy Windows (điền thêm cấu hình nếu cần).

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---:|---:|
| 20.000 | 1.77 | 1.50 |
| 40.000 | 2.49 | 3.72 |
| 80.000 | 6.22 | 5.99 |

Nhận xét:

- Khi số lượng lượt quẹt tăng, thời gian thực hiện hai thao tác nhìn chung cũng tăng.
- Hai hàm `count_card()` và `busiest_hour()` đều có độ phức tạp thời gian O(n) vì phải duyệt qua danh sách lượt quẹt.
- Kết quả đo thực tế có thể chênh lệch do cấu hình máy, các chương trình đang chạy và sai số khi đo thời gian.
- Vì vậy, không nên kết luận độ phức tạp chỉ dựa vào một lần đo. Cần kết hợp kết quả benchmark với phân tích thuật toán.
- Qua kiểm tra bằng `kiem_tra.py`, chương trình đạt 7/7 mục, bao gồm kiểm tra với 200.000 lượt quẹt.
