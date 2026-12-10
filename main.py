"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            # Menu phụ: xem toàn bộ hoặc xem một trang 3 khách
            print("1. Toàn bộ  2. Một trang 3 khách")
            view_choice = input("Chọn cách xem: ").strip()
            if view_choice == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif view_choice == "2":
                try:
                    if customers.count() == 0:
                        page(customers, "")
                    else:
                        start_text = input("Từ vị trí: ")
                        items = page(customers, start_text)
                        for position, code in items:
                            print(f"{position}. {code}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            # Khách đặt cọc mới (thêm cuối danh sách)
            code_text = input("Mã khách: ")
            try:
                code, position = deposit(customers, code_text)
                print(f"Đã nhận cọc của {code}, vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Chèn khách ưu tiên vào vị trí chỉ định
            code_text = input("Mã khách: ")
            position_text = input("Vị trí chèn: ")
            try:
                code, position = prioritize(customers, code_text, position_text)
                print(f"Đã chèn {code} vào vị trí {position}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            # Hủy suất đặt cọc theo vị trí
            try:
                if customers.count() == 0:
                    cancel_at(customers, "")
                else:
                    position_text = input("Vị trí hủy: ")
                    code, position = cancel_at(customers, position_text)
                    print(f"Đã hủy suất của {code} (vị trí {position}).")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
