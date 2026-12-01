
"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""

from quet_the import (
    make_logs,
    to_text,
    latest,
    add_swipe,
    count_card,
    busiest_hour,
    benchmark
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: xem các lượt quẹt gần nhất."""
    k_text = input("Số lượt cần xem: ")

    try:
        k = int(k_text.strip())
        rows = latest(logs, k)

        for i, log in enumerate(rows, start=1):
            print(f"{i}. {to_text(log[1])} | {log[0]}")

    except ValueError as error:
        print("Lỗi:", error)


def add_menu(logs):
    """Chức năng 2: ghi lượt quẹt mới."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")

    try:
        new_log = add_swipe(logs, card, time_text)
        print(
            f"Đã ghi lượt {new_log[0]} lúc {to_text(new_log[1])}. "
            f"Tổng {len(logs)} lượt."
        )

    except ValueError as error:
        print("Lỗi:", error)


def search_menu(logs):
    """Chức năng 3: tra cứu nhật ký."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()

    if choice == "1":
        card = input("Mã thẻ: ")

        try:
            count = count_card(logs, card)
            print(f"Thẻ {card.strip().upper()} quẹt {count} lượt.")

        except ValueError as error:
            print("Lỗi:", error)

    elif choice == "2":
        hour, count = busiest_hour(logs)

        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(
                f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 "
                f"với {count} lượt."
            )

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: đo thời gian hai thao tác tra cứu."""
    results = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_busiest = None

    for n, count_time, busiest_time in results:
        count_text = f"{count_time:.2f}"
        busiest_text = f"{busiest_time:.2f}"

        if previous_count is not None:
            count_ratio = count_time / previous_count
            busiest_ratio = busiest_time / previous_busiest

            count_text += f" (x{count_ratio:.2f})"
            busiest_text += f" (x{busiest_ratio:.2f})"

        print(f"{n} | {count_text} | {busiest_text}")

        previous_count = count_time
        previous_busiest = busiest_time


def main():
    """Vòng lặp menu chính."""
    logs = make_logs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            latest_menu(logs)

        elif choice == "2":
            add_menu(logs)

        elif choice == "3":
            search_menu(logs)

        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
