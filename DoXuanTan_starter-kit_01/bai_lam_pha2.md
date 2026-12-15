# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên: Đỗ Xuân Tân
- **Lớp:HCM-KS25-CNTT7
- **Link repository:https://github.com/IT301A-KS25-Cau-Truc-Du-Lieu-Giai-Thuat/HCM-KS25-CNTT7-CTDL-GT-DE01_DoXuanTan/tree/main/DoXuanTan_starter-kit_01
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://share.gemini.google/n6MeWxX7lCSI

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
### 4.8. Kiểm chứng và phân tích

**a) Kết quả kiểm chứng**

TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True

TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True

TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False

TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False

**Kết luận:** Cả 4 trường hợp kiểm chứng đều Đúng so với yêu cầu mục 4.6.

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng | Đúng | Không có |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng | Không có |
| TH4. Mã phiếu sửa không có trong hàng | Đúng | Không có |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Có thể phải duyệt toàn bộ n node để tìm giá trị cần xóa hoặc xác định giá trị không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi các con trỏ next, head, tail và cập nhật _size, không cần duyệt thêm. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp tổng thể vẫn là O(n). Danh sách liên kết đôi giúp gỡ node trong O(1) nhờ có thêm con trỏ prev, nhưng bước tìm node theo giá trị vẫn mất O(n) trong trường hợp xấu nhất.