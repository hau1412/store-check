"""Theo dõi thay đổi trên các trang chính sách chính thức và nhắc hạn chót."""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

from .engine import nap_du_lieu

TEP_TRANG_THAI = Path(".store-check") / "monitor-state.json"
TAC_NHAN = "store-check-monitor/1.0 (+https://github.com/)"


def _lam_sach(noi_dung: str) -> str:
    """Bỏ script, style, thẻ HTML và khoảng trắng để mã băm không đổi vì chi tiết trình bày."""
    noi_dung = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", noi_dung)
    noi_dung = re.sub(r"(?s)<!--.*?-->", " ", noi_dung)
    noi_dung = re.sub(r"<[^>]+>", " ", noi_dung)
    return re.sub(r"\s+", " ", html.unescape(noi_dung)).strip()


def _tai(url: str, thoi_gian_cho: int) -> str:
    yeu_cau = urllib.request.Request(url, headers={"User-Agent": TAC_NHAN, "Accept-Language": "vi,en;q=0.8"})
    with urllib.request.urlopen(yeu_cau, timeout=thoi_gian_cho) as tra_loi:
        return tra_loi.read(3_000_000).decode("utf-8", errors="ignore")


def theo_doi(thu_muc: str = ".", nguon: list[dict] | None = None, thoi_gian_cho: int = 25,
             ghi: bool = True) -> list[dict]:
    """So nội dung từng trang với lần chạy trước. Trả về danh sách kết quả từng nguồn."""
    nguon = nguon if nguon is not None else nap_du_lieu("sources.json")["nguon"]
    tep = Path(thu_muc) / TEP_TRANG_THAI
    cu: dict = {}
    if tep.is_file():
        try:
            cu = json.loads(tep.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cu = {}
    moi = dict(cu)
    ket_qua = []
    for n in nguon:
        muc = {"id": n["id"], "ten": n["ten"], "url": n["url"], "nhom": n.get("nhom", "")}
        try:
            van_ban = _lam_sach(_tai(n["url"], thoi_gian_cho))
            ma = hashlib.sha256(van_ban.encode("utf-8")).hexdigest()
            truoc = cu.get(n["id"], {})
            if not truoc:
                muc["trang_thai"] = "MOI"
            elif truoc.get("ma") != ma:
                muc["trang_thai"] = "THAY_DOI"
                muc["lan_truoc"] = truoc.get("ngay")
            else:
                muc["trang_thai"] = "KHONG_DOI"
            moi[n["id"]] = {"ma": ma, "ngay": dt.date.today().isoformat(), "do_dai": len(van_ban)}
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as loi:
            muc["trang_thai"] = "LOI"
            muc["loi"] = str(loi)
        ket_qua.append(muc)
    if ghi:
        tep.parent.mkdir(parents=True, exist_ok=True)
        tep.write_text(json.dumps(moi, ensure_ascii=False, indent=2), encoding="utf-8")
    return ket_qua


def han_chot(hom_nay: dt.date | None = None, trong_vong: int = 120) -> list[dict]:
    """Trả về các mốc kèm số ngày còn lại; mốc đã qua vẫn giữ để biết quy định đang có hiệu lực."""
    hom_nay = hom_nay or dt.date.today()
    kq = []
    for m in nap_du_lieu("deadlines.json")["moc"]:
        ngay = dt.date.fromisoformat(m["ngay"])
        con = (ngay - hom_nay).days
        if con < 0:
            tt = "DANG_HIEU_LUC"
        elif con <= trong_vong:
            tt = "SAP_TOI"
        else:
            tt = "CON_XA"
        kq.append({**m, "con_lai_ngay": con, "trang_thai": tt})
    return sorted(kq, key=lambda x: x["ngay"])
