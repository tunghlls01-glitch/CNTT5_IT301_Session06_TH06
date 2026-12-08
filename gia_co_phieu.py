"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]

def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    try:
        gia = int(text)
        if 1000 <= gia <= 10000000:
            prices.append(gia)
            return len(prices)
    except ValueError:
        raise ValueError ("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    raise ValueError ("Giá phải là số nguyên từ 1.000 đến 10.000.000")


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if len(prices) == 0:
        return [], None
    gia_gan_nhat = prices[-k:]
    gia_thuc_te = sum(gia_gan_nhat) // len(gia_gan_nhat)
    return gia_gan_nhat, gia_thuc_te

def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2 :
        return None
    min_prices = prices[0]
    lai_tot_nhat = 0
    vi_tri_mua = 0
    ket_qua = None
    for i in range(1, len(prices)):
        lai = prices[i] - min_prices
        if lai > lai_tot_nhat:
            ket_qua = vi_tri_mua + 1, i + 1, lai 
            lai_tot_nhat = lai
        if prices[i] < min_prices:
           min_prices = prices[i]
           vi_tri_mua = i
    return ket_qua

def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    ket_qua = []
    for n in sizes:
        prices = make_big_prices(n)
        tong_giay = timeit.timeit(lambda: best_trade(prices=prices), number=number)
        mili_giay = (tong_giay / number) * 1000
        so_byte = sys.getsizeof(prices)
        ket_qua.append((n, mili_giay, so_byte))
    return ket_qua
