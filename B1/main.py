
from tong_dai import (
    make_queue,
    waiting,
    add_call,
    receive_call,
    next_call,
    count_waiting
)


def show_menu():
    print("\n===== MOBIFONE - TỔNG ĐÀI 9090 =====")
    print("1. Xem hàng chờ")
    print("2. Có cuộc gọi đến")
    print("3. Nhận cuộc gọi")
    print("4. Xem cuộc gọi tiếp theo")
    print("5. Thoát")


def show_waiting(queue):
    calls = waiting(queue)

    if not calls:
        print("Hàng chờ hiện tại trống.")
    else:
        for index, call in enumerate(calls, start=1):
            print(
                f"{index}. {call['code']} | {call['phone']}"
            )

    print(f"Đang chờ: {count_waiting(queue)} cuộc gọi")


def add_new_call(queue):
    phone = input("Số điện thoại: ").strip()

    success, result = add_call(queue, phone)

    if not success:
        print(result)
        return

    print(
        f"Đã xếp {result['code']} ({result['phone']}), "
        f"vị trí {count_waiting(queue)}."
    )


def handle_receive(queue):
    try:
        call = receive_call(queue)
        print(
            f"Đang nghe {call['code']} ({call['phone']})."
        )
    except IndexError:
        print("Hàng đợi rỗng.")


def handle_peek(queue):
    try:
        call = next_call(queue)
        print(
            f"Tiếp theo: {call['code']} ({call['phone']})"
        )
    except IndexError:
        print("Hàng đợi rỗng.")


def main():
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_waiting(queue)

        elif choice == "2":
            add_new_call(queue)

        elif choice == "3":
            handle_receive(queue)

        elif choice == "4":
            handle_peek(queue)

        elif choice == "5":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")


if __name__ == "__main__":
    main()
