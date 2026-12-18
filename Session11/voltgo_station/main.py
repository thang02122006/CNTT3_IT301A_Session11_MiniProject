"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            chon = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break

        if chon == "1":
            bien_so_text = input("Biển số xe: ")
            pin_text = input("Mức pin (%): ")
            try:
                loai_hang, bien_so = tram.xe_den(bien_so_text, pin_text)
                ten_hang = "ưu tiên" if loai_hang == "uu_tien" else "thường"
                print(f"Đã xếp {bien_so} vào hàng {ten_hang}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif chon == "2":
            bien_so = tram.goi_xe()
            if bien_so is None:
                print("Không có xe nào trong hàng chờ.")
            else:
                print(f"Mời xe {bien_so} vào trụ sạc.")

        elif chon == "3":
            bien_so_text = input("Biển số xe rời hàng: ")
            try:
                bien_so = chuan_hoa_bien_so(bien_so_text)
                if tram.roi_hang(bien_so):
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else:
                    print(f"Không có xe {bien_so} trong hàng chờ.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif chon == "4":
            so_ut, so_th = tram.so_xe_cho()
            print(f"Ưu tiên ({so_ut}): {noi(tram.hang_uu_tien.to_list())}")
            print(f"Thường ({so_th}): {noi(tram.hang_thuong.to_list())}")
            print(f"5 xe vừa gọi: {noi(list(tram.gan_day))}")

        elif chon == "5":
            bien_so_text = input("Biển số đặt lịch: ")
            try:
                bien_so = chuan_hoa_bien_so(bien_so_text)
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif chon == "6":
            bien_so_text = input("Biển số huỷ lịch: ")
            try:
                bien_so = chuan_hoa_bien_so(bien_so_text)
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch cho {bien_so}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                else:
                    print(f"Không có lịch sạc của {bien_so}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif chon == "7":
            bien_so = lich.hoan_tac()
            if bien_so is None:
                print("Không có thao tác nào để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif chon == "8":
            bien_so = lich.lam_lai()
            if bien_so is None:
                print("Không có thao tác nào để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

        elif chon == "9":
            kwh_text = input("Số kWh đã sạc: ").strip()
            try:
                kwh = int(kwh_text)
                so_tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}")
            except ValueError:
                print("Lỗi: Số kWh phải là số nguyên không âm")

        elif chon == "10":
            cac_n = [5000, 10000, 20000, 40000]
            ket_qua = do_goi_het(cac_n)
            print(f"{'n':>8} | {'list.pop(0) (ms)':>16} | {'LinkedQueue (ms)':>16} | {'deque (ms)':>12}")
            print("-" * 62)
            for n, ms_list, ms_linked, ms_deque in ket_qua:
                print(f"{n:>8} | {ms_list:>16.1f} | {ms_linked:>16.1f} | {ms_deque:>12.1f}")

        elif chon == "0":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        print()


if __name__ == "__main__":
    main()
