"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


# ---------------- Test của em ----------------

def test_em_note_newest_on_right():
    room = room_waiting([])
    note(room, "SU_CO A")
    note(room, "SU_CO B")
    assert list(room.log) == ["SU_CO A", "SU_CO B"]


def test_em_note_full_log_drops_oldest():
    room = ExamRoom(capacity=2, log_size=3)
    for text in ["L1", "L2", "L3", "L4"]:
        note(room, text)
    assert list(room.log) == ["L2", "L3", "L4"]


def test_em_note_after_arrive_keeps_order():
    room = ExamRoom(capacity=2, log_size=3)
    room.log.append("DEN HV2001")
    note(room, "SU_CO HV2001")
    assert list(room.log) == ["DEN HV2001", "SU_CO HV2001"]


def test_em_peek_next_empty_returns_none():
    room = room_waiting([])
    assert peek_next(room) is None


def test_em_move_all_keeps_order_and_empties():
    room = room_waiting(["HV2003", "HV2001", "HV2002"])
    assert move_all_to_backup(room) == ["HV2003", "HV2001", "HV2002"]
    assert list(room.waiting) == []
    assert move_all_to_backup(room) == []


def test_em_waiting_position_empty_and_unchanged():
    room = room_waiting([])
    assert waiting_position(room, "HV2001") is None
    room = room_waiting(["HV2001", "HV2002"])
    waiting_position(room, "HV2002")
    assert list(room.waiting) == ["HV2001", "HV2002"]