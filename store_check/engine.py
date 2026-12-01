"""Chạy bộ quy tắc trên một dự án và đưa ra kết luận."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from importlib import resources

from . import checks
from .checks import DAT, KAD, LOI, THU_CONG
from .project import DuAn, quet_du_an

BO_QUA, CAN_XEM = "BO_QUA", "CAN_XEM"
BI_CHAN, DAT_YEU_CAU, CHUA_KIEM_TRA = "BLOCKED", "CLEAR", "NOT_CHECKED"
MA_THOAT = {DAT_YEU_CAU: 0, BI_CHAN: 2, CHUA_KIEM_TRA: 3}
NHAN_KET_LUAN = {BI_CHAN: "BỊ CHẶN", DAT_YEU_CAU: "ĐẠT", CHUA_KIEM_TRA: "CHƯA KIỂM TRA"}


def nap_du_lieu(ten: str) -> dict:
    return json.loads(resources.files("store_check").joinpath("data", ten).read_text(encoding="utf-8"))


def nap_quy_tac() -> list[dict]:
    return nap_du_lieu("rules.json")["quy_tac"]


@dataclass
class KetQuaQuyTac:
    quy_tac: dict
    trang_thai: str
    bang_chung: list[str] = field(default_factory=list)
    ghi_chu: str = ""

    def dict(self) -> dict:
        q = self.quy_tac
        return {"id": q["id"], "nen_tang": q["nen_tang"], "nhom": q["nhom"], "muc_do": q["muc_do"],
                "trang_thai": self.trang_thai, "tieu_de": q["tieu_de"], "mo_ta": q["mo_ta"],
                "cach_sua": q["cach_sua"], "can_cu": q["can_cu"], "nguon": q["nguon"],
                "do_tin_cay": q["do_tin_cay"], "bang_chung": self.bang_chung, "ghi_chu": self.ghi_chu}


@dataclass
class BaoCao:
    du_an: DuAn
    ket_qua: list[KetQuaQuyTac]
    sdk: list[str]

    def loc(self, trang_thai: str, muc_do: str | None = None) -> list[KetQuaQuyTac]:
        return [k for k in self.ket_qua if k.trang_thai == trang_thai
                and (muc_do is None or k.quy_tac["muc_do"] == muc_do)]

    @property
    def chan(self) -> list[KetQuaQuyTac]:
        return self.loc(LOI, "chan")

    @property
    def canh_bao(self) -> list[KetQuaQuyTac]:
        return self.loc(LOI, "canh_bao") + self.loc(CAN_XEM)

    @property
    def thu_cong(self) -> list[KetQuaQuyTac]:
        return self.loc(THU_CONG)

    @property
    def ket_luan(self) -> str:
        if not (self.du_an.co_ios or self.du_an.co_android):
            return CHUA_KIEM_TRA
        return BI_CHAN if self.chan else DAT_YEU_CAU

    def ma_thoat(self, nghiem_ngat: bool = False) -> int:
        ma = MA_THOAT[self.ket_luan]
        if ma == 0 and nghiem_ngat and self.canh_bao:
            return 1
        return ma

    def dict(self) -> dict:
        da = self.du_an
        return {
            "ket_luan": self.ket_luan,
            "ket_luan_tieng_viet": NHAN_KET_LUAN[self.ket_luan],
            "du_an": {"duong_dan": str(da.goc), "ios": da.co_ios, "android": da.co_android, "khung": da.khung},
            "tom_tat": {"chan": len(self.chan), "canh_bao": len(self.canh_bao),
                        "thu_cong": len(self.thu_cong), "dat": len(self.loc(DAT)),
                        "bo_qua": len(self.loc(BO_QUA))},
            "sdk_phat_hien": self.sdk,
            "ket_qua": [k.dict() for k in self.ket_qua if k.trang_thai != KAD],
        }


def _ap_dung(q: dict, da: DuAn, chi_nen_tang: set[str] | None) -> bool:
    nt = q["nen_tang"]
    if chi_nen_tang and nt not in chi_nen_tang:
        return False
    if nt == "apple":
        return da.co_ios
    if nt == "google":
        return da.co_android
    if nt == "vietnam":
        return "VN" in da.cau_hinh.get("thi_truong", ["VN"])
    return True


def _chay(q: dict, da: DuAn) -> KetQuaQuyTac:
    kt = q.get("kiem_tra")
    ep_loai = q.get("loai_app") in (da.cau_hinh.get("loai_app") or [])
    if kt is None:
        # quy tắc gắn với một loại app chỉ hiện khi người dùng khai báo loại đó
        if q.get("loai_app") and not ep_loai and not (q["loai_app"] == "game" and checks.la_game(da)):
            return KetQuaQuyTac(q, KAD)
        return KetQuaQuyTac(q, THU_CONG)

    loai = kt["loai"]
    hoa_thuong = bool(kt.get("phan_biet_hoa_thuong"))

    def khop(phan: dict | list) -> list[str]:
        """`phan` là một nhóm {pham_vi, mau} hoặc danh sách nhiều nhóm (khớp một nhóm là đủ)."""
        bang_chung: list[str] = []
        for nhom in (phan if isinstance(phan, list) else [phan]):
            bang_chung += da.tim(nhom["mau"], nhom["pham_vi"], hoa_thuong)
        return bang_chung[:3]

    if loai == "tuy_bien":
        tt, bc, gc = checks.HAM[kt["ham"]](da)
        return KetQuaQuyTac(q, tt, bc, gc)

    if loai == "cam":
        bc = da.tim(kt["mau"], kt["pham_vi"], hoa_thuong)
        return KetQuaQuyTac(q, LOI if bc else DAT, bc)

    if loai == "yeu_cau":
        if not da.tep(*kt["pham_vi"]):
            return KetQuaQuyTac(q, THU_CONG, ghi_chu="Không có tệp phù hợp để kiểm tra.")
        return KetQuaQuyTac(q, DAT if da.tim(kt["mau"], kt["pham_vi"], hoa_thuong, 1) else LOI)

    if loai == "quyen_android":
        co = sorted(checks.quyen_android(da) & set(kt["quyen"]))
        return KetQuaQuyTac(q, LOI if co else DAT, [f"AndroidManifest.xml: {x}" for x in co])

    kich_hoat = khop(kt["kich_hoat"]) if "kich_hoat" in kt else None

    if loai == "plist_khoa":
        if kich_hoat is not None and not kich_hoat:
            return KetQuaQuyTac(q, KAD)
        if kt.get("bo_qua_expo") and da.expo_quan_ly:
            return KetQuaQuyTac(q, KAD)
        if checks._co_khoa(da, kt["khoa"]):
            return KetQuaQuyTac(q, DAT)
        if not da.plist_tep and not da.expo:
            return KetQuaQuyTac(q, THU_CONG, kich_hoat or [], "Không tìm thấy Info.plist của app (có thể do Xcode tự sinh); kiểm tra INFOPLIST_KEY_* trong cấu hình build.")
        return KetQuaQuyTac(q, LOI, kich_hoat or [])

    if loai == "nhac_khi":
        if kich_hoat or ep_loai:
            return KetQuaQuyTac(q, CAN_XEM, kich_hoat or [".store-check.json: loai_app"])
        return KetQuaQuyTac(q, KAD)

    if loai == "kich_hoat_yeu_cau":
        if not kich_hoat and not ep_loai:
            return KetQuaQuyTac(q, KAD)
        if khop(kt["yeu_cau"]):
            return KetQuaQuyTac(q, DAT)
        return KetQuaQuyTac(q, LOI, kich_hoat or [])

    raise ValueError(f"Loại kiểm tra không hỗ trợ: {loai} ({q['id']})")


def quet(duong_dan: str, chi_nen_tang: set[str] | None = None) -> BaoCao:
    da = quet_du_an(duong_dan)
    bo_qua: dict = da.cau_hinh.get("bo_qua") or {}
    ket_qua: list[KetQuaQuyTac] = []
    for q in nap_quy_tac():
        if not _ap_dung(q, da, chi_nen_tang):
            continue
        if q["id"] in bo_qua:
            ket_qua.append(KetQuaQuyTac(q, BO_QUA, ghi_chu=f"Bỏ qua theo .store-check.json: {bo_qua[q['id']]}"))
            continue
        ket_qua.append(_chay(q, da))
    return BaoCao(da, ket_qua, checks.danh_muc_sdk(da))
