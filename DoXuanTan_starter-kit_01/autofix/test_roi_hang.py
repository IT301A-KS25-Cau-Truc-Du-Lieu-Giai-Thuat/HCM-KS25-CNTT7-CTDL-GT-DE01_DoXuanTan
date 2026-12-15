from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    hang_cho = LinkedQueue()

    hang_cho.enqueue("A")
    hang_cho.enqueue("B")
    hang_cho.enqueue("C")

    # Cho ô tô cuối hàng rời hàng
    ket_qua = hang_cho.roi_hang("C")

    assert ket_qua == True

    # Thêm ô tô mới
    hang_cho.enqueue("D")

    assert hang_cho.dequeue() == "A"
    assert hang_cho.dequeue() == "B"
    assert hang_cho.dequeue() == "D"


def test_roi_o_to_dau_hang():
    hang_cho = LinkedQueue()

    hang_cho.enqueue("A")
    hang_cho.enqueue("B")
    hang_cho.enqueue("C")

    # Cho ô tô đầu hàng rời hàng
    ket_qua = hang_cho.roi_hang("A")

    assert ket_qua == True

    assert hang_cho.dequeue() == "B"
    assert hang_cho.dequeue() == "C"