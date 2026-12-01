"""Chương trình menu dòng lệnh bảng doanh số TGDĐ. Chạy: python main.py"""
from doanh_so import (make_staff, format_staff, add_sales, remove_staff, ranking, best_and_worst,
                      count_kpi, average_sales)

EMPTY = "Chưa có nhân viên nào."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def print_rows(rows):
    """In mỗi nhân viên một dòng có số thứ tự."""
    for index, employee in enumerate(rows, start=1):
        print(f"{index}. {format_staff(employee)}")


def view_menu(staff):
    """Chức năng 1, menu phụ: 1 theo thứ tự trong bảng, 2 xếp hạng doanh số giảm dần."""
    if not staff:
        print(EMPTY)
        return
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()
    if sub_choice == "1":
        print_rows(staff)
    elif sub_choice == "2":
        print_rows(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    """Chức năng 2, menu phụ: 1 cộng doanh số đơn mới, 2 xóa nhân viên nghỉ việc."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()
    if sub_choice == "1":
        code = input("Mã nhân viên: ")
        amount_text = input("Doanh số đơn mới (triệu): ")
        try:
            updated = add_sales(staff, code, amount_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
        else:
            print(f"Đã cập nhật: {format_staff(updated)}")
    elif sub_choice == "2":
        code = input("Mã nhân viên cần xóa: ")
        try:
            removed = remove_staff(staff, code)
        except ValueError as error:
            print(f"Lỗi: {error}")
        else:
            print(f"Đã xóa {removed[0]} - {removed[1]}. Còn {len(staff)} nhân viên.")
    else:
        print("Lựa chọn không hợp lệ.")


def best_worst_menu(staff):
    """Chức năng 3: in nhân viên doanh số cao nhất và thấp nhất."""
    best, worst = best_and_worst(staff)
    if best is None:
        print(EMPTY)
        return
    print(f"Cao nhất: {format_staff(best)}")
    print(f"Thấp nhất: {format_staff(worst)}")


def stats_menu(staff):
    """Chức năng 4, menu phụ: 1 đếm nhân viên đạt KPI (hỏi ngưỡng), 2 doanh số trung bình."""
    if not staff:
        print(EMPTY)
        return
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()
    if sub_choice == "1":
        threshold_text = input("Ngưỡng KPI (triệu): ")
        try:
            passed_count = count_kpi(staff, threshold_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
        else:
            threshold = int(threshold_text.strip())
            print(f"Đạt KPI {threshold} triệu: {passed_count}/{len(staff)} nhân viên.")
    elif sub_choice == "2":
        avg = average_sales(staff)
        formatted_avg = f"{avg:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {formatted_avg} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    staff = make_staff()
    actions = {
        "1": view_menu,
        "2": update_menu,
        "3": best_worst_menu,
        "4": stats_menu,
    }
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        action = actions.get(choice)
        if action is None:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        action(staff)


if __name__ == "__main__":
    main()
