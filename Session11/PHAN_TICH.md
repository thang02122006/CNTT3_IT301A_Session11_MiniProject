# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- Họ tên: Trần Văn Thắng
- Lớp: (Điền tên lớp của bạn)
- Link repository: (Điền đường dẫn kho GitHub của bạn sau khi đẩy bài)
- Máy đo (CPU, hệ điều hành) và phiên bản Python: AMD64 Family 25 Model 68 Stepping 1, Windows 11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
| :--- | :--- | :--- | :--- | :--- |
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết đơn có head, tail, _size) | enqueue O(1), dequeue O(1), size O(1) | Đảm bảo vào trước ra trước (FIFO), thêm cuối và lấy đầu đều O(1), không phải dồn phần tử | List Python với pop(0) bị loại vì pop(0) phải dịch n - 1 tham chiếu tốn O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue riêng (hang_uu_tien, hang_thuong) kết hợp biến đếm _lien_tiep | goi_xe O(1) | Tách rõ hai luồng xe, dễ áp dụng quy tắc tối đa 3 xe ưu tiên liên tiếp rồi nhường 1 xe thường để tránh đói tài nguyên | Gộp chung một danh sách rồi quét tìm xe ưu tiên tốn O(n) mỗi lần gọi |
| Xe rời hàng chờ (FR-07) | LinkedQueue với phương thức roi_hang(value) | roi_hang O(n), cập nhật head và tail đúng biên | Cho phép xóa node ở đầu, giữa hoặc cuối bằng cách đổi con trỏ mà không cần cấp phát lại vùng nhớ | Dùng mảng tĩnh cố định bị loại vì mỗi lần xóa ở giữa phải dịch toàn bộ phần sau |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List ds_lich kết hợp hai LinkedStack (_lich_su và _lam_lai) | push O(1), pop O(1), clear O(1); chèn/xóa trên ds_lich O(n) | Hoàn tác và làm lại theo đúng quy tắc vào sau ra trước (LIFO); lưu vị trí cũ khi huỷ để khôi phục đúng thứ tự | Dùng hàng đợi FIFO bị loại vì không thể lấy thao tác gần nhất vừa thực hiện |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append O(1), tự bỏ phần tử cũ nhất khi vượt 5 phần tử | Gọn nhẹ, tự động giữ đúng 5 xe gần nhất mà không cần viết thêm điều kiện cắt bỏ | List Python cắt lát ds = ds[-5:] tốn O(k) và phải tạo list mới mỗi lần gọi xe |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá BANG_GIA | tien_sac O(m) với m là số bậc giá (m = 3 nên là O(1)) | Cấu trúc bậc thang có tính lặp tự nhiên: tính bậc đầu tiên rồi gọi đệ quy cho phần kWh còn lại trên các bậc sau | Viết nhiều câu if/elif lồng nhau cứng theo từng ngưỡng khó mở rộng khi bảng giá thêm bậc mới |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
| :--- | :--- | :--- |
| LinkedQueue.enqueue | O(1) | Có sẵn con trỏ tail nên chỉ tạo node mới, nối vào tail.next và dời tail trong thời gian hằng số. |
| LinkedQueue.dequeue | O(1) | Chỉ lấy giá trị ở head, dời head sang head.next và cập nhật tail nếu rỗng. |
| LinkedQueue.roi_hang | O(n) | Trường hợp xấu nhất xe nằm ở cuối hàng hoặc không có nên phải duyệt hết toàn bộ n node từ head. |
| LichSac.huy_lich | O(n) | Phải tìm vị trí biển số bằng index() và xóa bằng pop(vi_tri) làm dịch các phần tử phía sau trên list. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Lấy thao tác từ stack tốn O(1) nhưng chèn lại biển số vào đúng vi_tri bằng ds_lich.insert(vi_tri, bien_so) phải dịch tối đa n phần tử. |
| TramSac.xe_den | O(n) | Trước khi enqueue O(1), phải kiểm tra trùng biển số trên cả hai hàng bằng to_list() nên duyệt qua tổng n xe đang chờ. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra biến _lien_tiep, gọi một lần dequeue() O(1) và thêm vào deque gan_day O(1). |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

           n | list.pop(0) (ms) | LinkedQueue (ms) |   deque (ms)
    --------------------------------------------------------------
        5000 |              1.4 |              0.8 |          0.2
       10000 |              5.3 |              1.5 |          0.3
       20000 |             21.4 |              3.0 |          0.7
       40000 |            146.5 |              6.4 |          1.7

Nhận xét:

Khi n tăng gấp đôi (từ 5.000 lên 10.000 rồi 20.000 và 40.000), thời gian của list.pop(0) tăng xấp xỉ 4 lần mỗi bước (từ 1,4 ms lên 5,3 ms, 21,4 ms và vọt lên 146,5 ms) vì mỗi lần pop(0) phải dịch toàn bộ phần còn lại nên tổng chi phí là O(n^2). Ngược lại, cả LinkedQueue.dequeue() và deque.popleft() đều chỉ tăng khoảng 2 lần mỗi khi n gấp đôi vì mỗi thao tác lấy đầu tốn O(1), tổng chi phí là O(n). Trong hai cách O(n), collections.deque nhanh hơn LinkedQueue khoảng 3 đến 4 lần do được cài đặt tối ưu bằng ngôn ngữ C và tối ưu bộ nhớ đệm CPU, trong khi LinkedQueue phù hợp để học cơ chế con trỏ và hỗ trợ tách node ở giữa. Với hệ thống VoltGo thực tế, nên tuyệt đối tránh list.pop(0) và sử dụng LinkedQueue (khi cần cấu trúc tự cài đặt) hoặc collections.deque cho hàng đợi tốc độ cao.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
| :--- | :--- | :--- | :--- |
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt qua tất cả các phiên và cộng dồn phien["kwh"], trả về 0 khi danh sách rỗng và không sửa dữ liệu gốc. |
| ai_bo_phien_xong | Sai | O(n^2) | Vừa duyệt for vừa gọi ds_phien.remove(phien) làm dịch chỉ số nên bỏ sót phiên "xong" đứng ngay sau phiên vừa xóa; ngoài ra còn làm thay đổi trực tiếp ds_phien gốc và mỗi lần remove tốn O(n). |
| ai_dem_luot | Đúng kết quả nhưng kém hiệu năng | O(n^2) | Trả đúng danh sách (bien_so, so_luot) theo thứ tự xuất hiện đầu tiên, nhưng mỗi vòng lặp tạo lại list kiểm tra trùng và gọi ds_bien_so.count(bs) duyệt lại cả danh sách tốn O(n^2); nên thay bằng dict đếm trong O(n). |
