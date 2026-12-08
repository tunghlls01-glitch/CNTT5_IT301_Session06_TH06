"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while(True):
        show_menu()
        choice = input("Mời bạn nhập lựa chọn: ")
        match(choice):
            case "1":
                text = input("Giá đóng cửa (đồng): ").strip()
                try:
                    so_phien = add_price(prices, text)
                    print(f"Đã thêm phiên {so_phien}.")
                except ValueError as loi:
                    print(f"Lỗi: {loi}")
            case "2":
                try:
                    k = int(input("Số phiên: "))   
                    if k <= 0:
                        raise ValueError
                except ValueError:
                    print("Lỗi: Số phiên phải là số nguyên dương")
                    continue
                ds_gan_nhat, gia_tb = recent_average(prices, k)
                chuoi_gia = ", ".join(money(gia) for gia in ds_gan_nhat)
                print(chuoi_gia)
                print(f"Trung bình {len(ds_gan_nhat)} phiên: {money(gia_tb)}")
            case "3":
                ket_qua = best_trade(prices=prices)
                if ket_qua is None:
                    print("Không có cách mua bán nào có lãi.")
                else:
                    phien_mua, phien_ban, lai = ket_qua
                    print(f"Mua phiên {phien_mua}, bán phiên {phien_ban}: lãi {money(lai)} mỗi cổ phiếu.")
            case "4":
                ket_qua = benchmark(SIZES)
                print("n | best_trade (ms) | getsizeof list giá (byte)")

                thoi_gian_truoc = None
                for n, mili_giay, so_byte in ket_qua:
                    chuoi_thoi_gian = f"{mili_giay:.2f}"

                    if thoi_gian_truoc is not None:
                        ti_le = mili_giay / thoi_gian_truoc
                        chuoi_thoi_gian += f" (x{ti_le:.1f})"

                    print(f"{n} | {chuoi_thoi_gian} | {so_byte}")
                    thoi_gian_truoc = mili_giay
            case "5":
                print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()
