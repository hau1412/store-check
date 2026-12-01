"""Đọc một thư mục dự án app và gom nội dung theo từng "phạm vi" để các quy tắc tra cứu."""
from __future__ import annotations

import json
import os
import plistlib
import re
from dataclasses import dataclass, field
from pathlib import Path

BO_QUA_THU_MUC = {
    ".git", "node_modules", "Pods", "build", ".gradle", "DerivedData", ".dart_tool",
    "vendor", ".idea", "dist", ".expo", "Carthage", ".build", "__pycache__", ".venv",
    "venv", ".store-check", "xcuserdata", ".next", "coverage", "Library", "Temp", "obj",
}
DUOI_MA_NGUON = {
    ".swift", ".m", ".mm", ".h", ".kt", ".kts", ".java", ".dart", ".js", ".jsx", ".ts",
    ".tsx", ".cs", ".vue", ".cpp", ".c",
}
TEP_PHU_THUOC = {
    "Podfile", "Podfile.lock", "package.json", "pubspec.yaml", "Package.swift",
    "Package.resolved", "Cartfile", "Cartfile.resolved", "eas.json",
}
TEP_GRADLE = re.compile(r"(build|settings)\.gradle(\.kts)?$|libs\.versions\.toml$|gradle\.properties$")
THU_MUC_CHUOI = {"locales", "locale", "i18n", "l10n", "translations", "lang", "langs", "languages"}
TEP_KIEM_THU = re.compile(r"(^|/)(tests?|__tests__|integration_test|androidTest|e2e|[^/]*Tests)/|_test\.dart$|\.(test|spec)\.[jt]sx?$")
KICH_THUOC_TOI_DA = 1_500_000  # byte, bỏ qua tệp lớn hơn
SO_TEP_TOI_DA = 20_000


@dataclass
class TepVanBan:
    duong_dan: str  # tương đối so với gốc dự án
    noi_dung: str


@dataclass
class DuAn:
    goc: Path
    pham_vi: dict[str, list[TepVanBan]] = field(default_factory=dict)
    plist: dict = field(default_factory=dict)          # gộp khóa của các Info.plist của app
    plist_tep: list[str] = field(default_factory=list)
    manifest_tep: list[str] = field(default_factory=list)
    tat_ca_tep: list[str] = field(default_factory=list)
    co_ios: bool = False
    co_android: bool = False
    expo: dict | None = None          # nội dung khóa "expo" trong app.json nếu có
    expo_quan_ly: bool = False        # Expo không có thư mục ios/ android/ riêng
    khung: list[str] = field(default_factory=list)  # flutter, react-native, expo, unity, native
    cau_hinh: dict = field(default_factory=dict)

    def tep(self, *ten_pham_vi: str) -> list[TepVanBan]:
        kq: list[TepVanBan] = []
        for ten in ten_pham_vi:
            kq.extend(self.pham_vi.get(ten, []))
        return kq

    def van_ban(self, *ten_pham_vi: str) -> str:
        return "\n".join(t.noi_dung for t in self.tep(*ten_pham_vi))

    def tim(self, mau: list[str], ten_pham_vi: list[str], hoa_thuong: bool = False,
            toi_da: int = 3) -> list[str]:
        """Trả về danh sách bằng chứng dạng 'tệp:dòng: đoạn khớp'."""
        co = 0 if hoa_thuong else re.IGNORECASE
        bieu_thuc = re.compile("|".join(f"(?:{m})" for m in mau), co)
        bang_chung: list[str] = []
        for t in self.tep(*ten_pham_vi):
            for khop in bieu_thuc.finditer(t.noi_dung):
                dong = t.noi_dung.count("\n", 0, khop.start()) + 1
                doan = khop.group(0).strip().replace("\n", " ")[:60]
                bang_chung.append(f"{t.duong_dan}:{dong}: {doan}")
                break  # mỗi tệp một bằng chứng là đủ
            if len(bang_chung) >= toi_da:
                break
        return bang_chung


def _doc(duong: Path) -> str | None:
    try:
        if duong.stat().st_size > KICH_THUOC_TOI_DA:
            return None
        return duong.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def _la_tep_chuoi(tuong_doi: Path) -> bool:
    ten = tuong_doi.name
    if ten.endswith((".strings", ".xcstrings", ".arb", ".po")):
        return True
    if ten == "strings.xml" or (ten.endswith(".xml") and tuong_doi.parent.name.startswith("values")):
        return True
    if ten.endswith((".json", ".yaml", ".yml")):
        return any(p.lower() in THU_MUC_CHUOI for p in tuong_doi.parts[:-1])
    return False


def nap_cau_hinh(goc: Path) -> dict:
    tep = goc / ".store-check.json"
    if not tep.is_file():
        return {}
    try:
        return json.loads(tep.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as loi:
        raise SystemExit(f"Không đọc được .store-check.json: {loi}")


def quet_du_an(goc: str | os.PathLike) -> DuAn:
    goc_p = Path(goc).resolve()
    da = DuAn(goc=goc_p, cau_hinh=nap_cau_hinh(goc_p))
    pv: dict[str, list[TepVanBan]] = {k: [] for k in (
        "ma_nguon", "phu_thuoc", "gradle", "manifest", "plist_van_ban", "chuoi",
        "chuoi_ios", "metadata", "metadata_ios", "metadata_android", "privacy_manifest")}
    plist_ung_vien: list[tuple[str, dict]] = []
    dem = 0

    for thu_muc, cac_thu_muc, cac_tep in os.walk(goc_p):
        cac_thu_muc[:] = [d for d in cac_thu_muc if d not in BO_QUA_THU_MUC]
        for ten in cac_tep:
            dem += 1
            if dem > SO_TEP_TOI_DA:
                break
            day_du = Path(thu_muc) / ten
            tuong_doi = day_du.relative_to(goc_p)
            td = tuong_doi.as_posix()
            da.tat_ca_tep.append(td)
            duoi = day_du.suffix.lower()

            def them(pham_vi: str) -> None:
                nd = _doc(day_du)
                if nd is not None:
                    pv[pham_vi].append(TepVanBan(td, nd))

            if "fastlane/metadata" in td and duoi == ".txt":
                them("metadata")
                them("metadata_android" if "/android/" in f"/{td}" else "metadata_ios")
            elif ten == "Info.plist":
                them("plist_van_ban")
                try:
                    with open(day_du, "rb") as f:
                        plist_ung_vien.append((td, plistlib.load(f)))
                except Exception:
                    pass
            elif ten == "PrivacyInfo.xcprivacy":
                them("privacy_manifest")
            elif ten == "AndroidManifest.xml":
                if "/androidTest/" not in f"/{td}" and "/test/" not in f"/{td}":
                    them("manifest")
                    da.manifest_tep.append(td)
            elif ten in ("app.json", "app.config.js", "app.config.ts"):
                them("plist_van_ban")
                them("phu_thuoc")
            elif ten in TEP_PHU_THUOC:
                them("phu_thuoc")
            elif TEP_GRADLE.search(ten):
                them("gradle")
            elif _la_tep_chuoi(tuong_doi):
                them("chuoi")
                if ten.endswith((".strings", ".xcstrings")):
                    them("chuoi_ios")
            elif duoi in DUOI_MA_NGUON and not TEP_KIEM_THU.search(td):
                them("ma_nguon")
    da.pham_vi = pv

    # Info.plist của app chính: ưu tiên gói loại APPL, bỏ plist của test và extension
    chinh = [(t, p) for t, p in plist_ung_vien
             if isinstance(p, dict) and p.get("CFBundlePackageType") in (None, "APPL", "$(PRODUCT_BUNDLE_PACKAGE_TYPE)")
             and "Tests" not in t and "NSExtension" not in p]
    for t, p in (chinh or [(t, p) for t, p in plist_ung_vien if isinstance(p, dict)]):
        da.plist_tep.append(t)
        for k, v in p.items():
            da.plist.setdefault(k, v)

    # Expo
    app_json = goc_p / "app.json"
    if app_json.is_file():
        try:
            du_lieu = json.loads(app_json.read_text(encoding="utf-8"))
            if isinstance(du_lieu, dict) and isinstance(du_lieu.get("expo"), dict):
                da.expo = du_lieu["expo"]
                info = (da.expo.get("ios") or {}).get("infoPlist") or {}
                for k, v in info.items():
                    da.plist.setdefault(k, v)
        except (OSError, json.JSONDecodeError):
            pass

    ten_tep = set(da.tat_ca_tep)
    co_xcode = any(".xcodeproj/" in t or ".xcworkspace/" in t for t in ten_tep)
    co_gradle_app = any("com.android.application" in t.noi_dung for t in pv["gradle"])
    co_thu_muc_ios = any(re.search(r"(^|/)ios/(Podfile|Runner/|.+\.swift$)", t) for t in ten_tep)
    co_thu_muc_android = any(re.search(r"(^|/)android/(settings|build)\.gradle", t) for t in ten_tep)
    da.co_ios = co_xcode or bool(da.plist_tep) or da.expo is not None or co_thu_muc_ios
    da.co_android = bool(da.manifest_tep) or co_gradle_app or da.expo is not None or co_thu_muc_android
    da.expo_quan_ly = da.expo is not None and not co_xcode and not da.manifest_tep

    if "pubspec.yaml" in ten_tep:
        da.khung.append("flutter")
    goi = (goc_p / "package.json")
    if goi.is_file():
        nd = _doc(goi) or ""
        if '"expo"' in nd:
            da.khung.append("expo")
        if '"react-native"' in nd:
            da.khung.append("react-native")
    if any(t.endswith("ProjectSettings/ProjectVersion.txt") for t in ten_tep):
        da.khung.append("unity")
        da.co_ios = da.co_android = True
    if not da.khung and (da.co_ios or da.co_android):
        da.khung.append("native")
    return da
