print("===== HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI =====")

while True:

    employee_quantity = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )

    if employee_quantity > 0:

        print("\nGhi nhận thành công!")
        print("Số lượng nhân sự mới là:", employee_quantity)

        break

    print("\n[ LỖI ]")
    print("Số lượng nhân sự phải lớn hơn 0.")
    print("Vui lòng nhập lại.\n")