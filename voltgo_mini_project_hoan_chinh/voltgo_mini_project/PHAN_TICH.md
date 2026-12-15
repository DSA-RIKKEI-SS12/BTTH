# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** [Điền họ tên sinh viên]
- **Lớp:** [Điền mã lớp]
- **Link repository:** [Điền link GitHub repository `[Tên Lớp]_IT301_MiniProject01`]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Linux 4.19.0 (x86_64) – Python 3.10.16

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có con trỏ `head`, `tail` và `_size`) | `enqueue`: $O(1)$<br>`dequeue`: $O(1)$<br>`size`: $O(1)$ | Đảm bảo nguyên tắc vào trước – ra trước (FIFO) và giữ thời gian thêm/lấy ở hai đầu luôn hằng số $O(1)$ mà không cần cấp phát lại vùng nhớ. | `list` của Python: `pop(0)` tốn $O(n)$ do phải dịch chuyển toàn bộ phần tử phía sau về bên trái. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) kèm biến đếm `_lien_tiep` | `goi_xe`: $O(1)$ | Phân tách rõ hai luồng ưu tiên (pin < 20%) và thường ($\ge 20\%$), kết hợp bộ đếm liên tiếp để tránh hiện tượng xe thường bị bỏ đói (starvation) mà vẫn đạt $O(1)$. | Một hàng đợi duy nhất hoặc sắp xếp lại mỗi lần gọi: tốn $O(n)$ hoặc $O(n \log n)$ để tìm xe ưu tiên và dễ làm sai thứ tự FIFO nội bộ. |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` (duyệt tuyến tính bằng 2 con trỏ `truoc` và `hien_tai`) | `roi_hang`: $O(n)$ | Khi xe rời hàng đột xuất ở đầu, giữa hoặc cuối, chỉ cần nối lại liên kết `truoc.next = hien_tai.next` và cập nhật `head`/`tail` mà không làm xáo trộn phần tử khác. | Mảng động (`list.remove`): cũng tốn $O(n)$ nhưng phải sao chép/dịch chuyển nhiều phần tử trong bộ nhớ. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) kết hợp hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `dat_lich`: $O(n)$ (kiểm tra trùng)<br>`huy_lich`: $O(n)$<br>`hoan_tac` / `lam_lai`: $O(1)$ thao tác stack, $O(n)$ chèn/xoá `list` | Ngăn xếp tuân theo LIFO khớp tự nhiên với cơ chế Hoàn tác thao tác gần nhất; lưu kèm chỉ số `vi_tri` khi huỷ giúp khôi phục đúng thứ tự ban đầu. | Lưu bản sao toàn bộ `ds_lich` vào stack sau mỗi bước: tốn $O(n)$ bộ nhớ cho mỗi thao tác thay vì $O(1)$ cho mỗi bản ghi thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` (`gan_day`) | `append`: $O(1)$ | Tự động đẩy phần tử cũ nhất ở đầu ra khi vượt quá 5 phần tử, giữ đúng thứ tự cũ trước – mới sau trong thời gian $O(1)$. | `list` cắt lát (`ds[-5:]` hoặc `pop(0)`): phải quản lý kích thước thủ công và tốn $O(n)$ nếu xoá đầu. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá `bang_gia` (`list` tuple) | `tien_sac`: $O(k)$ với $k$ là số bậc giá | Mỗi lần gọi đệ quy xử lý trọn một bậc giá và truyền phần `kwh` còn lại cho danh sách bậc kế tiếp, mã ngắn gọn và đúng với mọi cấu hình bảng giá. | Vòng lặp / `sum` / `map`: bị cấm theo ràng buộc FR-08 của đặc tả. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Chỉ tạo một `Node` mới và gắn trực tiếp vào sau con trỏ `tail` hiện tại mà không duyệt danh sách. |
| LinkedQueue.dequeue | $O(1)$ | Chỉ lấy giá trị tại `head` và dời `head` sang `head.next` trong số bước cố định. |
| LinkedQueue.roi_hang | $O(n)$ | Trường hợp xấu nhất phải duyệt qua toàn bộ $n$ node từ `head` đến `tail` để tìm biển số cần xoá (hoặc không tìm thấy). |
| LichSac.huy_lich | $O(n)$ | Phải tìm vị trí biển số trong `ds_lich` (`index`) và dời các phần tử phía sau khi `pop(vi_tri)`. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Lấy thao tác từ `_lich_su` mất $O(1)$, nhưng `ds_lich.insert(vi_tri, bien_so)` phải dịch chuyển tối đa $n$ phần tử sang phải. |
| TramSac.xe_den | $O(n)$ | Phải duyệt qua cả hai hàng chờ để kiểm tra biển số trùng lặp trước khi gọi `enqueue` $O(1)$. |
| TramSac.goi_xe | $O(1)$ | Chỉ kiểm tra điều kiện rỗng/biến đếm và thực hiện đúng một lần `dequeue` cùng `deque.append` đều có chi phí $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 32.7 | 12.6 | 1.2
40000 | 136.8 | 23.8 | 2.6
80000 | 543.0 | 50.8 | 4.8
```

Nhận xét: Khi $n$ tăng gấp đôi (từ $20.000 	o 40.000 	o 80.000$), thời gian của `list.pop(0)` tăng khoảng **4 lần** ($32{,}7 	o 136{,}8 	o 543{,}0	ext{ ms}$) vì mỗi lần `pop(0)` tốn $O(n)$, nên lấy hết $n$ phần tử có độ phức tạp $O(n^2)$. Ngược lại, `LinkedQueue` và `deque` chỉ tăng xấp xỉ **2 lần** ($12{,}6 	o 23{,}8 	o 50{,}8	ext{ ms}$ và $1{,}2 	o 2{,}6 	o 4{,}8	ext{ ms}$) do mỗi thao tác lấy đầu là $O(1)$, tổng thời gian tuyến tính $O(n)$. Với hệ thống VoltGo, nên dùng `LinkedQueue` để đáp ứng ràng buộc tự cài đặt cấu trúc dữ liệu của học phần (và `collections.deque` trong thực tế vì được tối ưu bằng ngôn ngữ C nên nhanh hơn ~10 lần so với `LinkedQueue` thuần Python).

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt qua từng phiên sạc đúng 1 lần và cộng dồn giá trị `phien["kwh"]`, trả về tổng chính xác (kể cả danh sách rỗng trả về `0`). |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Vừa duyệt trực tiếp trên `ds_phien` vừa gọi `ds_phien.remove(phien)` làm thay đổi danh sách gốc (vi phạm yêu cầu không sửa đầu vào) và nhảy cóc phần tử khi có hai phiên `"xong"` đứng cạnh nhau. |
| ai_dem_luot | Đúng (nhưng kém hiệu năng) | $O(n^2)$ | Kết quả đúng thứ tự xuất hiện đầu tiên, nhưng mỗi vòng lặp lại tạo list `[cap[0] for cap in ket_qua]` ($O(n)$) và gọi `ds_bien_so.count(bs)` ($O(n)$) khiến tổng độ phức tạp là $O(n^2)$. |
