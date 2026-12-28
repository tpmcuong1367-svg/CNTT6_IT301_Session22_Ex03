# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh mục | Lựa chọn 1 (str) | Danh sách sản phẩm và số lượng | Có 0 sản phẩm nếu danh mục rỗng |
| Lọc trong khoảng | Giá từ, giá đến (str chuyển thành int) | Các sản phẩm trong khoảng, tính cả hai đầu | Khoảng ngược báo lỗi; khoảng rỗng in Có 0 sản phẩm |
| Lọc dưới mức giá | Giá (str chuyển thành int) | Các sản phẩm có giá nhỏ hơn mức nhập | Có 0 sản phẩm nếu không tìm thấy |
| Lọc từ mức giá trở lên | Giá (str chuyển thành int) | Các sản phẩm có giá lớn hơn hoặc bằng mức nhập | Có 0 sản phẩm nếu không tìm thấy |
| Gợi ý theo ngân sách | Ngân sách (str chuyển thành int) | Sản phẩm vừa túi tiền nhất và rẻ nhất vượt ngân sách | Không tìm thấy thì in không có |
| Thêm sản phẩm | Giá, mã, tên (str) | Đã thêm mã sản phẩm và vị trí từ 1 | Báo lỗi giá, mã sai, trùng mã hoặc tên sai |
| Thoát | Lựa chọn 5 (str) | Số sản phẩm và lời chào | Lựa chọn sai thì báo không hợp lệ |

- Bẫy 1: Lọc từ 3.990.000 đến 8.990.000 có 5 sản phẩm: NK1002, NK1005, NK1001, NK1004, NK1008.
- Bẫy 2: Giá từ 9.000.000, đến 3.000.000 báo lỗi khoảng giá không hợp lệ. Lọc từ 4.000.000 đến 6.000.000 in Có 0 sản phẩm.
- Bẫy 3: Ngân sách 2.000.000 chỉ có gợi ý vượt ngân sách. Ngân sách 30.000.000 chỉ có gợi ý vừa túi tiền. Danh mục rỗng thì cả hai đều không có.
- Bẫy 4: Thêm NK1009 giá 3.990.000 vào chỉ số 3 (vị trí 4), sau NK1002 và NK1005. Dữ liệu sai thì không thêm.
- Bẫy 5: Dùng bisect và lát cắt, không duyệt danh mục trong các hàm lọc và gợi ý.

## 2. Luồng chương trình và menu phụ

1. Khởi tạo danh mục và tập mã sản phẩm.
2. In menu chính và nhập lựa chọn.
3. Chọn 1: in danh mục.
4. Chọn 2: in menu phụ. Chọn 1 để lọc trong khoảng, 2 để lọc dưới mức giá, 3 để lọc từ mức giá trở lên, 4 để quay lại. Lựa chọn khác báo lỗi.
5. Chọn 3: nhập ngân sách, tìm và in hai sản phẩm gợi ý.
6. Chọn 4: nhập giá, mã, tên; kiểm tra và chèn sản phẩm đúng vị trí.
7. Chọn 5: in số lượng sản phẩm và thoát.
8. Nếu nhập sai thì in lỗi và quay lại menu chính.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

| Truy vấn | Mốc tìm | Kết quả |
|---|---|---|
| Trong khoảng [low, high] | (low,), (high + 1,) | catalog[left:right] |
| Dưới mức price | (price,) | catalog[:pos] |
| Từ mức price trở lên | (price,) | catalog[pos:] |
| Gợi ý theo budget | (budget + 1,) | catalog[pos - 1] và catalog[pos] nếu tồn tại |

Python so sánh tuple từ trái sang phải. Khi phần giá bằng nhau, tuple (giá,) ngắn hơn tuple (giá, mã, tên) nên đứng trước tất cả sản phẩm cùng giá.

| Mốc giá | Chỉ số bisect_left (từ 0) | Sản phẩm tại chỉ số đó |
|---|---:|---|
| 3.990.000 | 1 | NK1002 |
| 4.000.000 | 3 | NK1001 |
| 8.990.000 | 4 | NK1004 |
| 9.000.000 | 6 | NK1003 |

## 4. Mốc "giá đến + 1"

Vì giá là số nguyên, tìm mốc (high + 1,) sẽ cho vị trí ngay sau tất cả sản phẩm có giá nhỏ hơn hoặc bằng high. Lát cắt catalog[left:right] lấy đủ sản phẩm ở hai đầu.

Ví dụ: khoảng 3.990.000 đến 8.990.000 có left = 1, right = 6, lấy catalog[1:6] được 5 sản phẩm.

Nếu dùng bisect_right(catalog, (8990000,)) thì kết quả là 4 vì tuple (8990000,) vẫn nhỏ hơn mọi tuple sản phẩm cùng giá. Khi đó hai sản phẩm giá 8.990.000 bị bỏ sót.

## 5. Big-O

Gọi n là số sản phẩm và k là số sản phẩm trả về.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Lọc theo giá | O(log n + k) | O(k) |
| Gợi ý ngân sách | O(log n) | O(1) |
| Thêm sản phẩm | O(n) | O(1) |

- bisect_left tìm vị trí bằng tìm kiếm nhị phân O(log n).
- Lát cắt tạo list mới gồm k sản phẩm nên mất O(k).
- Gợi ý chỉ tìm vị trí và lấy tối đa hai sản phẩm.
- Thêm sản phẩm kiểm tra mã trong set trung bình O(1), tìm vị trí O(log n), chèn vào list có thể phải dịch O(n) phần tử nên tổng là O(n).
