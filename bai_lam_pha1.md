# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Hoàng Anh Vũ**
- **Lớp: CNTT4**
- **Link repository:https://github.com/hoanganhvu19052007/HN-K25-CNTT4_CRDL-GT_H01.git**
- **Hệ điều hành (Windows/macOS): Window**
- **Phiên bản Python (gõ `python --version`):Python 3.15.2**

## 4.1. Phân tích độ phức tạp


| Hàm      | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                              |
| --------- | --------------------------------------- | --------------------------------------------------------------------------------------------------------------- |
| tim_may   | O(n)                                    | vì dùng vòng lặp for duyệt toàn bộ phần tử i trong danh sách máy để tìm mã bảo hành            |
| loc_trung | O(n)                                    | dùng vòng lặp for duyệt toàn bộ phần tử may trong danh sách máy để tìm mã bả hành bị trùng    |
| goi_het   | không có                              | vì gọi lần lượt các phần tử của máy từ vị trí 0 nên độ phức tạp của thời gian chỉ là O(1) |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X]  huy_bao_hanh
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
(Ghi mã đã thử vào đây – xoá dòng này)

```

### b) Tên lỗi Python báo

```text
(Dán dòng lỗi cuối cùng vào đây – xoá dòng này)

```

### b) Nguyên nhân

(Viết 1-2 câu – xoá dòng này)
