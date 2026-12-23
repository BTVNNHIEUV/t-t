# BÀI LÀM PHA 1 – HACKATHON 02 (TECHCARE)

- **Mã đề:** H02
- **Họ tên: Nguyễn Khánh Hoàng**
- **Lớp: CNTT04**
- **Link repository: https://github.com/BTVNNHIEUV/take3**
- **Hệ điều hành (Windows/macOS): Windows 11**
- **Phiên bản Python (gõ `python --version`): Python 3.10.12**

## Câu 1. Phân tích độ phức tạp thuật toán


| Hàm              | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
| ----------------- | --------------------------------------- | ------------------ |
| tim_yeu_cau       | O(n)                                    | Sử dụng vòng lặp duyệt tối đa n phần tử trong danh sách |
| dem_yeu_cau_trung | O(n^2)                                  | Sử dụng hai vòng lặp lồng nhau duyệt qua các cặp phần tử |
| kiem_tra_tat_ca   | O(n)                                    | Duyệt qua từng phần tử trong danh sách trong trường hợp xấu nhất |

## Câu 2. Cài đặt hàng đợi bằng danh sách liên kết đơn

> Chấm trực tiếp trên file `techcare/hang_doi.py`. Đánh dấu `[x]` vào các mục đã hoàn thành.

- [x]  enqueue
- [x]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x]  size

## Câu 3. Quản lý yêu cầu với chức năng Hoàn tác

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x]  them_yeu_cau
- [x]  xoa_yeu_cau
- [x]  hoan_tac

## Câu 4. Chức năng Làm lại

> Chấm trực tiếp trên file `techcare/quan_ly_yeu_cau.py`.

- [x]  hoan_tac đẩy thao tác vào _lam_lai
- [x]  lam_lai
- [x]  them_yeu_cau, xoa_yeu_cau xoá hết _lam_lai khi có thao tác mới

## Câu 5. Bài toán đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file `techcare/de_quy.py`.

- [x]  tong_chi_phi
- [x]  la_doi_xung (đã sửa trường hợp cơ sở)

### b) Chuỗi gây lỗi

```text
"a"
```

### b) Tên lỗi Python báo

```text
RecursionError: maximum recursion depth exceeded
```

### b) Nguyên nhân

Chuỗi có độ dài lẻ khiến hàm đệ quy gọi mãi với slice rỗng mà không dừng lại