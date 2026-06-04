parking_list = []

next_id = 1

while True:

    print("\n===== quản lý bãi xe smart parking =====")
    print("1. check-in (đăng ký xe vào)")
    print("2. báo cáo tồn kho")
    print("3. tìm kiếm xe")
    print("4. check-out")
    print("5. thoát chương trình")

    choice = input("nhập lựa chọn của bạn (1-5): ")

    if choice == "1":

        plate = input("nhập biển số xe: ").strip().upper()

        if plate == "":
            print("[lỗi]: biển số không được để trống!")
            continue

        duplicated = False

        for vehicle in parking_list:
            if vehicle["plate"] == plate:
                duplicated = True
                break

        if duplicated:
            print("[lỗi]: biển số đã tồn tại trong hệ thống!")
            continue

        vehicle_type = input(
            "nhập loại xe (1: xe máy, 2: ô tô): "
        )

        if vehicle_type not in ["1", "2"]:
            print("[lỗi]: loại xe không hợp lệ!")
            continue

        entry_time = input("nhập giờ vào: ")

        if not entry_time.isdigit():
            print("[lỗi]: giờ vào không hợp lệ!")
            continue

        entry_time = int(entry_time)

        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": "xe máy" if vehicle_type == "1" else "ô tô",
            "entry_time": entry_time
        }

        parking_list.append(vehicle)

        next_id += 1

        print("[thành công]: đăng ký xe vào bãi thành công!")

    elif choice == "2":

        if len(parking_list) == 0:
            print("[thông báo]: bãi xe hiện đang trống!")
            continue

        header = (
            f"| {'id':<3}"
            f"| {'biển số xe':<15}"
            f"| {'loại xe':<10}"
            f"| {'giờ vào':<8}|"
        )

        print(header)
        print("-" * len(header))

        for vehicle in parking_list:

            print(
                f"| {vehicle['id']:<3}"
                f"| {vehicle['plate']:<15}"
                f"| {vehicle['type']:<10}"
                f"| {vehicle['entry_time']:<8}|"
            )

    elif choice == "3":

        plate = input(
            "nhập biển số xe cần tìm: "
        ).strip().upper()

        found = False

        for vehicle in parking_list:

            if vehicle["plate"] == plate:
                print("thông tin chi tiết:")
                print(vehicle)
                found = True
                break

        if not found:
            print(
                f"[lỗi]: không tìm thấy biển số {plate} trong hệ thống!"
            )

    elif choice == "4":

        plate = input(
            "nhập biển số xe cần ra: "
        ).strip().upper()

        found_vehicle = None

        for vehicle in parking_list:

            if vehicle["plate"] == plate:
                found_vehicle = vehicle
                break

        if found_vehicle is None:
            print(
                f"[lỗi]: không tìm thấy biển số {plate} trong hệ thống!"
            )
            continue

        exit_time = input("nhập giờ ra: ")

        if not exit_time.isdigit():
            print("[lỗi]: giờ ra không hợp lệ!")
            continue

        exit_time = int(exit_time)

        if exit_time < found_vehicle["entry_time"]:
            print(
                "[lỗi]: giờ ra phải sau hoặc bằng giờ vào!"
            )
            continue

        parking_hours = (
            exit_time - found_vehicle["entry_time"]
        )

        if parking_hours == 0:
            parking_hours = 1

        if found_vehicle["type"] == "xe máy":
            fee = parking_hours * 5000
        else:
            fee = parking_hours * 10000

        print(
            f"tổng phí phải trả: {fee:,} vnđ"
        )

        parking_list.remove(found_vehicle)

        print(
            f"[thành công]: đã xóa xe id {found_vehicle['id']} thành công!"
        )

    elif choice == "5":

        print("thoát chương trình")
        break

    else:
        print(
            "lựa chọn không hợp lệ, vui lòng nhập lại!"
        )