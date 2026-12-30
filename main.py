"""Ahamove Batch Import CLI."""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of, normalize


def show_menu():
    """In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Điều khiển menu; dữ liệu nghiệp vụ được xử lý trong nhap_lo.py."""
    stock = make_stock()
    known = set(stock)
    positions = {code: index for index, code in enumerate(stock, start=1)}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, code in enumerate(stock, start=1):
                print("%d. %s" % (index, code))
            print("Có %d mã" % len(stock))

        elif choice == "2":
            try:
                codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                duplicate = first_duplicate(codes)
                if duplicate is None:
                    print("Lô %d mã: không có mã lặp" % len(codes))
                else:
                    first_index, repeated_index = duplicate
                    repeated_code = codes[repeated_index - 1]
                    print(
                        "Lô %d mã: mã thứ %d lặp lại mã thứ %d (%s)"
                        % (len(codes), repeated_index, first_index, repeated_code)
                    )
            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "3":
            try:
                codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                added, skipped = import_batch(stock, known, codes)

                # Chỉ cập nhật vị trí sau khi lô đã được kiểm tra hợp lệ và nhập xong.
                for code in stock:
                    if code not in positions:
                        positions[code] = len(positions) + 1

                print("Đã nhập %d mã, bỏ %d mã trùng" % (added, len(skipped)))
                if skipped:
                    print("Mã bị bỏ: %s" % ", ".join(skipped))
            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "4":
            try:
                raw_code = input("Mã đơn: ")
                code = normalize(raw_code)
                position = position_of(positions, code)
                if position is None:
                    print("Chưa có mã %s" % code)
                else:
                    print("Mã %s ở vị trí %d" % (code, position))
            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "5":
            print("Hệ thống có %d mã. Tạm biệt!" % len(stock))
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
