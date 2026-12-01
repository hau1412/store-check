#!/usr/bin/env python3
"""Đóng gói từng skill trong skills/ thành tệp zip để tải lên claude.ai hoặc Claude Desktop.

Mỗi zip chứa một thư mục skill tự đủ: SKILL.md, scripts/chay.py và một bản gói store_check,
nên chạy được ở nơi không cài store-check.

    python3 scripts/build_skills.py              # ghi vào dist/skills/
    python3 scripts/build_skills.py --out THƯ_MỤC
"""
import argparse
import sys
import zipfile
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NGAY_CO_DINH = (2026, 1, 1, 0, 0, 0)  # cố định thời gian để zip giống nhau giữa các lần build


def _cac_tep(skill: Path):
    """(đường dẫn nguồn, đường dẫn trong zip) cho một skill."""
    for tep in sorted(skill.rglob("*")):
        if tep.is_file() and "__pycache__" not in tep.parts:
            yield tep, f"{skill.name}/{tep.relative_to(skill).as_posix()}"
    for tep in sorted((GOC / "store_check").rglob("*")):
        if tep.is_file() and tep.suffix in (".py", ".json") and "__pycache__" not in tep.parts:
            yield tep, f"{skill.name}/store_check/{tep.relative_to(GOC / 'store_check').as_posix()}"
    yield GOC / "LICENSE", f"{skill.name}/LICENSE"


def dong_goi(thu_muc_ra: Path) -> list[Path]:
    thu_muc_ra.mkdir(parents=True, exist_ok=True)
    da_ghi: list[Path] = []
    for skill in sorted(p for p in (GOC / "skills").iterdir() if (p / "SKILL.md").is_file()):
        tep_zip = thu_muc_ra / f"{skill.name}.zip"
        with zipfile.ZipFile(tep_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for nguon, ten in _cac_tep(skill):
                thong_tin = zipfile.ZipInfo(ten, NGAY_CO_DINH)
                thong_tin.compress_type = zipfile.ZIP_DEFLATED
                thong_tin.external_attr = (0o755 if nguon.suffix == ".py" else 0o644) << 16
                z.writestr(thong_tin, nguon.read_bytes())
        da_ghi.append(tep_zip)
    return da_ghi


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--out", default=str(GOC / "dist" / "skills"), help="Thư mục ghi zip (mặc định dist/skills)")
    a = p.parse_args()
    for tep in dong_goi(Path(a.out)):
        print(f"đã ghi {tep} ({tep.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
