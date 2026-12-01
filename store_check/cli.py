"""Giao diện dòng lệnh của store-check."""
from __future__ import annotations

import argparse
import json
import os
import sys

from . import __version__
from .checks import DAT
from .engine import BO_QUA, NHAN_KET_LUAN, BaoCao, KetQuaQuyTac, nap_du_lieu, nap_quy_tac, quet
from .monitor import han_chot, theo_doi

TEN_NEN_TANG = {"apple": "Apple App Store", "google": "Google Play", "vietnam": "Quy định tại Việt Nam",
                "chung": "Chung cho cả hai kho"}
THU_TU = ["apple", "google", "chung", "vietnam"]


class Mau:
    def __init__(self, bat: bool):
        self.bat = bat

    def __call__(self, ma: str, chu: str) -> str:
        return f"\033[{ma}m{chu}\033[0m" if self.bat else chu


def _muc(k: KetQuaQuyTac, nhan: str, mau: Mau, ma_mau: str, day_du: bool = True) -> list[str]:
    q = k.quy_tac
    dong = [f"  {mau(ma_mau, nhan)} {mau('1', q['id'])}  {q['tieu_de']}"]
    for bc in k.bang_chung:
        dong.append(f"      tại: {bc}")
    if k.ghi_chu:
        dong.append(f"      ghi chú: {k.ghi_chu}")
    if day_du:
        dong.append(f"      vì sao: {q['mo_ta']}")
        dong.append(f"      cách sửa: {q['cach_sua']}")
        tin_cay = "" if q["do_tin_cay"] == "nguon_chinh_thuc" else " (cần tự đối chiếu văn bản gốc)"
        dong.append(f"      căn cứ: {q['can_cu']}{tin_cay}")
        dong.append(f"      nguồn: {q['nguon']}")
    return dong


def in_bao_cao(bc: BaoCao, mau: Mau, gon: bool = False) -> str:
    da = bc.du_an
    ra = [mau("1", f"store-check {__version__}"), f"Dự án: {da.goc}"]
    nen = [n for n, co in (("iOS", da.co_ios), ("Android", da.co_android)) if co]
    ra.append(f"Phát hiện: {', '.join(nen) or 'không thấy dự án iOS hay Android'}"
              + (f" ({', '.join(da.khung)})" if da.khung else ""))
    ra.append("")

    def nhom(tieu_de: str, muc: list[KetQuaQuyTac], nhan: str, ma_mau: str, day_du: bool) -> None:
        if not muc:
            return
        ra.append(mau("1", f"{tieu_de} ({len(muc)})"))
        for nt in THU_TU:
            cua_nt = [k for k in muc if k.quy_tac["nen_tang"] == nt]
            if cua_nt:
                ra.append(f" {TEN_NEN_TANG[nt]}")
                for k in cua_nt:
                    ra.extend(_muc(k, nhan, mau, ma_mau, day_du))
        ra.append("")

    nhom("PHẢI SỬA TRƯỚC KHI GỬI DUYỆT", bc.chan, "[CHẶN]", "31;1", True)
    nhom("NÊN XEM LẠI", bc.canh_bao, "[CẢNH BÁO]", "33;1", not gon)
    nhom("TỰ XÁC NHẬN (máy không kiểm được)", bc.thu_cong, "[THỦ CÔNG]", "36", False)
    bo_qua = bc.loc(BO_QUA)
    if bo_qua:
        ra.append(mau("1", f"ĐÃ BỎ QUA ({len(bo_qua)})"))
        ra.extend(f"  {k.quy_tac['id']}  {k.ghi_chu}" for k in bo_qua)
        ra.append("")
    if bc.sdk:
        ra.append(mau("1", "SDK có thu thập dữ liệu (đối chiếu với nhãn quyền riêng tư và Data safety)"))
        ra.append("  " + ", ".join(bc.sdk))
        ra.append("")

    kl = bc.ket_luan
    ma_mau = {"BLOCKED": "41;97;1", "CLEAR": "42;97;1", "NOT_CHECKED": "43;30;1"}[kl]
    ra.append(mau(ma_mau, f" KẾT LUẬN: {NHAN_KET_LUAN[kl]} ({kl}) ")
              + f"  {len(bc.chan)} lỗi chặn, {len(bc.canh_bao)} cảnh báo, "
                f"{len(bc.thu_cong)} mục tự xác nhận, {len(bc.loc(DAT))} mục đạt")
    if kl == "NOT_CHECKED":
        ra.append("Không tìm thấy dự án iOS hay Android trong thư mục này. Hãy trỏ tới thư mục gốc của app.")
    elif kl == "CLEAR":
        ra.append("Máy không thấy lỗi chặn. Bạn vẫn phải tự xác nhận các mục thủ công ở trên trước khi gửi.")
    ra.append("Lưu ý: đây là công cụ hỗ trợ, không phải tư vấn pháp lý và không bảo đảm app được duyệt.")
    return "\n".join(ra)


def bao_cao_markdown(bc: BaoCao) -> str:
    d = bc.dict()
    ra = ["# Báo cáo store-check", "",
          f"**Kết luận: {d['ket_luan_tieng_viet']} ({d['ket_luan']})**", "",
          f"- Lỗi chặn: {d['tom_tat']['chan']}", f"- Cảnh báo: {d['tom_tat']['canh_bao']}",
          f"- Mục tự xác nhận: {d['tom_tat']['thu_cong']}", f"- Mục đạt: {d['tom_tat']['dat']}", ""]
    for tieu_de, muc in (("Phải sửa trước khi gửi duyệt", bc.chan), ("Nên xem lại", bc.canh_bao)):
        if not muc:
            continue
        ra += [f"## {tieu_de}", ""]
        for k in muc:
            q = k.quy_tac
            ra += [f"### {q['id']}: {q['tieu_de']}", "", q["mo_ta"], ""]
            ra += [f"- Tại: `{b}`" for b in k.bang_chung]
            if k.ghi_chu:
                ra.append(f"- Ghi chú: {k.ghi_chu}")
            ra += [f"- Cách sửa: {q['cach_sua']}", f"- Căn cứ: {q['can_cu']}", f"- Nguồn: <{q['nguon']}>", ""]
    if bc.thu_cong:
        ra += ["## Tự xác nhận", ""]
        ra += [f"- [ ] **{k.quy_tac['id']}** {k.quy_tac['tieu_de']}" + (f" ({k.ghi_chu})" if k.ghi_chu else "")
               for k in bc.thu_cong]
        ra.append("")
    if bc.sdk:
        ra += ["## SDK có thu thập dữ liệu", "", ", ".join(bc.sdk), ""]
    ra.append("_Công cụ hỗ trợ, không phải tư vấn pháp lý và không bảo đảm app được duyệt._")
    return "\n".join(ra) + "\n"


def lenh_scan(a: argparse.Namespace) -> int:
    if not os.path.isdir(a.duong_dan):
        print(f"Không tìm thấy thư mục: {a.duong_dan}", file=sys.stderr)
        return 3
    chi = set(a.only.split(",")) if a.only else None
    if chi:
        chi.add("chung")
    bc = quet(a.duong_dan, chi)
    if a.markdown:
        with open(a.markdown, "w", encoding="utf-8") as f:
            f.write(bao_cao_markdown(bc))
    if a.json:
        print(json.dumps(bc.dict(), ensure_ascii=False, indent=2))
    else:
        print(in_bao_cao(bc, Mau(sys.stdout.isatty() and not a.no_color), a.gon))
        if a.markdown:
            print(f"Đã ghi báo cáo Markdown: {a.markdown}")
    return bc.ma_thoat(a.strict)


def lenh_rules(a: argparse.Namespace) -> int:
    quy_tac = [q for q in nap_quy_tac() if not a.nen_tang or q["nen_tang"] == a.nen_tang]
    if a.tim:
        # tìm theo mã hướng dẫn trong thư từ chối ("5.1.1", "ITMS-91053") hoặc từ khóa
        tu = a.tim.lower()
        quy_tac = [q for q in quy_tac if any(tu in q[k].lower() for k in ("id", "nhom", "tieu_de", "mo_ta", "can_cu"))]
    if a.id:
        quy_tac = [q for q in quy_tac if q["id"].lower() == a.id.lower()]
        if not quy_tac:
            print(f"Không có quy tắc {a.id}", file=sys.stderr)
            return 1
    if a.json:
        print(json.dumps(quy_tac, ensure_ascii=False, indent=2))
        return 0
    nhan = {"chan": "CHẶN", "canh_bao": "CẢNH BÁO", "thu_cong": "THỦ CÔNG"}
    for q in quy_tac:
        tu_dong = "tự động" if q["kiem_tra"] else "tự xác nhận"
        print(f"{q['id']:8} {nhan[q['muc_do']]:9} {tu_dong:11} {q['tieu_de']}")
        if a.id:
            print(f"\n{q['mo_ta']}\n\nCách sửa: {q['cach_sua']}\nCăn cứ: {q['can_cu']}\nNguồn: {q['nguon']}")
    if not a.id:
        print(f"\n{len(quy_tac)} quy tắc. Xem chi tiết: store-check rules --id <MÃ>")
    return 0


def lenh_deadlines(a: argparse.Namespace) -> int:
    moc = han_chot(trong_vong=a.days)
    if a.json:
        print(json.dumps(moc, ensure_ascii=False, indent=2))
        return 0
    mau = Mau(sys.stdout.isatty())
    sap_toi = [m for m in moc if m["trang_thai"] == "SAP_TOI"]
    print(mau("1", f"Sắp tới trong {a.days} ngày ({len(sap_toi)})"))
    for m in sap_toi:
        print(f"  {m['ngay']}  còn {m['con_lai_ngay']:>3} ngày  [{m['nen_tang']}] {m['tieu_de']}")
    if not sap_toi:
        print("  (không có)")
    xa = [m for m in moc if m["trang_thai"] == "CON_XA"]
    if xa:
        print(mau("1", f"\nXa hơn ({len(xa)})"))
        for m in xa:
            print(f"  {m['ngay']}  còn {m['con_lai_ngay']:>3} ngày  [{m['nen_tang']}] {m['tieu_de']}")
    if a.all:
        print(mau("1", "\nĐang có hiệu lực"))
        for m in moc:
            if m["trang_thai"] == "DANG_HIEU_LUC":
                print(f"  {m['ngay']}  [{m['nen_tang']}] {m['tieu_de']}")
    cap_nhat = nap_du_lieu("deadlines.json")["cap_nhat"]
    print(f"\nDữ liệu cập nhật ngày {cap_nhat}. Chạy `store-check monitor` để biết trang nguồn có đổi không.")
    return 0


def lenh_monitor(a: argparse.Namespace) -> int:
    nguon = nap_du_lieu("sources.json")["nguon"]
    tep_cau_hinh = os.path.join(a.duong_dan, ".store-check.json")
    if os.path.isfile(tep_cau_hinh):
        with open(tep_cau_hinh, encoding="utf-8") as f:
            nguon = nguon + (json.load(f).get("nguon_theo_doi") or [])
    kq = theo_doi(a.duong_dan, nguon, a.timeout)
    if a.json:
        print(json.dumps(kq, ensure_ascii=False, indent=2))
    else:
        nhan = {"MOI": "lần đầu ghi nhận", "THAY_DOI": "ĐÃ THAY ĐỔI", "KHONG_DOI": "không đổi", "LOI": "không tải được"}
        for m in kq:
            them = f" (so với {m['lan_truoc']})" if m.get("lan_truoc") else ""
            them += f": {m['loi']}" if m.get("loi") else ""
            print(f"  {nhan[m['trang_thai']]:18} {m['ten']}{them}\n{'':21}{m['url']}")
        doi = [m for m in kq if m["trang_thai"] == "THAY_DOI"]
        if doi:
            print(f"\n{len(doi)} trang đã thay đổi. Hãy đọc lại và cập nhật rules.json, deadlines.json nếu cần.")
        else:
            print("\nKhông có trang nào thay đổi so với lần chạy trước.")
    return 1 if any(m["trang_thai"] == "THAY_DOI" for m in kq) else 0


def tao_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="store-check",
        description="Kiểm tra app iOS và Android trước khi gửi lên App Store và Google Play, kèm quy định tại Việt Nam.")
    p.add_argument("--version", action="version", version=f"store-check {__version__}")
    con = p.add_subparsers(dest="lenh", required=True)

    s = con.add_parser("scan", help="Quét một thư mục dự án")
    s.add_argument("duong_dan", nargs="?", default=".", help="Thư mục gốc của app (mặc định: thư mục hiện tại)")
    s.add_argument("--json", action="store_true", help="In kết quả dạng JSON")
    s.add_argument("--markdown", metavar="TỆP", help="Ghi thêm báo cáo Markdown ra tệp")
    s.add_argument("--only", metavar="DS", help="Chỉ chạy một số nhóm: apple,google,vietnam")
    s.add_argument("--strict", action="store_true", help="Có cảnh báo cũng trả mã thoát 1")
    s.add_argument("--gon", action="store_true", help="Rút gọn phần cảnh báo")
    s.add_argument("--no-color", action="store_true", help="Không tô màu")
    s.set_defaults(ham=lenh_scan)

    r = con.add_parser("rules", help="Liệt kê các quy tắc")
    r.add_argument("--nen-tang", choices=["apple", "google", "vietnam", "chung"])
    r.add_argument("--id", help="Xem chi tiết một quy tắc")
    r.add_argument("--tim", metavar="TỪ", help="Lọc theo mã hướng dẫn hoặc từ khóa, ví dụ \"5.1.1\", \"ITMS-91053\", \"xóa tài khoản\"")
    r.add_argument("--json", action="store_true")
    r.set_defaults(ham=lenh_rules)

    d = con.add_parser("deadlines", help="Xem các hạn chót chính sách")
    d.add_argument("--days", type=int, default=120, help="Khoảng ngày được coi là sắp tới (mặc định 120)")
    d.add_argument("--all", action="store_true", help="Hiện cả các mốc đã có hiệu lực")
    d.add_argument("--json", action="store_true")
    d.set_defaults(ham=lenh_deadlines)

    m = con.add_parser("monitor", help="Kiểm tra các trang chính sách chính thức có thay đổi không")
    m.add_argument("duong_dan", nargs="?", default=".", help="Nơi lưu trạng thái (.store-check/)")
    m.add_argument("--timeout", type=int, default=25)
    m.add_argument("--json", action="store_true")
    m.set_defaults(ham=lenh_monitor)
    return p


def main(argv: list[str] | None = None) -> int:
    a = tao_parser().parse_args(argv)
    return a.ham(a)


if __name__ == "__main__":
    raise SystemExit(main())
