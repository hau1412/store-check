#!/usr/bin/env python3
"""Chạy store-check từ thư mục skill mà không cần cài gói.

Tìm gói store_check ở thư mục skill (bản zip cho claude.ai) hoặc ở thư mục gốc plugin
(bản Claude Code), rồi chạy như lệnh `store-check`. Ví dụ:

    python3 scripts/chay.py scan <thư-mục-app> --json

Các bản chay.py trong mọi skill phải giống hệt nhau (có test kiểm tra).
"""
import sys
from pathlib import Path

for luong in (sys.stdout, sys.stderr):
    try:
        luong.reconfigure(encoding="utf-8")  # để in được tiếng Việt trên Windows
    except (AttributeError, ValueError):
        pass

for thu_muc in Path(__file__).resolve().parents:
    if (thu_muc / "store_check" / "__init__.py").is_file():
        sys.path.insert(0, str(thu_muc))
        break

try:
    from store_check.cli import main
except ImportError:
    sys.exit("Không tìm thấy gói store_check. Cài bằng: pip install git+https://github.com/hau1412/store-check.git")

raise SystemExit(main())
