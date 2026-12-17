# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Minh Hiếu
- **Lớp:** CNTT2
- **Link repository:** https://github.com/minhhieu110907/NguyenMinhHieu_B25DTCN240_08.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b239665-76f8-83ec-abaf-b75a502d5344

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

```python
"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    for ma in ["DG-111", "DG-222", "DG-333"]:
        q.enqueue(ma)

    assert q.roi_hang("DG-333") is True
    assert q.to_list() == ["DG-111", "DG-222"]
    assert q.size() == 2
    assert q.tail is not None
    assert q.tail.value == "DG-222"
    assert q.tail.next is None

    # Sau khi xóa tail, enqueue phải nối vào đúng node cuối mới.
    q.enqueue("DG-444")
    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]
    assert q.tail is not None
    assert q.tail.value == "DG-444"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    for ma in ["DG-111", "DG-222", "DG-333"]:
        q.enqueue(ma)

    assert q.roi_hang("DG-111") is True
    assert q.to_list() == ["DG-222", "DG-333"]
    assert q.size() == 2
    assert q.head is not None
    assert q.head.value == "DG-222"
    assert q.tail is not None
    assert q.tail.value == "DG-333"
```


### Kết quả chạy python -m pytest -q test_roi_hang.py

```
PS D:\HN_K25_CNTT2_NguyenMinhHieu_08\starter-kit\cleanpro> python -m pytest -v test_roi_hang.py
======================================================================= test session starts =======================================================================
platform win32 -- Python 3.14.2, pytest-9.1.1, pluggy-1.6.0 -- C:\Python314\python.exe
cachedir: .pytest_cache
rootdir: D:\HN_K25_CNTT2_NguyenMinhHieu_08\starter-kit\cleanpro
plugins: anyio-4.14.1
collected 2 items                                                                                                                                                  

test_roi_hang.py::test_roi_don_giat_cuoi_hang PASSED                                                                                                         [ 50%]
test_roi_hang.py::test_roi_don_giat_dau_hang PASSED                                                                                                          [100%]

======================================================================== 2 passed in 0.06s ========================================================================

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```
PS D:\HN_K25_CNTT2_NguyenMinhHieu_08\starter-kit\cleanpro> python kiem_chung.py
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | - |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | Đúng | - |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng | - |
| TH4. Mã đơn giặt không có trong hàng | Đúng | - |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Duyệt tuần tự từ `head` qua tối đa `n` node trong hàng để tìm node có giá trị khớp `value`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cập nhật lại các con trỏ (`head`, `tail`, `previous.next`) và giảm `_size` trong thời gian hằng số. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp của `roi_hang` vẫn là O(n). Dù danh sách liên kết đôi cho phép gỡ node trong O(1) khi đã có node đó mà không cần biết node đứng trước, bước tìm node có giá trị `value` vẫn phải duyệt tuần tự từ đầu hàng mất O(n).
