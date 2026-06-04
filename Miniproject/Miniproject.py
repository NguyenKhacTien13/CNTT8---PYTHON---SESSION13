parking_lot = []
next_id = 1


def find_vehicle_by_plate(plate):
    for vehicle in parking_lot:
        if vehicle["plate"].lower() == plate.lower():
            return vehicle
    return None


def check_in():
    global next_id

    plate = input("Nhap bien so xe: ").strip()

    if plate == "":
        print("ERR-01: Bien so khong duoc de trong!")
        return

    if find_vehicle_by_plate(plate):
        print("ERR-02: Bien so da ton tai trong bai xe!")
        return

    while True:
        try:
            vehicle_type = int(
                input("Nhap loai xe (1-Xe may, 2-O to): ")
            )

            if vehicle_type in [1, 2]:
                break

            print("ERR-03: Loai xe chi duoc la 1 hoac 2!")

        except ValueError:
            print("ERR-03: Loai xe chi duoc la 1 hoac 2!")

    while True:
        try:
            entry_time = int(input("Nhap gio vao: "))

            if entry_time >= 0:
                break

            print("ERR-05: Gio vao khong hop le!")

        except ValueError:
            print("ERR-05: Gio vao khong hop le!")

    vehicle = {
        "id": next_id,
        "plate": plate,
        "type": "Xe may" if vehicle_type == 1 else "O to",
        "entry_time": entry_time
    }

    parking_lot.append(vehicle)
    next_id += 1

    print("Check-in thanh cong!")


def show_vehicles():
    if len(parking_lot) == 0:
        print("ERR-06: Bai xe hien dang trong!")
        return

    print("\nDANH SACH XE TRONG BAI")
    print("-" * 60)
    print(
        f"{'ID':<5}{'Bien so':<20}{'Loai xe':<15}{'Gio vao':<10}"
    )
    print("-" * 60)

    for vehicle in parking_lot:
        print(
            f"{vehicle['id']:<5}"
            f"{vehicle['plate']:<20}"
            f"{vehicle['type']:<15}"
            f"{vehicle['entry_time']:<10}"
        )

    print("-" * 60)


def search_vehicle():
    plate = input("Nhap bien so can tim: ").strip()

    if plate == "":
        print("ERR-01: Bien so khong duoc de trong!")
        return

    vehicle = find_vehicle_by_plate(plate)

    if vehicle:
        print("\nThong tin xe:")
        print(vehicle)
    else:
        print("ERR-04: Khong tim thay xe!")


def check_out():
    plate = input("Nhap bien so can check-out: ").strip()

    if plate == "":
        print("ERR-01: Bien so khong duoc de trong!")
        return

    vehicle = find_vehicle_by_plate(plate)

    if not vehicle:
        print("ERR-04: Khong tim thay xe!")
        return

    while True:
        try:
            exit_time = int(input("Nhap gio ra: "))

            if exit_time < vehicle["entry_time"]:
                print(
                    "ERR-07: Gio ra phai lon hon hoac bang gio vao!"
                )
                continue

            break

        except ValueError:
            print("ERR-07: Gio ra khong hop le!")

    parking_duration = exit_time - vehicle["entry_time"]

    if vehicle["type"] == "Xe may":
        fee = parking_duration * 5000
    else:
        fee = parking_duration * 10000

    print("\n===== HOA DON =====")
    print(f"Bien so: {vehicle['plate']}")
    print(f"Loai xe: {vehicle['type']}")
    print(f"Gio vao: {vehicle['entry_time']}")
    print(f"Gio ra: {exit_time}")
    print(f"So gio gui: {parking_duration}")
    print(f"Phi gui xe: {fee:,} VND")

    parking_lot.remove(vehicle)

    print("Check-out thanh cong!")


while True:
    print("\n===== HE THONG QUAN LY BAI DO XE =====")
    print("1. Check-in xe")
    print("2. Bao cao ton kho")
    print("3. Tim kiem xe")
    print("4. Check-out xe")
    print("5. Thoat")

    try:
        choice = int(input("Nhap lua chon: "))

        if choice == 1:
            check_in()

        elif choice == 2:
            show_vehicles()

        elif choice == 3:
            search_vehicle()

        elif choice == 4:
            check_out()

        elif choice == 5:
            print("Tam biet!")
            break

        else:
            print("ERR-08: Lua chon khong hop le!")

    except ValueError:
        print("ERR-08: Lua chon khong hop le!")