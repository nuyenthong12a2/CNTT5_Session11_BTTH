# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)



Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký có nhiều dòng, nhật ký đã đầy; kiểm tra thứ tự bằng `list(room.log)` | `test_em_note_newest_on_right`, `test_em_note_full_log_drops_oldest`, `test_em_note_after_arrive_keeps_order` | Đỏ (3 test): dòng mới bị ghi vào bên trái; khi nhật ký đầy thì `deque(maxlen)` bỏ dòng MỚI nhất thay vì dòng cũ nhất. Trái quy định "ghi vào bên phải" của đề | Sửa | `room.log.appendleft(text)` → `room.log.append(text)` | Xanh |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_empty_returns_none` | Đỏ: `IndexError` (docstring yêu cầu trả `None`) | Sửa | `return room.waiting[0]` → `return room.waiting[0] if room.waiting else None` | Xanh |
| `move_all_to_backup` | Hàng chờ rất dài (n = 25 000, 50 000, 100 000); hàng rỗng; thứ tự | Bảng số đo bên dưới; `test_em_move_all_keeps_order_and_empties` | Kết quả luôn đúng nên test xanh, nhưng thời gian tăng gần ×4 khi n gấp đôi (O(n²)) do `queue.pop(0)` trên list; đề cũng cấm `list.pop(0)` | Sửa | Bỏ vòng `while queue: queue.pop(0)`; dùng `moved = list(room.waiting)` rồi `room.waiting.clear()` | Thời gian tăng gần ×2 khi n gấp đôi (O(n)); test xanh |
| `waiting_position` | Hàng rỗng, mã không có trong hàng, mã cuối hàng, hàng không bị đổi | `test_waiting_position` (của AI), `test_em_waiting_position_empty_and_unchanged` | Đúng: đếm từ 1, trả `None` khi không có, không đổi hàng; O(n) là mức tối thiểu vì `deque` không tra chỉ mục nhanh | Giữ | Không có lỗi; chỉ viết gọn lại bằng `enumerate(..., start=1)` (không bắt buộc) | Xanh |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10).
**Em tự chạy `python do_thoi_gian_phan_c.py` trên máy mình rồi chép số vào đây** (số mẫu dưới đây lấy từ một lần chạy thử, máy em sẽ ra số khác nhưng tỉ lệ tương tự):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | ........ (mẫu: 54.49) | - | ........ (mẫu: 0.38) | - |
| 50 000 | ........ (mẫu: 227.13) | ........ (mẫu: 4.2) | ........ (mẫu: 0.75) | ........ (mẫu: 2.0) |
| 100 000 | ........ (mẫu: 883.89) | ........ (mẫu: 3.9) | ........ (mẫu: 1.27) | ........ (mẫu: 1.7) |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `10 passed` (4 test của AI + 6 test `test_em_`).
Trước khi sửa, với bản của AI: `4 failed, 6 passed` (3 test `note` và 1 test `peek_next` đỏ).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Các test của AI chỉ thử dữ liệu nhỏ và trường hợp thuận: nhật ký chưa đầy và chỉ kiểm tra bằng `in` và `len` (không kiểm tra thứ tự), hàng chờ luôn có phần tử, hàng chỉ có 3 người và không đo thời gian. Vì vậy lỗi sai thứ tự khi nhật ký đầy, lỗi `IndexError` khi hàng rỗng và lỗi O(n²) khi hàng dài đều lọt qua.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: (em tự ghi câu lệnh thật em đã gửi)
- Chỗ không đồng ý và bằng chứng: (em tự ghi; nếu không dùng AI thì ghi "Không dùng AI")