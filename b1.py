# (1) Phân tích và thiết kế giải pháp
# A. Input / Output
# Input
# Lựa chọn menu (1-5): int
# Mã sản phẩm: str
# Tên sản phẩm: str
# Số lượng: int
# Đơn giá: float hoặc int
# Output
# Danh sách sản phẩm trong giỏ hàng
# Tổng số lượng sản phẩm
# Tổng tiền giỏ hàng
# Thông báo thêm/cập nhật/xóa thành công
# Thông báo lỗi khi dữ liệu không hợp lệ
# B. Đề xuất giải pháp

# Tạo các hàm:

# show_cart()
# Hiển thị giỏ hàng
# Tính tổng số lượng và tổng tiền
# add_product()
# Nếu mã đã tồn tại → cộng số lượng
# Nếu chưa tồn tại → thêm mới
# update_product()
# Cập nhật số lượng theo mã sản phẩm
# delete_product()
# Xóa sản phẩm theo mã
# find_product()
# Tìm sản phẩm theo mã
# main()
# Hiển thị menu và xử lý lựa chọn
# C. Thuật toán (Pseudocode)
# Khởi tạo cart_items

# Lặp vô hạn:
#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = 1:
#         Hiển thị giỏ hàng

#     Nếu lựa chọn = 2:
#         Nhập thông tin sản phẩm

#         Nếu số lượng <= 0 hoặc giá < 0:
#             Báo lỗi

#         Tìm sản phẩm theo mã

#         Nếu tồn tại:
#             Cộng dồn số lượng

#         Ngược lại:
#             Thêm sản phẩm mới

#     Nếu lựa chọn = 3:
#         Nhập mã sản phẩm
#         Nhập số lượng mới

#         Kiểm tra hợp lệ

#         Nếu tìm thấy:
#             Cập nhật số lượng

#         Ngược lại:
#             Báo không tồn tại

#     Nếu lựa chọn = 4:
#         Nhập mã sản phẩm

#         Nếu tìm thấy:
#             Xóa

#         Ngược lại:
#             Báo không tồn tại

#     Nếu lựa chọn = 5:
#         Kết thúc chương trình

#     Ngược lại:
#         Báo menu không hợp lệ
#(2) Triển khai code
cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:

    print("\n======================================================")
    print("           SHOPEE CART MANAGEMENT SYSTEM")
    print("======================================================")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("======================================================")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if choice == "1":

        if len(cart_items) == 0:
            print("Giỏ hàng đang trống!")
        else:
            print("\n================ CHI TIẾT GIỎ HÀNG ================")
            print(f"{'Mã SP':<10}{'Tên sản phẩm':<25}{'SL':<8}{'Đơn giá':<15}{'Thành tiền'}")

            total_quantity = 0
            total_money = 0

            for item in cart_items:
                subtotal = item["number"] * item["price"]

                print(
                    f"{item['id']:<10}"
                    f"{item['name']:<25}"
                    f"{item['number']:<8}"
                    f"{item['price']:<15,.0f}"
                    f"{subtotal:,.0f}"
                )

                total_quantity += item["number"]
                total_money += subtotal

            print("===================================================")
            print("Tổng số lượng sản phẩm:", total_quantity)
            print("Tổng tiền giỏ hàng:", format(total_money, ",.0f"), "VNĐ")

    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")

        try:
            quantity = int(input("Nhập số lượng: "))
            price = float(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Lỗi: Số lượng phải > 0 và đơn giá >= 0")
                continue

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] += quantity
                    found = True
                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if not found:
                cart_items.append({
                    "id": product_id,
                    "name": product_name,
                    "number": quantity,
                    "price": price
                })
                print("Đã thêm sản phẩm mới.")

        except ValueError:
            print("Dữ liệu nhập không hợp lệ.")

    elif choice == "3":

        product_id = input("Nhập mã sản phẩm cần cập nhật: ")

        try:
            new_quantity = int(input("Nhập số lượng mới: "))

            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue

            found = False

            for item in cart_items:
                if item["id"] == product_id:
                    item["number"] = new_quantity
                    found = True
                    print("Cập nhật thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        except ValueError:
            print("Số lượng không hợp lệ.")

    elif choice == "4":

        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:
            if item["id"] == product_id:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm thành công.")
                break

        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")