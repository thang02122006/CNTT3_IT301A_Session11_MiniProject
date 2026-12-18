"""Phần 1 (AI-0): bộ kiểm thử tự viết phủ các trường hợp biên cho VoltGo Station."""
import ast
import inspect
import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het
from ai_thong_ke import ai_tong_kwh, ai_bo_phien_xong, ai_dem_luot, bo_phien_xong


# ---------- Kiểm thử LinkedQueue ----------
def test_queue_rong_va_mot_phan_tu():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0 and q.to_list() == []
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.peek()

    q.enqueue("X1")
    assert q.head is q.tail and q.size() == 1 and q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.head is None and q.tail is None and q.size() == 0

    # Thêm lại sau khi hàng đã rỗng
    q.enqueue("X2")
    assert q.head is q.tail and q.to_list() == ["X2"]


def test_queue_roi_hang_cac_bien():
    q = LinkedQueue()
    assert q.roi_hang("A") is False

    # Rời hàng khi chỉ có 1 phần tử
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.head is None and q.tail is None and q.size() == 0

    # Rời hàng trúng đầu, giữa, cuối và không có
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("Z") is False and q.size() == 4
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D"] and q.size() == 3
    assert q.roi_hang("D") is True and q.tail.value == "C" and q.size() == 2

    # Thêm mới sau khi xóa tail phải nối đúng vào sau C
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "E"] and q.tail.value == "E" and q.size() == 3


# ---------- Kiểm thử LinkedStack ----------
def test_stack_rong_va_clear():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()

    s.push("A")
    s.push("B")
    assert s.size() == 2 and s.peek() == "B"
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None

    s.push("C")
    assert s.pop() == "C" and s.is_empty()


# ---------- Kiểm thử LichSac ----------
def test_lich_trung_va_hoan_tac_nhieu_buoc():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("51K-111.11")

    # Huỷ xe đầu rồi hoàn tác, sau đó đặt lịch mới phải xoá stack làm lại
    assert lich.huy_lich("51K-111.11") is True
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]

    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Hoàn tác lần lượt rồi làm lại lần lượt
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() == "51K-222.22"
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]


# ---------- Kiểm thử TramSac ----------
def test_tram_luan_phien_3_uu_tien_1_thuong_va_gan_day():
    tram = TramSac()
    # Kiểm tra biên pin: 19 vào ưu tiên, 20 vào thường
    assert tram.xe_den("51K-001.01", "0") == ("uu_tien", "51K-001.01")
    assert tram.xe_den("51K-002.02", "19") == ("uu_tien", "51K-002.02")
    assert tram.xe_den("51K-003.03", "10") == ("uu_tien", "51K-003.03")
    assert tram.xe_den("51K-004.04", "5") == ("uu_tien", "51K-004.04")
    assert tram.xe_den("30A-001.01", "20") == ("thuong", "30A-001.01")
    assert tram.xe_den("30A-002.02", "100") == ("thuong", "30A-002.02")
    assert tram.so_xe_cho() == (4, 2)

    # 3 xe ưu tiên liên tiếp, lượt 4 bắt buộc gọi xe thường
    thu_tu = [tram.goi_xe() for _ in range(6)]
    assert thu_tu == [
        "51K-001.01", "51K-002.02", "51K-003.03",
        "30A-001.01",
        "51K-004.04", "30A-002.02",
    ]
    # gan_day chỉ giữ tối đa 5 xe gần nhất
    assert list(tram.gan_day) == [
        "51K-002.02", "51K-003.03", "30A-001.01", "51K-004.04", "30A-002.02"
    ]


def test_tram_du_lieu_sai_va_roi_hang():
    tram = TramSac()
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        tram.xe_den("51K12345", "10")
    for pin_sai in ["-1", "101", "abc", "15.5", ""]:
        with pytest.raises(ValueError, match="Pin phải là số nguyên từ 0 đến 100"):
            tram.xe_den("51K-123.45", pin_sai)

    tram.xe_den("51K-123.45", "10")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        tram.xe_den("51k-123.45", "90")

    assert tram.roi_hang(" 51k-123.45 ") is True
    assert tram.roi_hang("51K-123.45") is False
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        tram.roi_hang("SAI")


# ---------- Kiểm thử tien_sac (đệ quy) ----------
def test_tien_sac_cac_moc_va_khong_vong_lap():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 10 * 3500 + 20 * 4000
    assert tien_sac(35) == 137500
    assert dinh_dang_tien(137500) == "137.500đ"
    with pytest.raises(ValueError):
        tien_sac(-5)

    # Kiểm tra tien_sac không dùng vòng lặp / comprehension
    tree = ast.parse(inspect.getsource(tien_sac))
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.For, ast.While, ast.ListComp, ast.GeneratorExp))


# ---------- Kiểm thử ai_thong_ke & bo_phien_xong ----------
def test_bo_phien_xong_hai_phien_xong_lien_nhau():
    ds_goc = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"},
        {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"},
    ]
    ban_sao = [dict(p) for p in ds_goc]
    kq = bo_phien_xong(ds_goc)
    assert [p["bien_so"] for p in kq] == ["51K-333.33"]
    assert ds_goc == ban_sao  # không làm thay đổi danh sách gốc

    # Chứng minh ai_bo_phien_xong bị lỗi bỏ sót phiên thứ 2
    ds_thu_ai = [dict(p) for p in ban_sao]
    kq_ai = ai_bo_phien_xong(ds_thu_ai)
    assert len(kq_ai) == 2  # còn sót 51K-222.22 dù trang_thai == "xong"!

    assert ai_tong_kwh(ban_sao) == 45
    assert ai_dem_luot(["A", "B", "A"]) == [("A", 2), ("B", 1)]


# ---------- Kiểm thử do_hieu_nang ----------
def test_do_goi_het():
    kq = do_goi_het([100, 200])
    assert len(kq) == 2
    for n, ms_l, ms_lk, ms_dq in kq:
        assert n in (100, 200)
        assert ms_l >= 0 and ms_lk >= 0 and ms_dq >= 0
