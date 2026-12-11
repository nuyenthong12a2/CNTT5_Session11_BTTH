"""Bốn hàm tiện ích cho phòng thi do trợ lý AI viết (Phần C, AI-2), đã được em phản biện và sửa.

Lời nhắn gốc của AI: "Bốn hàm dùng chung lớp ExamRoom của phong_thi.py, test_ai_phong_thi.py đều xanh.
Hàm note dùng appendleft để dòng mới nhất luôn ở vị trí 0, đọc nhật ký cho tiện."
"""


def note(room, text):
    """Ghi một dòng text (ví dụ "SU_CO HV2001") vào nhật ký phòng thi."""
    # Sửa: append (bên phải = dòng mới) thay cho appendleft, để deque(maxlen) bỏ dòng CŨ NHẤT khi đầy.
    room.log.append(text)


def peek_next(room):
    """Trả về mã thí sinh đứng đầu hàng chờ, không lấy ra. Hàng chờ rỗng: trả None."""
    # Sửa: kiểm tra hàng rỗng trước, tránh IndexError.
    return room.waiting[0] if room.waiting else None


def move_all_to_backup(room):
    """Phòng thi gặp sự cố: chuyển cả hàng chờ sang phòng dự bị.

    Trả về list mã theo thứ tự hàng chờ; hàng chờ của phòng trở thành rỗng.
    """
    # Sửa: bỏ vòng lặp queue.pop(0) (O(n^2)); list(deque) chỉ O(n).
    moved = list(room.waiting)
    room.waiting.clear()
    return moved


def waiting_position(room, code):
    """Vị trí của code trong hàng chờ, đếm từ 1 ở đầu hàng. Không có: trả None."""
    # Giữ: đúng ở mọi trường hợp; chỉ viết gọn bằng enumerate.
    for position, waiting_code in enumerate(room.waiting, start=1):
        if waiting_code == code:
            return position
    return None