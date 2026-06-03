'''
1. Input / Output

Input

Lựa chọn menu chính (str)
Lựa chọn menu cập nhật (str)
Mã đơn hàng (str)
Trạng thái đơn hàng (str)
Vị trí cần sửa hoặc xóa (str)

Output

Danh sách đơn hàng hiện tại.
Thông báo thêm, sửa, xóa thành công.
Thông báo lỗi khi nhập sai vị trí hoặc sai menu.
Kết quả thống kê số lượng đơn hàng theo trạng thái.
Thông báo thoát chương trình.

2. Đề xuất giải pháp
Sử dụng list để lưu danh sách đơn hàng.
Mỗi phần tử trong list có dạng:
GE001 - PENDING
Dùng strip() để xóa khoảng trắng thừa.
Dùng upper() để chuẩn hóa dữ liệu.
Dùng append() để thêm đơn hàng.
Dùng phép gán theo index để sửa đơn hàng.
Dùng pop(index) để xóa đơn hàng theo vị trí.
Dùng isdigit() để kiểm tra vị trí có phải số hay không.
Dùng split(" - ") để tách trạng thái khi thống kê.
'''

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
""")

    choice = input("Mời bạn chọn chức năng (1-4): ").strip()

    match choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i in range(len(order_list)):
                    print(f"{i + 1}. {order_list[i]}")

        case "2":
            while True:
                print("""
                        ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
                        1. Thêm đơn hàng mới
                        2. Sửa đơn hàng theo vị trí
                        3. Xóa đơn hàng theo vị trí
                        4. Quay lại menu chính
                        """)

                sub_choice = input("Mời bạn chọn chức năng (1-4): ").strip()

                match sub_choice:
                    case "1":
                        order_code = input("Nhập mã đơn hàng: ").strip().upper()
                        order_status = input("Nhập trạng thái: ").strip().upper()

                        new_order = order_code + " - " + order_status

                        order_list.append(new_order)

                        print("Thêm đơn hàng thành công!")

                    case "2":
                        position = input("Nhập vị trí cần sửa: ").strip()

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue

                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                            order_status = input("Nhập trạng thái mới: ").strip().upper()

                            order_list[position - 1] = order_code + " - " + order_status

                            print("Cập nhật thành công!")

                    case "3":
                        position = input("Nhập vị trí cần xóa: ").strip()

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue

                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            deleted_order = order_list.pop(position - 1)

                            print("Đơn hàng đã xóa:", deleted_order)

                    case "4":
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case "3":
            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for order in order_list:
                status = order.split(" - ")[1]

                if status == "PENDING":
                    pending += 1
                elif status == "DELIVERING":
                    delivering += 1
                elif status == "COMPLETED":
                    completed += 1
                elif status == "CANCELLED":
                    cancelled += 1

            print("===== THỐNG KÊ ĐƠN HÀNG =====")

            print("PENDING:", pending)
            print("DELIVERING:", delivering)
            print("COMPLETED:", completed)
            print("CANCELLED:", cancelled)
            print("Tổng số đơn hàng:", len(order_list))

        case "4":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")