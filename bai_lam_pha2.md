# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:Hoàng Anh Vũ**
- **Lớp:CNTT4**
- **Link repository:https://github.com/hoanganhvu19052007/HN-K25-CNTT4_CRDL-GT_H01.git**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):ChatGPT**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:https://chatgpt.com/share/6b2b820e-cd00-83ec-ac1a-d107a26006a3**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [X]  roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```


| Trường hợp                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai                                                            |
| ------------------------------------------------------ | --------------------------- | ----------------------------------------------------------------------------- |
| TH1. Hàng rỗng                                       | Đúng                      | Trả về`False`, hàng vẫn rỗng, `head` và `tail` đều là `None`.        |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | Đúng                      | Trả về`True`, xóa hết phần tử, `head` và `tail` đều trở về `None`. |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng                      | `tail` được cập nhật thành BH-222, sau đó thêm BH-444 thành công.  |
| TH4. Mã bảo hành không có trong hàng             | Đúng                      | Trả về`False`, danh sách và số lượng phần tử không thay đổi.      |

### b) Độ phức tạp của roi_hang


| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu) |
| ------------------------------------------------------------------- | ---------------------------- | ------------------ |
| Tìm node có giá trị value                                       | O(n)                         |                    |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         |                    |


|  | Chỉ cần thay đổi một số liên kết`next`và cập nhật`head`,`tail`,`_size`. |
| - | ---------------------------------------------------------------------------------- |


|  | Có thể phải duyệt toàn bộ n node mới tìm thấy hoặc xác định không tồn tại. |
| - | ------------------------------------------------------------------------------------------ |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là O(n), vì vẫn phải duyệt qua các node để tìm mã bảo hành cần xóa. Danh sách liên kết đôi chỉ giúp thao tác gỡ node nhanh và thuận tiện hơn khi đã biết node cần xóa, nhưng không làm giảm thời gian tìm kiếm.(Viết 1-2 câu – xoá dòng này
