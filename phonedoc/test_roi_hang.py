"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue."""

from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    q = LinkedQueue()

    # Thêm 3 máy vào hàng đợi
    q.enqueue("BH001")
    q.enqueue("BH002")
    q.enqueue("BH003")

    # Xóa máy cuối hàng
    ket_qua = q.roi_hang("BH003")

    # Kiểm tra kết quả xóa
    assert ket_qua == True

    # Kiểm tra các máy còn lại
    assert q.to_list() == ["BH001", "BH002"]

    # Kiểm tra số lượng phần tử
    assert q.size() == 2

    # Kiểm tra tail đã được cập nhật
    assert q.tail.value == "BH002"

    # Kiểm tra enqueue vẫn hoạt động
    q.enqueue("BH004")
    assert q.to_list() == ["BH001", "BH002", "BH004"]


def test_roi_may_dau_hang():
    q = LinkedQueue()

    # Thêm 3 máy vào hàng đợi
    q.enqueue("BH001")
    q.enqueue("BH002")
    q.enqueue("BH003")

    # Xóa máy đầu hàng
    ket_qua = q.roi_hang("BH001")

    # Kiểm tra kết quả xóa
    assert ket_qua == True

    # Kiểm tra head đã được cập nhật
    assert q.head.value == "BH002"

    # Kiểm tra các máy còn lại
    assert q.to_list() == ["BH002", "BH003"]

    # Kiểm tra số lượng phần tử
    assert q.size() == 2

    # Kiểm tra dequeue vẫn hoạt động
    assert q.dequeue() == "BH002"
    assert q.to_list() == ["BH003"]
