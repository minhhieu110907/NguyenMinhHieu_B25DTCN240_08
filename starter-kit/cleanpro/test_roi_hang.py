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
