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
        low_text = input("Giá từ: ")
        high_text = input("Giá đến: ")
        low = check_price(low_text)
        high = check_price(high_text)
        show_rows(in_range(catalog, low, high))
    elif choice == "2":
        price = check_price(input("Mức giá: "))
        show_rows(below(catalog, price))
    elif choice == "3":
        price = check_price(input("Mức giá: "))
        show_rows(at_least(catalog, price))
    elif choice != "4":
        raise ValueError("Lựa chọn lọc phải từ 1 đến 4")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = set()
    for product in catalog:
        codes.add(product[1])

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_rows(catalog)
            elif choice == "2":
                filter_menu(catalog)
            elif choice == "3":
                budget = check_price(input("Ngân sách: "))
                best, next_product = suggest(catalog, budget)
                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(f"Vừa túi tiền nhất: {best[1]} | {best[2]} | {money(best[0])}")
                if next_product is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(f"Rẻ nhất vượt ngân sách: {next_product[1]} | {next_product[2]} | {money(next_product[0])}")
            elif choice == "4":
                price = input("Giá: ")
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                product, pos = add_product(catalog, codes, price, code, name)
                print(f"Đã thêm {product[1]} ở vị trí {pos + 1}")
            elif choice == "5":
                print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
