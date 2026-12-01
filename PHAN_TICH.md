# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Chọn `"1"` theo bảng gốc hoặc `"2"` xếp hạng (`str`) | In từng dòng `<stt>. <mã> \| <họ tên> \| <doanh số> triệu`; cách `2` xếp giảm dần, bằng nhau giữ thứ tự bảng gốc (Bẫy 1: `NV02` trước `NV04`) | Bẫy 3 (bảng rỗng): `Chưa có nhân viên nào.` (không hỏi menu phụ) |
| 2 (2 thao tác) | `"1"` cộng doanh số (`code`, `amount_text` là `str` -> `int > 0`); `"2"` xóa nhân viên (`code`: `str`) | Thao tác `1`: `Đã cập nhật: <mã> \| <họ tên> \| <doanh số mới> triệu`. Thao tác `2`: `Đã xóa <mã> - <họ tên>. Còn <k> nhân viên.` | Bẫy 2 (`ValueError`, bảng giữ nguyên): `Lỗi: Không có nhân viên <MÃ>`, `Lỗi: Doanh số phải là số nguyên dương` (khi `0`, `-5`, `2.5`, `x`) |
| 3 | Chọn `"3"` (`str`), bảng `staff` (`list`) | `Cao nhất: <mã> \| <họ tên> \| <doanh số> triệu` và `Thấp nhất: <mã> \| <họ tên> \| <doanh số> triệu` (bằng nhau lấy người đứng trước) | Bẫy 3 (bảng rỗng): `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | `"1"` đạt KPI (`threshold_text`: `str` -> `int > 0`); `"2"` trung bình (`str`) | KPI: `Đạt KPI <ngưỡng> triệu: <đạt>/<tổng> nhân viên.` (tính cả `>=` ngưỡng). Trung bình: `Doanh số trung bình: <xx,x> triệu.` (1 chữ số thập phân, dấu phẩy) | Bẫy 2: `Lỗi: Ngưỡng KPI phải là số nguyên dương`. Bẫy 3 (bảng rỗng): `Chưa có nhân viên nào.` (không chia cho 0) |
| Menu chính, menu phụ | Menu chính `"1"`–`"5"` (`str`); menu phụ `"1"`/`"2"` (`str`) | `1`–`4` chạy chức năng rồi quay lại menu; `5` in `Đã chốt bảng doanh số. Tạm biệt!` và thoát | Bẫy 4: Menu phụ sai -> `Lựa chọn không hợp lệ.`; Menu chính sai -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

```text
1. Khởi tạo staff = make_staff() (bản sao 5 nhân viên NV01..NV05)
2. Lặp vô hạn:
   a. In menu chính (show_menu)
   b. Đọc choice = input("Chọn chức năng (1-5): ").strip()
   c. Nếu choice == "5":
        In "Đã chốt bảng doanh số. Tạm biệt!" và thoát vòng lặp
   d. Nếu choice thuộc {"1", "2", "3", "4"}:
        - "1" (view_menu): nếu staff rỗng -> in EMPTY; ngược lại hỏi cách xem 1/2, in print_rows(staff) hoặc print_rows(ranking(staff)), sai -> "Lựa chọn không hợp lệ."
        - "2" (update_menu): hỏi thao tác 1/2 -> gọi add_sales / remove_staff trong try/except ValueError (in "Lỗi: <thông báo>"), sai menu phụ -> "Lựa chọn không hợp lệ."
        - "3" (best_worst_menu): gọi best_and_worst(staff); nếu None -> in EMPTY, ngược lại in Cao nhất và Thấp nhất
        - "4" (stats_menu): nếu staff rỗng -> in EMPTY; ngược lại hỏi thống kê 1/2 -> đếm KPI (bắt ValueError) hoặc tính trung bình định dạng dấu phẩy, sai -> "Lựa chọn không hợp lệ."
      Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Xếp hạng: sort() hay sorted()

- **`staff.sort(key=..., reverse=True)`:** sắp xếp **tại chỗ**, làm thay đổi trực tiếp thứ tự ban đầu của `staff`. Dù không tạo list kết quả mới (Timsort tại chỗ vẫn cần tối đa $O(n)$ bộ nhớ tạm khi ghép run), cách này làm hỏng thứ tự chấm công của bảng gốc (nếu muốn giữ nguyên bảng gốc thì phải tự sao chép `staff[:]` trước, vẫn tốn $O(n)$ bộ nhớ phụ).
- **`sorted(staff, key=..., reverse=True)`:** tạo và trả về **một list mới** ($O(n)$ bộ nhớ phụ), **giữ nguyên hoàn toàn thứ tự của `staff` gốc**. Thuật toán Timsort của Python có tính **ổn định (stable)** nên khi hai nhân viên bằng doanh số (như `NV02` và `NV04` cùng `95` triệu), người đứng trước trong bảng gốc vẫn đứng trước trong danh sách xếp hạng.
- **Lựa chọn:** Chọn **`sorted()`** vì đảm bảo bảng gốc `staff` không bị thay đổi thứ tự, giữ đúng thứ tự ưu tiên khi hòa doanh số, và mã nguồn ngắn gọn, an toàn.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | $O(n)$ | $O(1)$ (chỉ dùng 2 biến giữ người cao nhất, thấp nhất và chỉ số vòng lặp) |
| Sắp xếp rồi lấy đầu, cuối | $O(n \log n)$ | $O(n)$ (tạo bản sao/list mới khi `sorted()` hoặc bộ nhớ tạm của Timsort) |

So với cách sắp xếp rồi lấy đầu/cuối, duyệt một lượt nhanh hơn tiệm cận ($O(n)$ so với $O(n \log n)$ — đặc biệt rõ với hàng trăm nghìn nhân viên), không tốn $O(n)$ bộ nhớ phụ và không làm đổi thứ tự bảng gốc, đồng thời dễ kiểm soát quy tắc giữ người đứng trước khi bằng nhau nhờ phép so sánh nghiêm ngặt `>` và `<`.
