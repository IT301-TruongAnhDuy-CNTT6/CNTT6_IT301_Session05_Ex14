# PHÂN TÍCH BÀI 14 – HOẠT ĐỘNG GẦN ĐÂY

## 1. Phân tích Input/Output

### `latest_first_v1(events)`
- Input: list các sự kiện, thông thường mỗi sự kiện là chuỗi.
- Output: list mới chứa sự kiện theo thứ tự mới nhất trước.
- List rỗng: trả về list rỗng mới.
- Một sự kiện: trả về list mới có một phần tử.
- Không thay đổi list đầu vào.

### `latest_first_v2(events)`
- Input: list các sự kiện.
- Output: list mới chứa sự kiện theo thứ tự mới nhất trước.
- Xử lý được list rỗng và list một phần tử.
- Không thay đổi list đầu vào.

### `recent_message(events, k)`
- Input: `events` là list sự kiện; `k` là số sự kiện cần hiển thị.
- Output: chuỗi thông báo.
- Nếu `k <= 0`: `Số sự kiện cần hiện phải lớn hơn 0.`
- Nếu nhật ký rỗng và `k > 0`: `Chưa có hoạt động nào.`
- Nếu `k` lớn hơn số sự kiện: hiển thị tất cả và dùng số lượng thực tế.

## 2. Hai giải pháp

### Giải pháp 1 – Chèn vào đầu list

Duyệt các sự kiện theo thứ tự cũ đến mới. Mỗi sự kiện được chèn tại vị trí 0 bằng `insert(0, event)`, khiến các phần tử đã có phải dịch sang phải.

Ví dụ với `[A, B, C, D]`:
- Chèn A: `[A]`
- Chèn B: `[B, A]`
- Chèn C: `[C, B, A]`
- Chèn D: `[D, C, B, A]`

Mã giả:

```text
result = []
for event in events:
    result.insert(0, event)
return result
```

- Thời gian: O(n²).
- Bộ nhớ phụ: O(n).
- Tổng tham chiếu phải dịch: `0 + 1 + ... + (n-1) = n(n-1)/2`.

### Giải pháp 2 – Duyệt ngược và append

Duyệt list đầu vào từ chỉ số cuối về chỉ số đầu. Mỗi sự kiện được thêm vào cuối list kết quả bằng `append()`, không phải dịch các phần tử đang có.

Ví dụ với `[A, B, C, D]`:
- Append D: `[D]`
- Append C: `[D, C]`
- Append B: `[D, C, B]`
- Append A: `[D, C, B, A]`

Mã giả:

```text
result = []
for i từ len(events)-1 về 0:
    result.append(events[i])
return result
```

- Thời gian: O(n) khấu hao.
- Bộ nhớ phụ: O(n).
- Số tham chiếu phải dịch do thao tác chèn: 0. Khi list kết quả phải tăng capacity, Python có thể sao chép tham chiếu sang vùng nhớ mới; chi phí đó được tính trong O(n) khấu hao.

## 3. Chạy tay với nhật ký `[A, B, C, D]`

### Giải pháp 1

| Bước | Thao tác | List kết quả | Tham chiếu phải dịch ở bước |
|---|---|---|---:|
| 1 | Chèn A | [A] | 0 |
| 2 | Chèn B | [B, A] | 1 |
| 3 | Chèn C | [C, B, A] | 2 |
| 4 | Chèn D | [D, C, B, A] | 3 |
| **Tổng** | | | **6** |

### Giải pháp 2

| Bước | Thao tác | List kết quả | Tham chiếu phải dịch ở bước |
|---|---|---|---:|
| 1 | Append D | [D] | 0 |
| 2 | Append C | [D, C] | 0 |
| 3 | Append B | [D, C, B] | 0 |
| 4 | Append A | [D, C, B, A] | 0 |
| **Tổng** | | | **0** |

## 4. Đo thời gian bằng `timeit`

Đo bằng `timeit.repeat`, mỗi kích thước chạy 3 lần, lấy trung vị; `number=1` cho mỗi lần đo. Kết quả phụ thuộc phần cứng, phiên bản Python và tải hệ thống.

- Python: **3.13.5**
- Máy đo: **Linux 6.18.64, x86_64**
- Đơn vị thời gian: giây.
- V1 dịch `n(n-1)/2` tham chiếu; V2 không dịch tham chiếu do chèn ở đầu/cuối. Việc cấp phát lại capacity của list có thể phát sinh sao chép tham chiếu trong V2.

| Số sự kiện | V1 (giây) | V2 (giây) | V1 tham chiếu dịch | V2 tham chiếu dịch |
|---:|---:|---:|---:|---:|
| 25,000 | 0.064432 | 0.000611 | 312,487,500 | 0 |
| 50,000 | 0.250777 | 0.001235 | 1,249,975,000 | 0 |
| 100,000 | 0.980751 | 0.002532 | 4,999,950,000 | 0 |

### Mã đo có thể chạy lại

```python
import statistics
import timeit

for n in (25000, 50000, 100000):
    events = [str(i) for i in range(n)]
    v1_times = timeit.repeat(
        lambda: latest_first_v1(events), number=1, repeat=3
    )
    v2_times = timeit.repeat(
        lambda: latest_first_v2(events), number=1, repeat=3
    )
    print(n, statistics.median(v1_times), statistics.median(v2_times))
```

Công thức đếm số tham chiếu dịch của V1:

```python
moves = 0
result = []
for event in events:
    moves += len(result)
    result.insert(0, event)
```

Với V2, biến đếm số tham chiếu dịch do thao tác chèn luôn bằng 0 vì chỉ dùng `append()` ở cuối list.

## 5. Bảng so sánh

| Tiêu chí | V1: insert(0) | V2: duyệt ngược + append |
|---|---|---|
| Thời gian | O(n²) | O(n) khấu hao |
| Bộ nhớ phụ | O(n) | O(n) |
| Kết quả đo | Tăng nhanh khi n tăng | Nhanh hơn rõ rệt |
| Dễ đọc, bảo trì | Dễ hiểu, nhưng thao tác chèn đầu tốn kém | Dễ hiểu, thao tác đơn giản |
| Phù hợp bài toán | Không phù hợp nhật ký rất lớn | Phù hợp hơn với 200.000 sự kiện |

## 6. Lựa chọn giải pháp

Chọn V2 cho `recent_message` vì độ phức tạp O(n) khấu hao, trong khi V1 có độ phức tạp O(n²). Kết quả đo cũng cho thấy V2 nhanh hơn khi kích thước nhật ký tăng. V2 không sửa list gốc và tạo ra list kết quả mới, đáp ứng yêu cầu đối soát.

Hàm hiện tại đảo toàn bộ nhật ký trước khi lấy k phần tử, nên thời gian là O(n) và bộ nhớ phụ O(n). Với 200.000 sự kiện, đây là lựa chọn phù hợp hơn nhiều so với V1; vẫn cần chạy benchmark trên máy nộp bài để xác nhận ngưỡng 1 giây trong môi trường thực tế.

## 7. Kết luận

V2 được chọn vì có hiệu năng tuyến tính khấu hao, dễ đọc, không thay đổi dữ liệu gốc và phù hợp với nhật ký có số lượng lớn.
