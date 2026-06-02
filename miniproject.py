parking_lot = []
next_id = 1

while True:
    print("\n================================")
    print(" QUẢN LÝ BÃI XE - SMART PARKING")
    print("================================")
    print("1. Check-in")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out")
    print("5. Thoát")

    choice = input("Nhập lựa chọn (1-5): ")
    if not choice.isdigit():
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue
    choice = int(choice)
    if choice == 1:
        plate = input("Nhập biển số: ").strip()
        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True
                break
        if found:
            print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            continue
        while True:
            vehicle_type = input("Nhập loại xe (1: Xe máy, 2: Ô tô): ")
            if not vehicle_type.isdigit():
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                continue
            vehicle_type = int(vehicle_type)
            if vehicle_type not in [1, 2]:
                print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                continue
            break

        while True:
            entry_time = input("Nhập giờ vào: ")
            if not entry_time.isdigit():
                print("[Lỗi]: Giờ vào phải là số!")
                continue
            entry_time = int(entry_time)
            if entry_time < 0 or entry_time > 24:
                print("[Lỗi]: Giờ vào phải từ 0-24!")
                continue

            break
        
        parking_lot.append({
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        })
        next_id += 1
        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")
        print(f"{parking_lot}")
    elif choice == 2:
        if len(parking_lot) == 0:
            print("[Thông báo]: Bãi xe hiện đang trống!")
            continue
        print(f"{'ID':<5}{'Biển số':<15}{'Loại xe':<15}{'Giờ vào'}")
        print("-" * 60)
        for vehicle in parking_lot:
            if vehicle["type"] == 1:
                vehicle_name = "Xe máy"
            else:
                vehicle_name = "Ô tô"
            print(
                f"{vehicle['id']:<5}"
                f"{vehicle['plate']:<15}"
                f"{vehicle_name:<15}"
                f"{vehicle['entry_time']}"
            )
    elif choice == 3:
        plate = input("Nhập biển số cần tìm: ")
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                print(vehicle)
                found = True
                break
        if not found:
            print(f"[Lỗi]: Không tìm thấy biển số [{plate}] trong hệ thống!")
    elif choice == 4:
        plate = input("Nhập biển số xe cần ra: ")
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True
                while True:
                    exit_time = input("Nhập giờ ra: ")
                    if not exit_time.isdigit():
                        print("[Lỗi]: Giờ ra phải là số!")
                        continue
                    exit_time = int(exit_time)
                    if exit_time < vehicle["entry_time"]:
                        print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                        continue
                    break
                duration = exit_time - vehicle["entry_time"]
                if vehicle["type"] == 1:
                    fee = duration * 5000
                else:
                    fee = duration * 10000

                print(f"Tổng phí phải trả: {fee} VNĐ")
                parking_lot.remove(vehicle)
                print(
                    f"[Thành công]: Đã xóa xe ID {vehicle['id']} thành công!"
                )
                break
        if not found:
            print(f"[Lỗi]: Không tìm thấy biển số [{plate}] trong hệ thống!")
    elif choice == 5:
        print("Thoát chương trình...")
        break
    else:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")