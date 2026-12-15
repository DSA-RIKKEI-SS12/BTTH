"""Phần 1 (AI-0): bộ kiểm thử đơn vị cho LinkedQueue, LinkedStack và LichSac (FR-04)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("51K-123.45") is False

    try:
        q.dequeue()
        assert False, "Phải báo IndexError khi dequeue hàng đợi rỗng"
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"

    try:
        q.peek()
        assert False, "Phải báo IndexError khi peek hàng đợi rỗng"
    except IndexError as err:
        assert str(err) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_va_lay_het_them_lai():
    q = LinkedQueue()
    q.enqueue("X1")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.head is q.tail
    assert q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi đã lấy hết
    q.enqueue("X2")
    q.enqueue("X3")
    assert q.size() == 2
    assert q.to_list() == ["X2", "X3"]
    assert q.head.value == "X2" and q.tail.value == "X3"


def test_queue_roi_hang_cac_vi_tri_bien():
    # Trường hợp duy nhất 1 phần tử
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Trường hợp phần tử ở cuối, đầu, không tồn tại và trùng lặp (chỉ xoá node đầu tiên)
    for x in ["A", "B", "C", "B"]:
        q.enqueue(x)
    assert q.roi_hang("Z") is False
    assert q.size() == 4

    # Xoá ở đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "B"]
    assert q.head.value == "B" and q.tail.value == "B"

    # Xoá node "B" đầu tiên -> giữ lại node "B" cuối
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B"]
    assert q.head.value == "C" and q.tail.value == "B"

    # Xoá ở cuối -> cập nhật tail về "C"
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C"]
    assert q.head is q.tail and q.tail.value == "C"
    assert q.size() == 1


def test_stack_truong_hop_bien_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    try:
        s.pop()
        assert False, "Phải báo IndexError khi pop ngăn xếp rỗng"
    except IndexError as err:
        assert str(err) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False, "Phải báo IndexError khi peek ngăn xếp rỗng"
    except IndexError as err:
        assert str(err) == "ngăn xếp rỗng"

    s.push(10)
    assert s.size() == 1
    assert s.pop() == 10
    assert s.is_empty() is True

    s.push(20)
    s.push(30)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0
    assert s.head is None


def test_lich_sac_trung_va_khong_ton_tai():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "Phải báo ValueError khi đặt trùng biển số"
    except ValueError as err:
        assert str(err) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_sac_hoan_tac_va_xoa_nhanh_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    # Huỷ phần tử ở cuối và phần tử ở đầu
    assert lich.huy_lich("51K-333.33") is True
    assert lich.huy_lich("51K-111.11") is True
    assert lich.ds_lich == ["51K-222.22"]

    # Hoàn tác 2 lần liên tiếp
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Thao tác mới thành công phải xoá ngăn xếp _lam_lai
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]
