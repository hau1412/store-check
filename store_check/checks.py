"""Các phép kiểm tra tùy biến mà mẫu regex chung không diễn tả được."""
from __future__ import annotations

import re
import shutil
import struct
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from .project import DuAn

DAT, LOI, KAD, THU_CONG = "DAT", "LOI", "KHONG_AP_DUNG", "THU_CONG"
ANDROID_NS = "{http://schemas.android.com/apk/res/android}"

# (trạng thái, bằng chứng, ghi chú)
KetQua = tuple[str, list[str], str]


def _co_khoa(da: DuAn, khoa: str) -> bool:
    """`khoa` có thể là nhiều khóa nối bằng | (chỉ cần một)."""
    van_ban = da.van_ban("plist_van_ban")
    return any(k in da.plist or k in van_ban for k in khoa.split("|"))


# ---------------------------------------------------------------- Apple

def xcode_sdk(da: DuAn) -> KetQua:
    if "expo" in da.khung:
        nd = da.van_ban("phu_thuoc")
        khop = re.search(r'"expo"\s*:\s*"[~^]?(\d+)', nd)
        eas = next((t.noi_dung for t in da.tep("phu_thuoc") if t.duong_dan.endswith("eas.json")), "")
        if khop and int(khop.group(1)) < 54 and not re.search(r"xcode-26|\"latest\"", eas):
            return LOI, [f"package.json: expo {khop.group(1)}"], \
                "Expo SDK dưới 54 mặc định build bằng Xcode cũ; nâng SDK hoặc đặt image Xcode 26 trong eas.json."
        if khop and int(khop.group(1)) >= 54:
            return DAT, [], ""
    if shutil.which("xcodebuild"):
        try:
            ra = subprocess.run(["xcodebuild", "-version"], capture_output=True, text=True, timeout=20).stdout
            khop = re.search(r"Xcode (\d+)", ra)
            if khop:
                if int(khop.group(1)) < 26:
                    return LOI, [f"xcodebuild: Xcode {khop.group(1)}"], ""
                return DAT, [], ""
        except (OSError, subprocess.SubprocessError):
            pass
    return THU_CONG, [], "Không xác định được phiên bản Xcode trên máy này; hãy tự kiểm tra máy build hoặc CI."


IOS_KHOA_KHAC = [
    ("NSBluetoothAlwaysUsageDescription", ["CBCentralManager", "CBPeripheralManager", "flutter_blue", "react-native-ble", "flutter_reactive_ble"]),
    ("NSFaceIDUsageDescription", ["LAContext", "local_auth", "expo-local-authentication", "react-native-biometrics", "react-native-touch-id"]),
    ("NSCalendarsFullAccessUsageDescription|NSCalendarsUsageDescription|NSCalendarsWriteOnlyAccessUsageDescription", ["EKEventStore", "device_calendar", "expo-calendar", "react-native-calendar-events"]),
    ("NSMotionUsageDescription", ["CMMotionActivityManager", "CMPedometer", "pedometer", "expo-sensors"]),
    ("NSHealthShareUsageDescription", ["HKHealthStore", r"health:\s*\^", "react-native-health"]),
    ("NSSpeechRecognitionUsageDescription", ["SFSpeechRecognizer", "speech_to_text"]),
    ("NSLocalNetworkUsageDescription", ["NWBrowser", "NetServiceBrowser", "NSBonjourServices"]),
]


def ios_khoa_khac(da: DuAn) -> KetQua:
    thieu: list[str] = []
    kich_hoat = False
    for khoa, mau in IOS_KHOA_KHAC:
        bc = da.tim(mau, ["ma_nguon", "phu_thuoc"], toi_da=1)
        if bc:
            kich_hoat = True
            if not _co_khoa(da, khoa):
                thieu.append(f"thiếu {khoa.split('|')[0]} (dùng tại {bc[0]})")
    if not kich_hoat:
        return KAD, [], ""
    return (LOI, thieu, "") if thieu else (DAT, [], "")


def ios_chuoi_muc_dich_ngan(da: DuAn) -> KetQua:
    ngan = [f"{k}: \"{v}\"" for k, v in da.plist.items()
            if k.endswith("UsageDescription") and isinstance(v, str)
            and not v.startswith("$(") and len(v.strip()) < 20]
    co = any(k.endswith("UsageDescription") for k in da.plist)
    if not co:
        return KAD, [], ""
    return (LOI, ngan[:5], "") if ngan else (DAT, [], "")


LY_DO_API = {
    "NSPrivacyAccessedAPICategoryUserDefaults": [r"\bUserDefaults\b", "NSUserDefaults", r"@AppStorage"],
    "NSPrivacyAccessedAPICategoryFileTimestamp": ["creationDate", "modificationDate", "NSFileModificationDate", "contentModificationDateKey"],
    "NSPrivacyAccessedAPICategorySystemBootTime": ["systemUptime", "mach_absolute_time"],
    "NSPrivacyAccessedAPICategoryDiskSpace": ["volumeAvailableCapacity", "NSFileSystemFreeSize", "systemFreeSize"],
    "NSPrivacyAccessedAPICategoryActiveKeyboards": ["activeInputModes"],
}


def ios_privacy_manifest(da: DuAn) -> KetQua:
    if da.expo_quan_ly:
        return KAD, [], "Expo tự sinh privacy manifest khi prebuild; khai báo thêm trong ios.privacyManifests nếu cần."
    manifest = da.van_ban("privacy_manifest")
    native = [t for t in da.tep("ma_nguon") if t.duong_dan.endswith((".swift", ".m", ".mm"))]
    can: dict[str, str] = {}
    for loai, mau in LY_DO_API.items():
        bieu_thuc = re.compile("|".join(mau))
        for t in native:
            if bieu_thuc.search(t.noi_dung):
                can[loai] = t.duong_dan
                break
    if "react-native" in da.khung:
        # lõi React Native liên kết tĩnh vào app và có dùng UserDefaults, nên app phải tự khai báo
        can.setdefault("NSPrivacyAccessedAPICategoryUserDefaults", "thư viện lõi của React Native")
    if not can:
        return KAD, [], ""
    if not manifest:
        return LOI, [f"{loai.replace('NSPrivacyAccessedAPICategory', '')} dùng tại {noi}" for loai, noi in can.items()], \
            "Không tìm thấy PrivacyInfo.xcprivacy trong dự án."
    thieu = [f"manifest chưa khai báo {loai} (dùng tại {noi})" for loai, noi in can.items() if loai not in manifest]
    return (LOI, thieu, "") if thieu else (DAT, [], "")


def _png_ihdr(duong: Path) -> tuple[int, int, int] | None:
    try:
        with open(duong, "rb") as f:
            dau = f.read(26)
    except OSError:
        return None
    if len(dau) < 26 or dau[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    rong, cao = struct.unpack(">II", dau[16:24])
    return rong, cao, dau[25]


def ios_icon_alpha(da: DuAn) -> KetQua:
    ung_vien = [t for t in da.tat_ca_tep if ".appiconset/" in t and t.lower().endswith(".png")]
    if da.expo:
        bieu_tuong = (da.expo.get("ios") or {}).get("icon") or da.expo.get("icon")
        if isinstance(bieu_tuong, str):
            ung_vien.append(bieu_tuong.lstrip("./"))
    if not ung_vien:
        return KAD, [], ""
    loi, co_1024 = [], False
    for t in ung_vien:
        thong_tin = _png_ihdr(da.goc / t)
        if thong_tin and thong_tin[0] == 1024 and thong_tin[1] == 1024:
            co_1024 = True
            if thong_tin[2] in (4, 6):
                loi.append(f"{t}: PNG có kênh alpha")
    if loi:
        return LOI, loi, ""
    if not co_1024:
        return THU_CONG, [], "Không tìm thấy biểu tượng PNG 1024x1024 để kiểm tra."
    return DAT, [], ""


def ios_ats(da: DuAn) -> KetQua:
    ats = da.plist.get("NSAppTransportSecurity")
    if isinstance(ats, dict) and ats.get("NSAllowsArbitraryLoads") is True:
        return LOI, ["Info.plist: NSAllowsArbitraryLoads = true"], ""
    return DAT, [], ""


CHE_DO_NEN = {
    "location": ["allowsBackgroundLocationUpdates", "startMonitoringSignificantLocationChanges", "background_?location", "geolocator", "expo-location", "background-geolocation", "expo-task-manager"],
    "audio": ["AVAudioSession", "AVPlayer", "just_audio", "audio_service", "track-player", "expo-av", "expo-audio", "audioplayers", "webrtc", "agora"],
    "voip": ["PushKit", "PKPushRegistry", "CallKit", "callkeep"],
    "bluetooth-central": ["CBCentralManager", "flutter_blue", "react-native-ble", "flutter_reactive_ble"],
}


def ios_background_modes(da: DuAn) -> KetQua:
    che_do = da.plist.get("UIBackgroundModes")
    if not isinstance(che_do, list) or not che_do:
        return KAD, [], ""
    thua = [f"UIBackgroundModes có \"{m}\" nhưng không thấy mã dùng tới"
            for m in che_do if m in CHE_DO_NEN and not da.tim(CHE_DO_NEN[m], ["ma_nguon", "phu_thuoc"], toi_da=1)]
    return (LOI, thua, "") if thua else (DAT, [], "")


def vo_boc_web(da: DuAn) -> KetQua:
    bc = da.tim(["WKWebView", "webview_flutter", "react-native-webview", "InAppWebView", r"\bWebView\b"], ["ma_nguon", "phu_thuoc"], toi_da=1)
    if not bc:
        return KAD, [], ""
    so_tep = len([t for t in da.tep("ma_nguon") if "test" not in t.duong_dan.lower()])
    if so_tep <= 5:
        return LOI, bc, f"Dự án chỉ có {so_tep} tệp mã nguồn và có dùng WebView."
    return DAT, [], ""


# ---------------------------------------------------------------- Android

def _manifest_goc(da: DuAn) -> list[ET.Element]:
    goc: list[ET.Element] = []
    for t in da.tep("manifest"):
        try:
            goc.append(ET.fromstring(t.noi_dung))
        except ET.ParseError:
            continue
    return goc


def quyen_android(da: DuAn) -> set[str]:
    quyen: set[str] = set()
    for goc in _manifest_goc(da):
        for the in goc.iter():
            if the.tag in ("uses-permission", "uses-permission-sdk-23"):
                if the.get("{http://schemas.android.com/tools}node") == "remove":
                    continue
                ten = the.get(f"{ANDROID_NS}name", "")
                quyen.add(ten.rsplit(".", 1)[-1])
            elif the.tag == "service":
                q = the.get(f"{ANDROID_NS}permission", "")
                if q:
                    quyen.add(q.rsplit(".", 1)[-1])
    if da.expo:
        for q in (da.expo.get("android") or {}).get("permissions") or []:
            quyen.add(str(q).rsplit(".", 1)[-1])
    return quyen


def android_target_sdk(da: DuAn) -> KetQua:
    nguong, loai = 36, "điện thoại và máy tính bảng"
    manifest = da.van_ban("manifest")
    if "android.hardware.type.watch" in manifest:
        nguong, loai = 35, "Wear OS"
    elif "android.hardware.type.automotive" in manifest:
        nguong, loai = 35, "Android Automotive"
    elif re.search(r'android\.software\.leanback"[^>]*required="true"', manifest):
        nguong, loai = 34, "Android TV"

    tim_thay: list[tuple[int, str]] = []
    mau = re.compile(r"targetSdk(?:Version)?\s*(?:=\s*|\s+|\()\s*\"?(\d{2})\b")
    tep_gradle = sorted(da.tep("gradle"), key=lambda t: 0 if "/app/" in f"/{t.duong_dan}" else 1)
    for t in tep_gradle:
        for khop in mau.finditer(t.noi_dung):
            tim_thay.append((int(khop.group(1)), t.duong_dan))
    khop = re.search(r'"targetSdkVersion"\s*:\s*(\d{2})', da.van_ban("plist_van_ban"))
    if khop:
        tim_thay.append((int(khop.group(1)), "app.json"))
    if not tim_thay:
        if "flutter" in da.khung:
            return THU_CONG, [], "targetSdk do phiên bản Flutter quyết định (flutter.targetSdkVersion); cần Flutter có mặc định API 36 hoặc đặt số cụ thể."
        return THU_CONG, [], "Không tìm thấy targetSdk trong các tệp Gradle hoặc app.json."
    gia_tri, noi = tim_thay[0]
    if gia_tri < nguong:
        return LOI, [f"{noi}: targetSdk = {gia_tri}"], f"Yêu cầu tối thiểu cho {loai} là API {nguong}."
    return DAT, [], ""


def android_billing(da: DuAn) -> KetQua:
    nd = da.van_ban("gradle")
    phien_ban = [int(k.group(1)) for k in re.finditer(r"com\.android\.billingclient:billing(?:-ktx)?:(\d+)\.", nd)]
    phien_ban += [int(k.group(1)) for k in re.finditer(r"(?im)^\s*billing[\w-]*\s*=\s*\"(\d+)\.\d+", nd)]
    if phien_ban:
        thap = min(phien_ban)
        if thap < 8:
            return LOI, [f"Play Billing Library {thap}.x"], ""
        return DAT, [], ""
    bc = da.tim(["react-native-iap", "in_app_purchase", "react-native-purchases", "purchases_flutter", "expo-in-app-purchases"], ["phu_thuoc"], toi_da=2)
    if bc:
        return THU_CONG, bc, "Thư viện bọc quyết định phiên bản Play Billing; kiểm tra ghi chú phát hành của thư viện để chắc là PBL 8 trở lên."
    return KAD, [], ""


def _elf_can_le_toi_thieu(duong: Path) -> int | None:
    """Trả về p_align nhỏ nhất của các đoạn LOAD trong ELF 64-bit, hoặc None nếu không phải."""
    try:
        with open(duong, "rb") as f:
            dau = f.read(64)
            if len(dau) < 64 or dau[:4] != b"\x7fELF" or dau[4] != 2:
                return None
            thu_tu = "<" if dau[5] == 1 else ">"
            e_phoff = struct.unpack(thu_tu + "Q", dau[0x20:0x28])[0]
            e_phentsize, e_phnum = struct.unpack(thu_tu + "HH", dau[0x36:0x3A])
            can_le: list[int] = []
            for i in range(e_phnum):
                f.seek(e_phoff + i * e_phentsize)
                ph = f.read(56)
                if len(ph) < 56:
                    break
                if struct.unpack(thu_tu + "I", ph[:4])[0] == 1:  # PT_LOAD
                    can_le.append(struct.unpack(thu_tu + "Q", ph[48:56])[0])
            return min(can_le) if can_le else None
    except OSError:
        return None


def android_16kb(da: DuAn) -> KetQua:
    so = [t for t in da.tat_ca_tep if t.endswith(".so") and ("arm64-v8a/" in t or "x86_64/" in t)]
    if not so:
        if da.tim(["externalNativeBuild", "ndkVersion", r"\bndk\s*\{"], ["gradle"], toi_da=1):
            return THU_CONG, [], "Dự án có mã native nhưng chưa có tệp .so dựng sẵn để kiểm; kiểm tra bản AAB bằng Android Studio (APK Analyzer)."
        return KAD, [], "Không có thư viện .so dựng sẵn trong mã nguồn. Thư viện trong node_modules hoặc từ Maven không được quét."
    loi = []
    for t in so:
        can_le = _elf_can_le_toi_thieu(da.goc / t)
        if can_le is not None and can_le < 16384:
            loi.append(f"{t}: căn lề {can_le} byte")
    return (LOI, loi[:5], f"{len(loi)} tệp chưa đạt.") if loi else (DAT, [], "")


def android_fgs(da: DuAn) -> KetQua:
    quyen = quyen_android(da)
    if "FOREGROUND_SERVICE" not in quyen and not any(q.startswith("FOREGROUND_SERVICE_") for q in quyen):
        return KAD, [], ""
    loi = []
    dich_vu = [the for goc in _manifest_goc(da) for the in goc.iter("service")]
    co_loai = [d for d in dich_vu if d.get(f"{ANDROID_NS}foregroundServiceType")]
    if dich_vu and not co_loai:
        loi.append("Có quyền FOREGROUND_SERVICE nhưng không thẻ <service> nào khai báo foregroundServiceType")
    if not any(q.startswith("FOREGROUND_SERVICE_") for q in quyen):
        loi.append("Thiếu quyền FOREGROUND_SERVICE_<LOẠI> tương ứng với loại dịch vụ")
    return (LOI, loi, "") if loi else (DAT, [], "")


def android_debug_ky(da: DuAn) -> KetQua:
    loi = da.tim([r'android:debuggable\s*=\s*"true"'], ["manifest"])
    loi += da.tim([r"release\s*\{[^}]*signingConfig\s*=?\s*signingConfigs\.(?:getByName\(\")?debug"], ["gradle"])
    return (LOI, loi, "") if loi else (DAT, [], "")


# ---------------------------------------------------------------- Việt Nam

DAU_HIEU_GAME = ["com[.]unity3d", r"flame:\s*\^", "cocos2d", "libgdx|badlogic", r"import SpriteKit", r"import SceneKit",
                 r"import GameKit", "public[.]app-category[.].*games", "play-services-games", "games_services", "godot"]
DAU_HIEU_GIAY_PHEP = [r"giấy phép[^\n]{0,60}(số|:)", r"QĐ-BTTTT", r"GP-BTTTT", r"/GXN-", r"quyết định phát hành[^\n]{0,40}số",
                      r"giấy (chứng nhận|xác nhận)[^\n]{0,60}số", r"game license no"]


def la_game(da: DuAn) -> list[str]:
    if "game" in (da.cau_hinh.get("loai_app") or []):
        return [".store-check.json: loai_app có \"game\""]
    if "unity" in da.khung:
        return ["ProjectSettings/ProjectVersion.txt: dự án Unity"]
    if any(t.endswith("project.godot") for t in da.tat_ca_tep):
        return ["project.godot: dự án Godot"]
    return da.tim(DAU_HIEU_GAME, ["ma_nguon", "phu_thuoc", "gradle", "plist_van_ban"], toi_da=1)


def vn_game_giay_phep(da: DuAn) -> KetQua:
    dau_hieu = la_game(da)
    if not dau_hieu:
        return KAD, [], ""
    if da.tim(DAU_HIEU_GIAY_PHEP, ["metadata", "chuoi", "ma_nguon"], toi_da=1):
        return DAT, [], "Tìm thấy thông tin giấy phép trong dự án; hãy chắc là số giấy phép cũng có trong mô tả cho thị trường Việt Nam."
    return LOI, dau_hieu, "Phát hiện đây là game nhưng không thấy số giấy phép hay giấy chứng nhận trong mô tả hoặc trong app."


TIENG_VIET = re.compile(r"[ăđơưĂĐƠƯ]|[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]")
TEP_VI = re.compile(r"(^|/)(vi(-VN|_VN)?\.lproj/|values-vi(-rVN)?/)|(^|[/_.-])vi([_-]VN)?\.(json|arb|strings|ya?ml|po)$")


def vn_tieng_viet(da: DuAn) -> KetQua:
    thi_truong = da.cau_hinh.get("thi_truong", ["VN"])
    if "VN" not in thi_truong:
        return KAD, [], "Việt Nam không nằm trong thi_truong của .store-check.json."
    if any(TEP_VI.search(t) for t in da.tat_ca_tep):
        return DAT, [], ""
    for t in da.tep("chuoi", "ma_nguon"):
        if len(TIENG_VIET.findall(t.noi_dung)) >= 10:
            return DAT, [], ""
    if not da.tep("chuoi", "ma_nguon"):
        return THU_CONG, [], "Không có tệp mã nguồn hay tệp chuỗi để kiểm tra."
    return LOI, [], "Không thấy bản địa hóa tiếng Việt (vi.lproj, values-vi, vi.json, app_vi.arb) hay chuỗi tiếng Việt trong mã nguồn."


# ---------------------------------------------------------------- Danh mục SDK

SDK_THU_THAP = {
    "Firebase Analytics": r"firebase[-_/]?analytics|FirebaseAnalytics",
    "Firebase Crashlytics": r"crashlytics",
    "Google AdMob": r"google_mobile_ads|Google-Mobile-Ads-SDK|play-services-ads|react-native-google-mobile-ads",
    "Facebook / Meta SDK": r"FBSDKCoreKit|facebook-android-sdk|react-native-fbsdk|flutter_facebook",
    "AppsFlyer": r"appsflyer",
    "Adjust": r"adjust_sdk|com\.adjust\.sdk|react-native-adjust|\bAdjust\b",
    "Sentry": r"\bsentry",
    "Mixpanel": r"mixpanel",
    "Amplitude": r"amplitude",
    "OneSignal": r"onesignal",
    "CleverTap": r"clevertap",
    "MoEngage": r"moengage",
    "AppLovin": r"applovin",
    "Unity Ads": r"unity[-_]?ads|UnityAds",
    "ironSource": r"ironsource",
    "TikTok SDK": r"tiktok.{0,12}sdk|TikTokBusinessSDK",
    "Zalo SDK": r"ZaloSDK|zalo_flutter|zalo.{0,8}sdk",
    "OpenAI": r"api\.openai\.com|\bopenai\b",
    "Anthropic": r"anthropic",
    "Google Gemini": r"generativelanguage\.googleapis|google_generative_ai|firebase_ai|@google/generative-ai",
    "RevenueCat": r"RevenueCat|purchases_flutter|react-native-purchases",
}


def danh_muc_sdk(da: DuAn) -> list[str]:
    van_ban = da.van_ban("phu_thuoc", "gradle")
    return [ten for ten, mau in SDK_THU_THAP.items() if re.search(mau, van_ban, re.IGNORECASE)]


HAM = {f.__name__: f for f in (
    xcode_sdk, ios_khoa_khac, ios_chuoi_muc_dich_ngan, ios_privacy_manifest, ios_icon_alpha,
    ios_ats, ios_background_modes, vo_boc_web, android_target_sdk, android_billing,
    android_16kb, android_fgs, android_debug_ky, vn_game_giay_phep, vn_tieng_viet)}
