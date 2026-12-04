def latest_first_v1(events):
    """Chèn từng sự kiện vào đầu list. Thời gian O(n²), bộ nhớ phụ O(n)."""
    result = []
    for event in events:
        result.insert(0, event)
    return result


def latest_first_v2(events):
    """Duyệt từ cuối về đầu và append. Thời gian O(n), bộ nhớ phụ O(n)."""
    result = []
    for i in range(len(events) - 1, -1, -1):
        result.append(events[i])
    return result


def recent_message(events, k):
    """Dùng V2 để tạo thứ tự mới nhất trước. Thời gian O(n), bộ nhớ phụ O(n)."""
    if k <= 0:
        return "Số sự kiện cần hiện phải lớn hơn 0."
    if not events:
        return "Chưa có hoạt động nào."

    latest_events = latest_first_v2(events)
    count = min(k, len(events))
    return f"{count} hoạt động gần nhất: {', '.join(latest_events[:count])}"


if __name__ == "__main__":
    events = [
        "Đặt GrabBike",
        "Thanh toán 25.000đ",
        "Đánh giá 5 sao",
        "Đặt GrabFood",
        "Nhận ưu đãi"
    ]

    print(latest_first_v2(events))
    print(recent_message(events, 3))
    print(recent_message(events, 10))
    print(recent_message([], 3))
    print(recent_message(events, 0))

    large_events = [f"SK{i}" for i in range(200000)]
    print(
        recent_message(large_events, 2),
        "| nhật ký gốc giữ nguyên:",
        large_events[0]
    )
