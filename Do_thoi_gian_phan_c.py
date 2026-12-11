"""Đo thời gian move_all_to_backup: bản AI (pop(0)) và bản đã sửa. Chạy: python do_thoi_gian_phan_c.py"""
import timeit
from collections import deque

from phong_thi import ExamRoom


def move_ai(room):                       # bản gốc của AI
    queue = list(room.waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    room.waiting.clear()
    return moved


def move_fixed(room):                    # bản đã sửa
    moved = list(room.waiting)
    room.waiting.clear()
    return moved


def make(n):
    room = ExamRoom(capacity=2)
    room.waiting = deque(f"HV{i}" for i in range(n))
    return room


def best_ms(func, n, repeat=3):
    best = float("inf")
    for _ in range(repeat):
        room = make(n)                   # dựng phòng ngoài phần đo
        best = min(best, timeit.timeit(lambda: func(room), number=1))
    return best * 1000


if __name__ == "__main__":
    prev_ai = prev_fx = None
    print(f"{'n':>8} {'AI (ms)':>10} {'tỉ lệ':>6} {'sửa (ms)':>10} {'tỉ lệ':>6}")
    for n in (25_000, 50_000, 100_000):
        a, f = best_ms(move_ai, n), best_ms(move_fixed, n)
        ra = f"{a / prev_ai:.1f}" if prev_ai else "-"
        rf = f"{f / prev_fx:.1f}" if prev_fx else "-"
        print(f"{n:>8} {a:>10.2f} {ra:>6} {f:>10.2f} {rf:>6}")
        prev_ai, prev_fx = a, f