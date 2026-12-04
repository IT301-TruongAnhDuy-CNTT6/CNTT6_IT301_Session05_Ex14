from moi_nhat import latest_first_v1, latest_first_v2, recent_message


def test_basic_order():
    events = ["A", "B", "C", "D"]
    expected = ["D", "C", "B", "A"]
    assert latest_first_v1(events) == expected
    assert latest_first_v2(events) == expected


def test_empty_and_single_event():
    assert latest_first_v1([]) == []
    assert latest_first_v2([]) == []
    assert latest_first_v1(["A"]) == ["A"]
    assert latest_first_v2(["A"]) == ["A"]


def test_returns_new_list():
    events = ["A", "B"]
    assert latest_first_v1(events) is not events
    assert latest_first_v2(events) is not events
    assert latest_first_v1([]) is not latest_first_v1([])
    assert latest_first_v2([]) is not latest_first_v2([])


def test_original_list_unchanged():
    events = ["A", "B", "C"]
    original = events.copy()
    latest_first_v1(events)
    latest_first_v2(events)
    assert events == original


def test_same_result_for_various_lists():
    cases = [
        [],
        ["A"],
        ["A", "B"],
        ["A", "B", "C", "D"],
        [str(i) for i in range(100)],
        ["X"] * 20,
    ]
    for events in cases:
        assert latest_first_v1(events) == latest_first_v2(events)


def test_recent_message_and_edge_cases():
    events = [
        "Đặt GrabBike",
        "Thanh toán 25.000đ",
        "Đánh giá 5 sao",
        "Đặt GrabFood",
        "Nhận ưu đãi"
    ]
    assert recent_message(events, 3) == (
        "3 hoạt động gần nhất: Nhận ưu đãi, Đặt GrabFood, Đánh giá 5 sao"
    )
    assert recent_message(events, 10) == (
        "5 hoạt động gần nhất: Nhận ưu đãi, Đặt GrabFood, "
        "Đánh giá 5 sao, Thanh toán 25.000đ, Đặt GrabBike"
    )
    assert recent_message([], 3) == "Chưa có hoạt động nào."
    assert recent_message(events, 0) == "Số sự kiện cần hiện phải lớn hơn 0."
    assert recent_message(events, -1) == "Số sự kiện cần hiện phải lớn hơn 0."
