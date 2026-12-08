# Phân tích và thiết kế chương trình giá cổ phiếu SSI

## 1. Đầu vào và đầu ra

| Chức năng | Dữ liệu nhập | Kết quả theo đề | Trường hợp đặc biệt |
|---|---|---|---|
| 1. Thêm giá | Chuỗi nhập từ bàn phím. Giá sau khi đổi phải là số nguyên từ 1.000 đến 10.000.000 đồng. | Thêm giá vào cuối danh sách và in số phiên hiện có, ví dụ `Đã thêm phiên 11.` | Nếu giá ngoài khoảng hoặc không đổi được sang số nguyên, in `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000`. Danh sách giữ nguyên. |
| 2. Xem các phiên gần nhất | Số nguyên dương `k` và danh sách giá hiện có. | In các giá của `k` phiên gần nhất theo thứ tự, rồi in giá trung bình làm tròn xuống. | Nếu `k` lớn hơn số phiên, lấy toàn bộ và chia theo số phiên thực tế. Danh sách rỗng thì hàm trả `([], None)`. Nếu nhập sai `k`, in `Lỗi: Số phiên phải là số nguyên dương`. |
| 3. Tìm giao dịch lãi nhất | Danh sách giá hiện có. | Trả bộ gồm phiên mua, phiên bán và số tiền lãi. Danh sách mẫu cho `(4, 10, 8100)`. | Khi cùng lãi, chọn phiên bán sớm nhất rồi đến phiên mua sớm nhất. Nếu có ít hơn hai phiên hoặc không có lãi dương, hàm trả `None` và menu in `Không có cách mua bán nào có lãi.` |
| 4. Đo hiệu năng | Ba kích thước 50.000, 100.000 và 200.000 phiên. | In kích thước, số mili giây cho một lần chạy và số byte của danh sách giá. Từ dòng thứ hai, in tỷ lệ thời gian so với dòng trước. | Với 500.000 phiên, kiểm tra riêng cho thấy `best_trade` chạy dưới 1 giây. |
| 5. Thoát | Lựa chọn `5`. | In `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` rồi dừng. | Nếu chọn ngoài 1–5, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

## 2. Luồng chương trình

1. Gọi `make_prices()` một lần để tạo danh sách 10 phiên mẫu.
2. Hiện menu và đọc lựa chọn.
3. Mục 1 thêm vào danh sách đang có. Mục 2 lấy giá gần nhất rồi tính trung bình. Mục 3 tìm cặp mua bán lãi nhất. Mục 4 tạo các danh sách giá giả lập để đo.
4. Sau khi xử lý xong một mục hoặc báo lỗi nhập liệu, hiện lại menu. Khi người dùng chọn 5 thì kết thúc vòng lặp.

## 3. Thử mọi cặp và một lượt duyệt

Cách thử mọi cặp xét mỗi phiên bán cùng tất cả phiên mua trước nó. Cách một lượt chỉ cần nhớ giá mua thấp nhất đã gặp. Ở mỗi phiên, tính lãi nếu bán trước, rồi mới xét phiên hiện tại làm phiên mua cho các lượt sau.

| Cách | Số phép so sánh | Big-O thời gian | Ước tính với 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | Xét `n(n - 1) / 2` cặp, khoảng 124.999.750.000 cặp. Mỗi cặp cần một hoặc hai phép so sánh lãi. | `O(n²)` | Khoảng 3,5 giờ. |
| Một lượt | Với mỗi phiên từ phiên 2, so sánh lãi và giá mua thấp nhất. Tổng cộng `2 × (n - 1)` phép so sánh trong vòng lặp. | `O(n)` | Ước tính 56,9 ms. Đo trực tiếp được 44,1 ms. |

Cách thử mọi cặp được đo với 2.000 phiên, trung bình khoảng 0,200 giây/lần. Ước tính cho 500.000 phiên dựa vào tỷ lệ số cặp. Với cách một lượt, lấy thời gian ở 200.000 phiên nhân khoảng 2,5. Hàm `best_trade` chỉ giữ vài biến nên bộ nhớ phụ là `O(1)`.

### Chạy tay trên 10 phiên mẫu

| Phiên | Giá (đồng) | Phiên có giá thấp nhất đến đây | Lãi tốt nhất sau phiên (đồng) |
|---|---:|---|---:|
| 1 | 97.500 | Phiên 1, giá 97.500 | 0 |
| 2 | 98.200 | Phiên 1, giá 97.500 | 700 |
| 3 | 96.800 | Phiên 3, giá 96.800 | 700 |
| 4 | 95.400 | Phiên 4, giá 95.400 | 700 |
| 5 | 99.100 | Phiên 4, giá 95.400 | 3.700 |
| 6 | 101.300 | Phiên 4, giá 95.400 | 5.900 |
| 7 | 100.200 | Phiên 4, giá 95.400 | 5.900 |
| 8 | 102.800 | Phiên 4, giá 95.400 | 7.400 |
| 9 | 101.900 | Phiên 4, giá 95.400 | 7.400 |
| 10 | 103.500 | Phiên 4, giá 95.400 | 8.100 |

Kết quả là mua phiên 4 giá 95.400 đồng, bán phiên 10 giá 103.500 đồng và lãi 8.100 đồng.

## 4. Số đo trên máy

Máy đo dùng Intel Core i7-13620H, Windows 11 và Python 3.12.10. Mỗi thời gian trong bảng là số trung bình của 5 lần chạy `best_trade` trên danh sách đã tạo sẵn.

| Số phiên | Thời gian `best_trade` (ms) | `getsizeof` (byte) | Tỷ lệ thời gian | Tỷ lệ số byte |
|---:|---:|---:|---:|---:|
| 50.000 | 4,27 | 444.376 | — | — |
| 100.000 | 8,63 | 800.984 | 2,02 lần | 1,80 lần |
| 200.000 | 22,77 | 1.624.056 | 2,64 lần | 2,03 lần |

Hai cột tỷ lệ lấy số của dòng hiện tại chia cho dòng trước. Thời gian có thể dao động giữa các lần đo. `sys.getsizeof` chỉ tính bộ nhớ của danh sách và các ô dùng để giữ phần tử. Bộ nhớ của từng số nguyên nằm bên ngoài con số này.
