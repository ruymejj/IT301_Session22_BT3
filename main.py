"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    print("1. Trong khoảng giá")
    print("2. Dưới mức giá")
    print("3. Từ mức giá trở lên")
    print("4. Quay lại")
    choice = input("Chọn cách lọc (1-4): ").strip()
    if choice == "1":
        # Kiểm tra từng giá ngay khi nhập
        low = check_price(input("Giá từ: "))
        high = check_price(input("Giá đến: "))
        show_rows(in_range(catalog, low, high))
    elif choice == "2":
        show_rows(below(catalog, check_price(input("Mức giá: "))))
    elif choice == "3":
        show_rows(at_least(catalog, check_price(input("Mức giá: "))))
    elif choice != "4":
        raise ValueError("Lựa chọn lọc phải từ 1 đến 4")


def show_suggestion(catalog):
    """In hai dòng gợi ý theo ngân sách."""
    budget = check_price(input("Ngân sách: "))
    best, next_item = suggest(catalog, budget)
    labels = ("Vừa túi tiền nhất", "Rẻ nhất vượt ngân sách")
    for label, item in zip(labels, (best, next_item)):
        if item is None:
            print(label + ": không có")
        else:
            price, code, name = item
            print("%s: %s | %s | %s" % (label, code, name, money(price)))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {code for _, code, _ in catalog}
    while True:
        try:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_rows(catalog)
            elif choice == "2":
                filter_menu(catalog)
            elif choice == "3":
                show_suggestion(catalog)
            elif choice == "4":
                price_text = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                item, index = add_product(catalog, codes, price_text, code, name)
                print("Đã thêm %s ở vị trí %d" % (item[1], index + 1))
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi:", error)
        except (EOFError, KeyboardInterrupt):
            # Hết dữ liệu nhập hoặc bấm Ctrl+C: thoát êm
            print()
            break
    print("Danh mục có %d sản phẩm. Tạm biệt!" % len(catalog))


if __name__ == "__main__":
    main()
