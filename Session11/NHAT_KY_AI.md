# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
| :--- | :--- | :--- | :--- |
| 1 | Antigravity AI Assistant | (Ghi nhận cuộc trò chuyện trực tiếp trên IDE) | Hỗ trợ triển khai và kiểm thử Phần 2: tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, bo_phien_xong trong ai_thong_ke.py |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
| :--- | :--- | :--- | :--- |
| ai_tong_kwh | Giữ | Danh sách rỗng trả 0; danh sách gồm 2 phiên 10 kWh và 20 kWh trả 30 | Đúng hoàn toàn với yêu cầu, độ phức tạp tối ưu O(n) và bộ nhớ phụ O(1), không làm thay đổi danh sách gốc |
| ai_bo_phien_xong | Sửa (viết lại thành bo_phien_xong) | Hai phiên trạng thái "xong" đứng liền nhau theo sau là 1 phiên "dang_sac": ai_bo_phien_xong bỏ sót phiên "xong" thứ hai và sửa hỏng danh sách gốc | Vừa duyệt vừa remove trên chính danh sách đang lặp gây bỏ sót phần tử liền kề, vi phạm yêu cầu giữ nguyên ds_phien gốc và tốn O(n^2) |
| ai_dem_luot | Loại bỏ (nên thay bằng dict O(n)) | Danh sách 20.000 biển số lặp lại: ai_dem_luot chạy chậm rõ rệt do gọi list.count() trong vòng lặp | Dù cho đúng kết quả với dữ liệu nhỏ, thuật toán có độ phức tạp O(n^2) nên không đáp ứng được báo cáo cuối ngày quy mô lớn; dùng dict chỉ tốn O(n) |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Trường hợp kiểm chứng 1 (lỗi biên dữ liệu pin trong TramSac.xe_den): Khi kiểm tra đầu vào mức pin, nếu chỉ dùng ép kiểu đơn giản int(pin_text) mà không kiểm tra kiểu bool trong Python (vì isinstance(True, int) là True) hoặc không cắt khoảng trắng hai đầu trước khi kiểm tra 0 đến 100, các dữ liệu thử như pin = True, pin = -1, pin = 101, pin = "15.5", pin = "" có thể lọt qua hoặc báo sai loại lỗi. Cách phát hiện: viết bộ kiểm thử biên trong test_cua_toi.py thử lần lượt các giá trị -1, 101, "abc", "15.5", "", 0, 19, 20, 100. Cách xử lý: tách hàm phụ _doc_pin(pin_text) kiểm tra chặt kiểu dữ liệu và biên 0 đến 100, thống nhất báo ValueError("Pin phải là số nguyên từ 0 đến 100").
- Trường hợp kiểm chứng 2 (quy tắc chống đói hàng thường trong TramSac.goi_xe): Đã kiểm chứng kịch bản có 4 xe ưu tiên và 2 xe thường đến liên tiếp; sau khi gọi 3 xe ưu tiên đầu tiên, lượt thứ 4 bắt buộc phải gọi xe thường đầu tiên và đặt lại bộ đếm _lien_tiep về 0, đồng thời gan_day chỉ giữ tối đa 5 xe gần nhất.
