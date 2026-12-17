# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Minh Hiếu
- **Lớp:** CNTT2
- **Link repository:** https://github.com/minhhieu110907/NguyenMinhHieu_B25DTCN240_08.git
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):** Python 3.14.2

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_don_giat | O(n)| 1 vòng lặp for(len(ds_don_giat))|
| loc_trung | O(n^2)| not in trong vòng lặp for |
| goi_het | O(n^2) |pop trong vòng lặp while |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X] enqueue
- [X] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X] huy_nhan
- [X] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X] hoan_tac đẩy thao tác vào _lam_lai
- [X] lam_lai
- [X] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.
def tong_kg(ds_kg):
    """Tổng số kg đồ trong list ds_kg, tính bằng đệ quy.
    Ví dụ: tong_kg([5, 3, 8]) trả 16; tong_kg([]) trả 0."""
    if not ds_kg:
        return

    return ds_kg[0] + ds_kg[1:]


def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("CPC") trả True; la_doi_xung("CP") trả False."""
    # SUA_LOI
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])

### b) Mã làm hàm la_doi_xung lỗi

```
la_doi_xung("")
```

### b) Tên lỗi Python báo

```
IndexError: String index out of range

```

### b) Nguyên nhân
Code hiện tại thiếu trường hợp độ dài chuỗi nhỏ hơn 1 nên khi gọi hàm với số kí tự chẵn, sẽ gây ra lỗi IndexError -> Sửa: bổ sung trường hợp len(ma) < 1
-> Code sau khi sửa:

def la_doi_xung(ma):
    """Mã giảm giá đối xứng: đọc xuôi và đọc ngược giống nhau thì trả True, ngược lại trả False.
    Ví dụ: la_doi_xung("CPC") trả True; la_doi_xung("CP") trả False."""
    # SUA_LOI
    if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
