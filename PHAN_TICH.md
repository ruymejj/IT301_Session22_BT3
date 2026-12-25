# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

Mỗi sản phẩm là bộ `(giá: int, mã: str, tên: str)`. Danh mục là list các bộ đó, luôn xếp theo (giá, mã). Giá nhập là chuỗi, được `check_price` đổi thành số nguyên từ 0 đến 200000000.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Không | Từng dòng `k. mã \| tên \| giá`, rồi `Có <n> sản phẩm` | Danh mục rỗng: `Có 0 sản phẩm` |
| 2.1 Trong khoảng [từ, đến] | Giá từ, giá đến (str → int) | Các sản phẩm có từ ≤ giá ≤ đến, tính cả hai đầu (bẫy 1) | Từ > đến: `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>`. Khoảng rỗng: `Có 0 sản phẩm` (bẫy 2) |
| 2.2 Dưới mức giá | Mức giá (str → int) | Các sản phẩm có giá < mức | Không có sản phẩm nào: `Có 0 sản phẩm` |
| 2.3 Từ mức giá trở lên | Mức giá (str → int) | Các sản phẩm có giá ≥ mức | Không có sản phẩm nào: `Có 0 sản phẩm` |
| 2. Chọn sai cách lọc | Lựa chọn (str) | | `Lỗi: Lựa chọn lọc phải từ 1 đến 4` |
| 3. Gợi ý theo ngân sách | Ngân sách (str → int) | `Vừa túi tiền nhất: …` và `Rẻ nhất vượt ngân sách: …` | Bẫy 3: nhỏ hơn mọi giá thì dòng đầu là `không có`; lớn hơn hoặc bằng giá cao nhất thì dòng sau là `không có`; danh mục rỗng thì cả hai |
| 4. Thêm sản phẩm | Giá, mã, tên (str) | `Đã thêm <mã> ở vị trí <i>` (i tính từ 1). Trong nhóm cùng giá, xếp theo mã (bẫy 4) | `Lỗi:` kèm một trong: giá sai, `Mã sản phẩm phải có dạng NK và 4 chữ số`, `Mã sản phẩm đã có: <mã>`, `Tên sản phẩm phải có từ 1 đến 40 ký tự`. Có lỗi thì không thêm |
| 5. Thoát | Không | `Danh mục có <n> sản phẩm. Tạm biệt!` | |

Mọi giá nhập sai (chữ, số âm, quá 200000000, để trống) đều in `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`.

Với bẫy 5 (100.000 sản phẩm), các hàm lọc và gợi ý chỉ dùng `bisect_left`, lát cắt và truy cập theo chỉ số, không có vòng lặp.

## 2. Luồng chương trình và menu phụ

```
catalog = make_catalog()
codes = tập mã trong catalog
lặp:
    in menu chính, đọc lựa chọn
    1: in toàn bộ danh mục
    2: in menu phụ, đọc cách lọc
         1: đọc giá từ, giá đến -> in_range   -> in danh sách
         2: đọc mức giá         -> below      -> in danh sách
         3: đọc mức giá         -> at_least   -> in danh sách
         4: quay lại
         khác: báo lỗi lựa chọn lọc
    3: đọc ngân sách -> suggest -> in hai dòng gợi ý
    4: đọc giá, mã, tên -> add_product -> in vị trí
    5: thoát vòng lặp
    khác: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
    nếu có ValueError: in "Lỗi: <thông báo>", quay lại menu chính
in số sản phẩm và lời chào
```

Thứ tự kiểm tra trong `add_product`: giá, dạng mã, mã trùng, tên. Chỉ khi tất cả đúng mới chèn vào `catalog` và thêm mã vào `codes`.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

| Truy vấn | Mốc cho `bisect_left` | Kết quả |
|---|---|---|
| `in_range(low, high)` | `(low,)` và `(high + 1,)` | `catalog[start:end]` |
| `below(price)` | `(price,)` | `catalog[:i]` |
| `at_least(price)` | `(price,)` | `catalog[i:]` |
| `suggest(budget)` | `(budget + 1,)` | `catalog[i - 1]` và `catalog[i]` (nếu có) |
| `add_product` | chính bộ `(giá, mã, tên)` | chèn tại `i` |

**Vì sao `(giá,)` đứng trước mọi sản phẩm cùng giá:** Python so sánh bộ theo từng phần tử từ trái sang. `(3990000,)` và `(3990000, "NK1002", …)` có phần tử đầu bằng nhau, sau đó bộ thứ nhất hết phần tử. Bộ ngắn hơn là phần đầu của bộ dài hơn thì được coi là nhỏ hơn.

Vị trí các sản phẩm mẫu (chỉ số từ 0):

| Chỉ số | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Giá | 2.490.000 | 3.990.000 | 3.990.000 | 6.490.000 | 8.990.000 | 8.990.000 | 12.990.000 | 24.990.000 |
| Mã | NK1007 | NK1002 | NK1005 | NK1001 | NK1004 | NK1008 | NK1003 | NK1006 |

| Giá x | `bisect_left((x,))` | `bisect_left((x + 1,))` |
|---|---|---|
| 3.990.000 | 1 | 3 |
| 4.000.000 | 3 | 3 |
| 8.990.000 | 4 | 6 |
| 9.000.000 | 6 | 6 |

Ví dụ khoảng 3.990.000 đến 8.990.000 là `catalog[1:6]`, đủ 5 sản phẩm.

## 4. Mốc "giá đến + 1"

Cần vị trí ngay **sau** sản phẩm cuối cùng có giá bằng `high`. Giá là số nguyên nên không có giá nào nằm giữa `high` và `high + 1`. Vì vậy `(high + 1,)` đứng sau mọi sản phẩm có giá ≤ `high` và trước mọi sản phẩm có giá > `high`.

`bisect_right(catalog, (high,))` sai vì danh mục không có phần tử nào bằng đúng bộ một phần tử `(high,)`. Khi đó `bisect_right` trả cùng vị trí với `bisect_left`, tức là đứng **trước** nhóm giá `high`, nên cả nhóm này bị loại. Ví dụ `bisect_right(catalog, (8990000,))` là 4, làm mất NK1004 và NK1008.

## 5. Big-O

Với n là số sản phẩm và k là số sản phẩm trong kết quả:

| Thao tác | Độ phức tạp | Lý do |
|---|---|---|
| `in_range`, `below`, `at_least` | O(log n + k) | Tìm nhị phân O(log n), sao chép lát cắt O(k). Xấu nhất k = n là O(n) |
| `suggest` | O(log n) | Một lần tìm nhị phân, lấy theo chỉ số O(1) |
| `add_product` | O(n) | Kiểm tra mã trùng trong set trung bình O(1), tìm vị trí O(log n), `list.insert` phải dời phần tử O(n) |
