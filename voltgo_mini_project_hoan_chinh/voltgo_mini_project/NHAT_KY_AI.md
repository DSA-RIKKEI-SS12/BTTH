# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT / Gemini | [Dán link chia sẻ cuộc hội thoại của bạn vào đây] | Gợi ý khung xử lý ngoại lệ nhập liệu trong `tram_sac.py`, `main.py` và cấu trúc đệ quy cho `tien_sac.py` |
| 2 | ChatGPT / Gemini | [Dán link chia sẻ cuộc hội thoại của bạn vào đây] | Đối chiếu các trường hợp biên của `do_hieu_nang.py` và phản biện `ai_thong_ke.py` |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 25, "trang_thai": "dang_sac"}]` $	o$ `35`; `[]` $	o$ `0` | Tính đúng tổng `kwh`, thời gian chạy tuyến tính $O(n)$ và không làm biến đổi dữ liệu đầu vào. |
| ai_bo_phien_xong | Sửa (viết hàm mới `bo_phien_xong`) | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` | Hàm gốc sửa trực tiếp list đầu vào bằng `.remove()` trong khi đang lặp, khiến phiên `"51K-222.22"` bị bỏ sót và danh sách gốc bị mất dữ liệu. |
| ai_dem_luot | Loại bỏ (hoặc viết lại tối ưu nếu dùng) | `["51K-111.11", "30A-222.22", "51K-111.11"]` $	o$ `[("51K-111.11", 2), ("30A-222.22", 1)]` | Tuy cho kết quả đúng nhưng độ phức tạp $O(n^2)$ do lồng `.count()` và list comprehension bên trong vòng lặp; không có yêu cầu hàm này trong đặc tả nên loại bỏ khỏi luồng chính. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý ban đầu:** Trong `TramSac.xe_den(bien_so_text, pin_text)`, AI gợi ý kiểm tra phần trăm pin bằng `pin = int(pin_text)` và kiểm tra `0 <= pin <= 100`.
- **Lỗi / thiếu sót:**
  1. Nếu truyền giá trị kiểu `bool` (`True`/`False`), `int(True)` trả về `1` nên không báo `ValueError` như yêu cầu.
  2. Trong `main.py` ở chức năng 3 (Xe rời hàng chờ) và chức năng 6 (Huỷ lịch sạc), AI ban đầu in ra `"Lịch sạc: ..."` ngay cả khi biển số nhập vào bị sai định dạng, trái với quy định ở mục 3.2 SRS (*"trừ khi báo Lỗi: Biển số không hợp lệ hoặc Lỗi: Xe đã có lịch sạc"*).
- **Dữ liệu thử làm lộ lỗi:**
  - Gọi `tram.xe_den("51K-123.45", True)` $	o$ lọt qua bước kiểm tra số nguyên.
  - Ở menu chọn `6`, nhập `"abc"` $	o$ nếu không đặt lệnh in `Lịch sạc:` bên trong khối `try` sau `chuan_hoa_bien_so`, chương trình vẫn in kèm danh sách lịch sạc sau dòng báo lỗi.
- **Cách sửa:** Bổ sung kiểm tra `isinstance(pin_text, bool)` trong `tram_sac.py` để ném `ValueError("Pin phải là số nguyên từ 0 đến 100")`, đồng thời đưa dòng `print(f"Lịch sạc: {noi(lich.ds_lich)}")` vào bên trong khối `try` ở các chức năng 5 và 6 của `main.py`.
