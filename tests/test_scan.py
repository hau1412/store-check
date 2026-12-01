"""Kiểm thử store-check trên các dự án mẫu dựng tạm trong thư mục tạm."""
import http.server
import json
import plistlib
import struct
import tempfile
import threading
import unittest
import zlib
from pathlib import Path

from store_check import monitor
from store_check.cli import main
from store_check.engine import nap_du_lieu, nap_quy_tac, quet


def ghi(goc: Path, duong: str, noi_dung) -> None:
    tep = goc / duong
    tep.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(noi_dung, bytes):
        tep.write_bytes(noi_dung)
    else:
        tep.write_text(noi_dung, encoding="utf-8")


def png(rong: int, cao: int, loai_mau: int) -> bytes:
    def khoi(ten: bytes, du_lieu: bytes) -> bytes:
        return struct.pack(">I", len(du_lieu)) + ten + du_lieu + struct.pack(">I", zlib.crc32(ten + du_lieu))
    return b"\x89PNG\r\n\x1a\n" + khoi(b"IHDR", struct.pack(">IIBBBBB", rong, cao, 8, loai_mau, 0, 0, 0)) + khoi(b"IEND", b"")


def elf64(can_le: int) -> bytes:
    dau = bytearray(64)
    dau[:6] = b"\x7fELF\x02\x01"
    struct.pack_into("<Q", dau, 0x20, 64)       # e_phoff
    struct.pack_into("<HH", dau, 0x36, 56, 1)   # e_phentsize, e_phnum
    ph = bytearray(56)
    struct.pack_into("<I", ph, 0, 1)            # PT_LOAD
    struct.pack_into("<Q", ph, 48, can_le)
    return bytes(dau + ph)


MANIFEST_XAU = """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-permission android:name="android.permission.READ_SMS"/>
  <uses-permission android:name="android.permission.READ_CONTACTS"/>
  <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
  <application android:debuggable="true" android:usesCleartextTraffic="true">
    <service android:name=".Dong"/>
  </application>
</manifest>"""

MANIFEST_TOT = """<manifest xmlns:android="http://schemas.android.com/apk/res/android">
  <uses-permission android:name="android.permission.INTERNET"/>
  <application/>
</manifest>"""


def du_an_xau(goc: Path) -> None:
    ghi(goc, "ios/App.xcodeproj/project.pbxproj", "// pbx")
    with open(goc / "ios" / "Info.plist", "wb") as f:
        plistlib.dump({"CFBundleIdentifier": "vn.vidu.app", "CFBundlePackageType": "APPL",
                       "NSLocationWhenInUseUsageDescription": "Vị trí",
                       "NSAppTransportSecurity": {"NSAllowsArbitraryLoads": True},
                       "UIBackgroundModes": ["voip"]}, f)
    ghi(goc, "ios/App/Camera.swift", "import AVFoundation\nlet d = AVCaptureDevice.default(for: .video)\n"
        "let u = UserDefaults.standard\nfunc signUp() { createUser(email) }\nlet api = \"http://localhost:3000\"\n"
        "import GoogleSignIn\nlet t = \"Lorem ipsum dolor\"\n")
    ghi(goc, "ios/App/Assets.xcassets/AppIcon.appiconset/icon.png", png(1024, 1024, 6))
    ghi(goc, "android/app/src/main/AndroidManifest.xml", MANIFEST_XAU)
    ghi(goc, "android/app/build.gradle", "plugins { id 'com.android.application' }\nandroid {\n defaultConfig {\n"
        "  applicationId \"com.example.app\"\n  targetSdk 34\n }\n buildTypes {\n  release {\n"
        "   signingConfig signingConfigs.debug\n  }\n }\n}\ndependencies {\n"
        " implementation 'com.android.billingclient:billing:6.2.1'\n}\n")
    ghi(goc, "android/app/src/main/jniLibs/arm64-v8a/libcu.so", elf64(4096))


def du_an_tot(goc: Path) -> None:
    ghi(goc, "ios/App.xcodeproj/project.pbxproj", "// pbx")
    with open(goc / "ios" / "Info.plist", "wb") as f:
        plistlib.dump({"CFBundleIdentifier": "vn.vidu.app", "CFBundlePackageType": "APPL",
                       "UILaunchStoryboardName": "LaunchScreen", "ITSAppUsesNonExemptEncryption": False,
                       "NSCameraUsageDescription": "Dùng camera để quét mã QR trên hóa đơn của bạn"}, f)
    ghi(goc, "ios/App/PrivacyInfo.xcprivacy", "<dict><key>NSPrivacyAccessedAPITypes</key>"
        "<string>NSPrivacyAccessedAPICategoryUserDefaults</string></dict>")
    ghi(goc, "ios/App/Quet.swift", "import AVFoundation\nlet d = AVCaptureDevice.default(for: .video)\n"
        "let u = UserDefaults.standard\nlet chinhSach = \"https://vidu.vn/privacy-policy\"\n"
        "// Giao diện tiếng Việt: Quét mã, Hóa đơn, Cài đặt, Trợ giúp, Đăng xuất, Lịch sử, Thông báo\n")
    ghi(goc, "ios/App/vi.lproj/Localizable.strings", '"quet" = "Quét mã";')
    ghi(goc, "ios/App/Assets.xcassets/AppIcon.appiconset/icon.png", png(1024, 1024, 2))
    ghi(goc, "android/app/src/main/AndroidManifest.xml", MANIFEST_TOT)
    ghi(goc, "android/app/build.gradle.kts", "plugins { id(\"com.android.application\") }\nandroid {\n"
        " defaultConfig {\n  applicationId = \"vn.vidu.app\"\n  targetSdk = 36\n }\n}\n")
    ghi(goc, "android/app/src/main/jniLibs/arm64-v8a/libmoi.so", elf64(16384))


class QuetTest(unittest.TestCase):
    def setUp(self):
        self.tam = tempfile.TemporaryDirectory()
        self.goc = Path(self.tam.name)

    def tearDown(self):
        self.tam.cleanup()

    def trang_thai(self, bc) -> dict:
        return {k.quy_tac["id"]: k.trang_thai for k in bc.ket_qua}

    def test_du_an_xau_bi_chan(self):
        du_an_xau(self.goc)
        bc = quet(self.goc)
        tt = self.trang_thai(bc)
        self.assertEqual(bc.ket_luan, "BLOCKED")
        self.assertEqual(bc.ma_thoat(), 2)
        for ma in ("APL-002", "APL-009", "APL-012", "APL-016", "APL-017", "GGL-001", "GGL-002",
                   "GGL-003", "GGL-004", "GGL-011", "GGL-012", "GGL-014", "GGL-015"):
            self.assertEqual(tt[ma], "LOI", ma)
        for ma in ("APL-008", "APL-011", "APL-019", "APL-020", "GGL-008", "GGL-013", "CHG-001", "CHG-002", "CHG-003"):
            self.assertEqual(tt[ma], "LOI", ma)
        self.assertEqual(tt["APL-003"], "KHONG_AP_DUNG")

    def test_du_an_tot_dat(self):
        du_an_tot(self.goc)
        bc = quet(self.goc)
        self.assertEqual([k.quy_tac["id"] for k in bc.chan], [])
        self.assertEqual(bc.ket_luan, "CLEAR")
        self.assertEqual(bc.ma_thoat(), 0)
        tt = self.trang_thai(bc)
        for ma in ("APL-002", "APL-009", "APL-016", "GGL-001", "GGL-003", "CHG-003", "VN-005"):
            self.assertEqual(tt[ma], "DAT", ma)

    def test_thu_muc_rong_chua_kiem_tra(self):
        bc = quet(self.goc)
        self.assertEqual(bc.ket_luan, "NOT_CHECKED")
        self.assertEqual(bc.ma_thoat(), 3)

    def test_bo_qua_co_ly_do(self):
        du_an_tot(self.goc)
        ghi(self.goc, "ios/App/Dang.swift", "func signUp() { createUser(email) }")
        self.assertEqual(self.trang_thai(quet(self.goc))["APL-012"], "LOI")
        ghi(self.goc, ".store-check.json", json.dumps({"bo_qua": {"APL-012": "xóa tài khoản nằm trong WebView", "GGL-014": "như trên"}}))
        bc = quet(self.goc)
        self.assertEqual(self.trang_thai(bc)["APL-012"], "BO_QUA")
        self.assertEqual(bc.ket_luan, "CLEAR")

    def test_game_viet_nam_can_giay_phep(self):
        du_an_tot(self.goc)
        ghi(self.goc, ".store-check.json", json.dumps({"loai_app": ["game"]}))
        bc = quet(self.goc)
        tt = self.trang_thai(bc)
        self.assertEqual(tt["VN-001"], "LOI")
        self.assertEqual(tt["VN-002"], "THU_CONG")
        self.assertEqual(bc.ket_luan, "BLOCKED")
        ghi(self.goc, "fastlane/metadata/vi/description.txt", "Giấy phép phát hành số: 123/QĐ-BTTTT")
        self.assertEqual(self.trang_thai(quet(self.goc))["VN-001"], "DAT")

    def test_co_bac_bi_chan(self):
        du_an_tot(self.goc)
        ghi(self.goc, "ios/App/Game.swift", "let ten = \"Tài xỉu online\"")
        self.assertEqual(self.trang_thai(quet(self.goc))["VN-003"], "LOI")

    def test_expo_va_flutter(self):
        ghi(self.goc, "app.json", json.dumps({"expo": {"name": "a", "ios": {"infoPlist": {}},
                                                       "android": {"permissions": ["READ_SMS"]}}}))
        ghi(self.goc, "package.json", json.dumps({"dependencies": {"expo": "~52.0.0", "react-native": "0.76", "expo-camera": "1"}}))
        bc = quet(self.goc)
        tt = self.trang_thai(bc)
        self.assertTrue(bc.du_an.expo_quan_ly)
        self.assertEqual(tt["APL-001"], "LOI")
        self.assertEqual(tt["APL-002"], "LOI")
        self.assertEqual(tt["GGL-004"], "LOI")
        self.assertEqual(tt["GGL-001"], "THU_CONG")

    def test_chi_mot_nen_tang(self):
        du_an_xau(self.goc)
        bc = quet(self.goc, {"google", "chung"})
        self.assertFalse(any(k.quy_tac["nen_tang"] in ("apple", "vietnam") for k in bc.ket_qua))


class DuLieuTest(unittest.TestCase):
    def test_quy_tac_hop_le(self):
        quy_tac = nap_quy_tac()
        ma = [q["id"] for q in quy_tac]
        self.assertEqual(len(ma), len(set(ma)), "trùng mã quy tắc")
        for q in quy_tac:
            for khoa in ("id", "nen_tang", "nhom", "muc_do", "tieu_de", "mo_ta", "cach_sua", "can_cu", "nguon", "do_tin_cay"):
                self.assertTrue(q.get(khoa), f"{q['id']} thiếu {khoa}")
            self.assertIn(q["nen_tang"], ("apple", "google", "chung", "vietnam"))
            self.assertIn(q["muc_do"], ("chan", "canh_bao", "thu_cong"))
            self.assertTrue(q["nguon"].startswith("https://"))
            self.assertEqual(q["kiem_tra"] is None, q["muc_do"] == "thu_cong", q["id"])

    def test_han_chot_tro_toi_quy_tac_co_that(self):
        ma = {q["id"] for q in nap_quy_tac()}
        for m in nap_du_lieu("deadlines.json")["moc"]:
            self.assertTrue(set(m["quy_tac"]) <= ma, m["tieu_de"])
        self.assertTrue(monitor.han_chot())


class DongLenhTest(unittest.TestCase):
    def test_ma_thoat(self):
        with tempfile.TemporaryDirectory() as tam:
            self.assertEqual(main(["scan", tam, "--json"]), 3)
            du_an_xau(Path(tam))
            bao_cao = str(Path(tam) / "bc.md")
            self.assertEqual(main(["scan", tam, "--markdown", bao_cao, "--no-color"]), 2)
            self.assertIn("BLOCKED", Path(bao_cao).read_text(encoding="utf-8"))
        self.assertEqual(main(["rules"]), 0)
        self.assertEqual(main(["deadlines", "--all"]), 0)


class TheoDoiTest(unittest.TestCase):
    def test_phat_hien_thay_doi(self):
        with tempfile.TemporaryDirectory() as web, tempfile.TemporaryDirectory() as lam_viec:
            trang = Path(web) / "chinh-sach.html"
            trang.write_text("<html><script>x=1</script><p>Hạn chót: 31/08</p></html>", encoding="utf-8")

            class Xu(http.server.SimpleHTTPRequestHandler):
                def __init__(self, *a, **k):
                    super().__init__(*a, directory=web, **k)

                def log_message(self, *a):
                    pass

            may_chu = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Xu)
            threading.Thread(target=may_chu.serve_forever, daemon=True).start()
            try:
                nguon = [{"id": "thu", "ten": "Trang thử", "url": f"http://127.0.0.1:{may_chu.server_port}/chinh-sach.html"}]
                self.assertEqual(monitor.theo_doi(lam_viec, nguon)[0]["trang_thai"], "MOI")
                trang.write_text("<html><script>x=2</script><p>Hạn  chót: 31/08</p></html>", encoding="utf-8")
                self.assertEqual(monitor.theo_doi(lam_viec, nguon)[0]["trang_thai"], "KHONG_DOI")
                trang.write_text("<html><p>Hạn chót: 01/11</p></html>", encoding="utf-8")
                self.assertEqual(monitor.theo_doi(lam_viec, nguon)[0]["trang_thai"], "THAY_DOI")
            finally:
                may_chu.shutdown()
                may_chu.server_close()


if __name__ == "__main__":
    unittest.main()
