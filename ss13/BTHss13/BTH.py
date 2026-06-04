cars = []
id = 1

while True:
    print("-------------------------------")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("-------------------------------")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Xóa xe khỏi bãi")
    print("4. Thoát chương trình")
    print("-------------------------------")


    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        while True:
            vehicle_type = input("Nhập loại xe: ")
            if vehicle_type != "":
                break
            print("Loại xe không được để trống.")

        while True:
            owner = input("Nhập tên chủ xe: ")
            if owner != "":
                break
            print("Tên chủ xe không được để trống.")
        car = {
            "id": id,
            "type": vehicle_type,
            "owner": owner
        }
        cars.append(car)
        print("Thêm xe thành công!")
        id += 1
    elif choice == "2":
        if len(cars) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            header = f"{'ID':<5} | {'Loại xe':<15} | {'Chủ xe':<20}"
            dash = "-" * len(header)
            print(dash)
            print(header)
            print(dash)
            for car in cars:
                print(f"{car['id']:<5} | "f"{car['type']:<15} | "f"{car['owner']:<20}"
                )
            print(dash)
    elif choice == "3":
        delete_id = int(input("Nhập ID xe cần xóa: "))
        found = False
        for car in cars:
            if car["id"] == delete_id:
                cars.remove(car)
                found = True
                print(f"Đã xóa xe ID {delete_id} thành công!")
                break
        if found == False:
            print("Không tìm thấy xe để xóa!")
    elif choice == "4":
        print("Thoát chương trình!")
        break
    else:
        print("Lựa chọn không hợp lệ!")
