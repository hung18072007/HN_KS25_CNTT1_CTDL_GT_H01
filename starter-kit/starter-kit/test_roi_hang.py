"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")
    q.enqueue("DG-333")

    assert q.roi_hang("DG-333") is True
    q.enqueue("DG-444")

    assert q.to_list() == ["DG-111", "DG-222", "DG-444"]


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-111")
    q.enqueue("DG-222")

    assert q.roi_hang("DG-111") is True
    assert q.dequeue() == "DG-222"
