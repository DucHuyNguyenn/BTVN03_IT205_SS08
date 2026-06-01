note = ""

while True:
    print("\n===== HE THONG QUAN LY DON HANG GRAB EXPRESS =====")
    print("1. Nhap du lieu don hang va xem bao cao")
    print("2. Chuan hoa ma don hang")
    print("3. An so dien thoai khach hang")
    print("4. Tim kiem va thay the tu khoa trong ghi chu")
    print("5. Thoat")

    choice = input("Nhap lua chon: ")

    if not choice.isdigit():
        print("Lua chon khong hop le")
        continue

    choice = int(choice)

    if choice == 1:
        sender_name = input("Nhap ten nguoi gui: ")
        sender_phone = input("Nhap SDT nguoi gui: ")
        pickup_address = input("Nhap dia chi lay hang: ")
        receiver_name = input("Nhap ten nguoi nhan: ")
        receiver_phone = input("Nhap SDT nguoi nhan: ")
        delivery_address = input("Nhap dia chi giao hang: ")
        note = input("Nhap ghi chu giao hang: ")

        if sender_name.strip() == "":
            print("Ten nguoi gui khong duoc bo trong")
            continue

        if sender_phone.strip() == "":
            print("SDT nguoi gui khong duoc bo trong")
            continue

        if pickup_address.strip() == "":
            print("Dia chi lay hang khong duoc bo trong")
            continue

        if receiver_name.strip() == "":
            print("Ten nguoi nhan khong duoc bo trong")
            continue

        if receiver_phone.strip() == "":
            print("SDT nguoi nhan khong duoc bo trong")
            continue

        if delivery_address.strip() == "":
            print("Dia chi giao hang khong duoc bo trong")
            continue

        if note.strip() == "":
            print("Ghi chu giao hang khong duoc bo trong")
            continue

        sender_name = sender_name.strip().title()
        receiver_name = receiver_name.strip().title()

        pickup_address = " ".join(pickup_address.split())
        delivery_address = " ".join(delivery_address.split())

        note = note.strip()

        print("\n===== BAO CAO DON HANG =====")
        print("Nguoi gui:", sender_name)
        print("Nguoi nhan:", receiver_name)
        print("Dia chi lay hang:", pickup_address)
        print("Dia chi giao hang:", delivery_address)
        print("Ghi chu:", note)
        print("Do dai ghi chu:", len(note))
        print("So luong tu:", len(note.split()))
        print("Ghi chu thuong:", note.lower())
        print("Ghi chu hoa:", note.upper())

    elif choice == 2:
        order_code = input("Nhap ma don hang: ")

        print("Ma don hang ban dau:", order_code)

        order_code = order_code.strip().upper()
        order_code = "-".join(order_code.split())

        if not order_code.startswith("GRAB-"):
            order_code = "GRAB-" + order_code

        print("Ma don hang sau chuan hoa:", order_code)

    elif choice == 3:
        sender_phone = input("Nhap SDT nguoi gui: ")
        receiver_phone = input("Nhap SDT nguoi nhan: ")

        if not sender_phone.isdigit():
            print("So dien thoai nguoi gui khong hop le")
        elif len(sender_phone) != 10:
            print("So dien thoai nguoi gui khong hop le: So dien thoai phai co dung 10 ky tu")
        else:
            hidden_sender = sender_phone[:3] + "*" * 5 + sender_phone[-2:]
            print("SDT nguoi gui:", hidden_sender)

        if not receiver_phone.isdigit():
            print("So dien thoai nguoi nhan khong hop le")
        elif len(receiver_phone) != 10:
            print("So dien thoai nguoi nhan khong hop le: So dien thoai phai co dung 10 ky tu")
        else:
            hidden_receiver = receiver_phone[:3] + "*" * 5 + receiver_phone[-2:]
            print("SDT nguoi nhan:", hidden_receiver)

    elif choice == 4:
        if note == "":
            print("Chua co ghi chu giao hang de tim kiem")
        else:
            keyword = input("Nhap tu khoa can tim: ")
            new_keyword = input("Nhap tu khoa thay the: ")

            count = note.count(keyword)

            if count > 0:
                note = note.replace(keyword, new_keyword)
                print("So lan xuat hien cua tu khoa:", count)
                print("Ghi chu sau khi thay the:")
                print(note)
            else:
                print("Khong tim thay tu khoa")

    elif choice == 5:
        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le")