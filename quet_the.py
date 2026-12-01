
"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00].
Nhật ký xếp theo thời gian, cũ trước mới sau.
"""

import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> 08:05."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def check_card(card):
    """Kiểm tra và chuẩn hóa mã thẻ."""
    card = card.strip().upper()

    if (
        len(card) != 6
        or card[:2] != "VT"
        or not all("0" <= char <= "9" for char in card[2:])
    ):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    return card


def parse_time(text):
    """Đổi giờ HH:MM thành số phút từ 00:00."""
    text = text.strip()

    if (
        len(text) != 5
        or text[2] != ":"
        or not text[:2].isdigit()
        or not text[3:].isdigit()
    ):
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    hour = int(text[:2])
    minute = int(text[3:])

    if hour > 23 or minute > 59:
        raise ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")

    return hour * 60 + minute


def latest(logs, k):
    """Lấy k lượt gần nhất, mới nhất trước và không đổi nhật ký gốc."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")

    result = []
    start = max(0, len(logs) - k)

    for i in range(len(logs) - 1, start - 1, -1):
        result.append(logs[i][:])

    return result


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt mới vào cuối nhật ký."""
    card = check_card(card)
    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        previous_time = to_text(logs[-1][1])
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})"
        )

    new_log = [card, minute]
    logs.append(new_log)

    return new_log


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ, không phân biệt hoa thường."""
    card = check_card(card)
    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    """Tìm giờ đông nhất bằng 24 bộ đếm."""
    if not logs:
        return None, 0

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    busiest = 0

    for hour in range(1, 24):
        if counts[hour] > counts[busiest]:
            busiest = hour

    return busiest, counts[busiest]


def benchmark(sizes, number=10):
    """Đo thời gian trung bình một lần gọi của hai thao tác tra cứu."""
    results = []

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        ) / number * 1000

        busiest_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        ) / number * 1000

        results.append((n, count_time, busiest_time))

    return results
