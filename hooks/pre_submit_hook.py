#!/usr/bin/env python3
"""Hook PreToolUse cho Claude Code: chặn lệnh gửi duyệt khi store-check báo BỊ CHẶN.

Đọc JSON mô tả lời gọi công cụ từ stdin. Thoát mã 2 kèm thông báo trên stderr để chặn lệnh;
thoát mã 0 để cho qua. Đặt STORE_CHECK_SKIP=1 để tạm tắt.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

LENH_GUI_DUYET = re.compile(
    r"fastlane\s+(\w+\s+)?(deliver|upload_to_app_store|upload_to_testflight|pilot|supply|upload_to_play_store|release|beta)\b"
    r"|\beas\s+submit\b"
    r"|xcrun\s+(altool\s+--upload-app|notarytool\s+submit)"
    r"|xcodebuild\b.*-exportArchive"
    r"|gradlew?\b.*\bpublish\w*(Bundle|Apk|Apps)?\b"
    r"|\bflutter\s+build\s+(ipa|appbundle)\b.*--release.*&&.*upload",
    re.IGNORECASE)


def _moi_truong() -> dict:
    """Khi chạy trong plugin, gói store_check nằm ở thư mục gốc plugin, cạnh thư mục hooks/."""
    env = dict(os.environ)
    goc = Path(__file__).resolve().parent.parent
    if (goc / "store_check" / "__init__.py").is_file():
        env["PYTHONPATH"] = os.pathsep.join(p for p in (str(goc), env.get("PYTHONPATH")) if p)
    return env


def main() -> int:
    if os.environ.get("STORE_CHECK_SKIP") == "1":
        return 0
    try:
        du_lieu = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    lenh = (du_lieu.get("tool_input") or {}).get("command") or ""
    if not LENH_GUI_DUYET.search(lenh):
        return 0
    thu_muc = du_lieu.get("cwd") or os.getcwd()
    try:
        kq = subprocess.run([sys.executable, "-m", "store_check", "scan", thu_muc, "--json"],
                            capture_output=True, text=True, timeout=120, env=_moi_truong())
    except (OSError, subprocess.SubprocessError) as loi:
        print(f"store-check: không chạy được ({loi}); cho lệnh đi tiếp.", file=sys.stderr)
        return 0
    if kq.returncode not in (0, 2, 3):  # 1 = Python lỗi (scan không dùng --strict)
        print(f"store-check: lỗi khi quét ({kq.stderr.strip()[-300:]}); cho lệnh đi tiếp.", file=sys.stderr)
        return 0
    if kq.returncode != 2:
        return 0
    try:
        bao_cao = json.loads(kq.stdout)
    except json.JSONDecodeError:
        return 0
    chan = [k for k in bao_cao["ket_qua"] if k["trang_thai"] == "LOI" and k["muc_do"] == "chan"]
    dong = [f"store-check: BỊ CHẶN, có {len(chan)} lỗi phải sửa trước khi gửi duyệt:"]
    dong += [f"  - {k['id']} {k['tieu_de']}" for k in chan]
    dong.append("Dùng skill store-check hoặc chạy `store-check scan .` để xem chi tiết. Đặt STORE_CHECK_SKIP=1 nếu người dùng muốn gửi bất chấp.")
    print("\n".join(dong), file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
