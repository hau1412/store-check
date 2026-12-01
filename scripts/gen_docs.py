#!/usr/bin/env python3
"""Sinh docs/danh-muc-quy-tac.md và docs/checklist.md từ rules.json để tài liệu luôn khớp với mã."""
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
TEN = {"apple": "Apple App Store", "google": "Google Play", "chung": "Chung cho cả hai kho", "vietnam": "Quy định tại Việt Nam"}
MUC = {"chan": "Chặn", "canh_bao": "Cảnh báo", "thu_cong": "Tự xác nhận"}
TIN = {"nguon_chinh_thuc": "Đã đối chiếu trang chính thức", "can_xac_minh": "Cần tự đối chiếu văn bản gốc"}
DAU = "<!-- Tệp này do scripts/gen_docs.py sinh ra. Đừng sửa tay; hãy sửa store_check/data/rules.json rồi chạy lại. -->\n\n"


def sinh() -> dict[str, str]:
    du_lieu = json.loads((GOC / "store_check/data/rules.json").read_text(encoding="utf-8"))
    quy_tac = du_lieu["quy_tac"]

    dm = [DAU + "# Danh mục quy tắc", "",
          f"Phiên bản dữ liệu {du_lieu['phien_ban']}, cập nhật ngày {du_lieu['cap_nhat']}. Tổng cộng {len(quy_tac)} quy tắc.", ""]
    cl = [DAU + "# Checklist trước khi gửi duyệt", "",
          "Dùng cho cả người không lập trình. Mục có chữ **(máy kiểm)** được lệnh `store-check scan` kiểm tự động; "
          "các mục còn lại bạn phải tự xác nhận.", ""]
    for nt in ("apple", "google", "chung", "vietnam"):
        cua_nt = [q for q in quy_tac if q["nen_tang"] == nt]
        dm += [f"## {TEN[nt]} ({len(cua_nt)} quy tắc)", "",
               "| Mã | Mức | Nhóm | Quy tắc | Kiểm |", "|---|---|---|---|---|"]
        dm += [f"| [{q['id']}](#{q['id'].lower()}) | {MUC[q['muc_do']]} | {q['nhom']} | {q['tieu_de']} | "
               f"{'Tự động' if q['kiem_tra'] else 'Thủ công'} |" for q in cua_nt]
        dm.append("")
        for q in cua_nt:
            dm += [f"### {q['id']}", "", f"**{q['tieu_de']}**", "", q["mo_ta"], "",
                   f"- Cách sửa: {q['cach_sua']}", f"- Căn cứ: {q['can_cu']}",
                   f"- Nguồn: <{q['nguon']}>", f"- Độ tin cậy: {TIN[q['do_tin_cay']]}", ""]
        cl += [f"## {TEN[nt]}", ""]
        nhom_da_in: list[str] = []
        for q in cua_nt:
            if q["nhom"] not in nhom_da_in:
                nhom_da_in.append(q["nhom"])
        for nhom in nhom_da_in:
            cl += [f"### {nhom}", ""]
            for q in cua_nt:
                if q["nhom"] == nhom:
                    may = " **(máy kiểm)**" if q["kiem_tra"] else ""
                    cl.append(f"- [ ] `{q['id']}` {q['tieu_de']}{may}")
            cl.append("")
    return {"docs/danh-muc-quy-tac.md": "\n".join(dm), "docs/checklist.md": "\n".join(cl)}


def main() -> int:
    kiem = "--check" in sys.argv
    lech = False
    for duong, noi_dung in sinh().items():
        tep = GOC / duong
        if kiem:
            if not tep.is_file() or tep.read_text(encoding="utf-8") != noi_dung:
                print(f"{duong} chưa khớp với rules.json; chạy: python3 scripts/gen_docs.py")
                lech = True
        else:
            tep.write_text(noi_dung, encoding="utf-8")
            print(f"đã ghi {duong}")
    return 1 if lech else 0


if __name__ == "__main__":
    raise SystemExit(main())
