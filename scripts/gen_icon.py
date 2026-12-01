#!/usr/bin/env python3
"""Vẽ icon plugin (.claude-plugin/icon.png): điện thoại có danh sách kiểm tra và dấu tích xanh.

Chỉ dùng thư viện chuẩn: mỗi hình được mô tả bằng hàm khoảng cách có dấu (SDF),
khử răng cưa bằng cách lấy độ phủ theo khoảng cách tới mép hình.

    python3 scripts/gen_icon.py
"""
import math
import struct
import sys
import zlib
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
CO = 1024

NEN_DAU, NEN_CUOI = (30, 64, 175), (14, 165, 233)   # xanh đậm -> xanh trời, theo đường chéo
TRANG = (255, 255, 255)
XANH_LA = (22, 163, 74)


def hop_bo_goc(x, y, cx, cy, nua_r, nua_c, r):
    qx, qy = abs(x - cx) - (nua_r - r), abs(y - cy) - (nua_c - r)
    return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - r


def doan(x, y, ax, ay, bx, by, day):
    """Đoạn thẳng đầu tròn, độ dày `day`."""
    px, py, dx, dy = x - ax, y - ay, bx - ax, by - ay
    t = max(0.0, min(1.0, (px * dx + py * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - dx * t, py - dy * t) - day / 2


def tron(x, y, cx, cy, r):
    return math.hypot(x - cx, y - cy) - r


def phu(d):
    return max(0.0, min(1.0, 0.5 - d))


def tron_mau(nen, mau, a):
    return tuple(n + (m - n) * a for n, m in zip(nen, mau))


# Bố cục trên lưới 1024 x 1024
DT = (440, 500, 220, 350, 70)            # điện thoại: tâm x, tâm y, nửa rộng, nửa cao, bo góc
VIEN_DT = 40
DONG = [(300, 560), (390, 520), (480, 470)]  # các dòng danh sách: y, x cuối
HUY_HIEU = (700, 730, 190)                # tâm x, tâm y, bán kính
VIEN_HH = 30
KHE = 22
DAU_TICH = [(605, 735), (672, 800), (795, 662)]


LECH_X, LECH_Y = 48, 28                   # dời cả hình về giữa khung


def mau_diem(x, y):
    t = (x + y) / (2 * CO)
    nen = c = tron_mau(NEN_DAU, NEN_CUOI, t)
    x, y = x + LECH_X, y + LECH_Y

    cx, cy, nr, nc, r = DT
    c = tron_mau(c, TRANG, phu(abs(hop_bo_goc(x, y, cx, cy, nr, nc, r)) - VIEN_DT / 2))
    c = tron_mau(c, TRANG, phu(doan(x, y, cx - 50, cy - nc + 45, cx + 50, cy - nc + 45, 18)))  # loa
    for dy, x_cuoi in DONG:
        c = tron_mau(c, TRANG, 0.85 * phu(tron(x, y, 330, dy, 20)))                          # ô đánh dấu
        c = tron_mau(c, TRANG, 0.85 * phu(doan(x, y, 380, dy, x_cuoi, dy, 28)))

    hx, hy, hr = HUY_HIEU
    c = tron_mau(c, nen, phu(tron(x, y, hx, hy, hr + VIEN_HH + KHE)))   # khe tách huy hiệu khỏi điện thoại
    c = tron_mau(c, TRANG, phu(tron(x, y, hx, hy, hr + VIEN_HH)))
    c = tron_mau(c, XANH_LA, phu(tron(x, y, hx, hy, hr)))
    (ax, ay), (bx, by), (ex, ey) = DAU_TICH
    d = min(doan(x, y, ax, ay, bx, by, 52), doan(x, y, bx, by, ex, ey, 52))
    return tron_mau(c, TRANG, phu(d))


def ghi_png(duong: Path) -> None:
    hang = bytearray()
    for y in range(CO):
        hang.append(0)
        for x in range(CO):
            hang.extend(int(round(k)) for k in mau_diem(x + 0.5, y + 0.5))

    def khoi(ten: bytes, du_lieu: bytes) -> bytes:
        return struct.pack(">I", len(du_lieu)) + ten + du_lieu + struct.pack(">I", zlib.crc32(ten + du_lieu))

    duong.write_bytes(b"\x89PNG\r\n\x1a\n" + khoi(b"IHDR", struct.pack(">IIBBBBB", CO, CO, 8, 2, 0, 0, 0))
                      + khoi(b"IDAT", zlib.compress(bytes(hang), 9)) + khoi(b"IEND", b""))


def main() -> int:
    ra = GOC / ".claude-plugin" / "icon.png"
    ghi_png(ra)
    print(f"đã ghi {ra.relative_to(GOC)} ({ra.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
