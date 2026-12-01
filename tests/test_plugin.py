"""Kiểm thử phần plugin Claude Code, các skill và bản zip cho claude.ai."""
import contextlib
import io
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from store_check import __version__
from store_check.cli import main
from test_scan import du_an_tot, du_an_xau

GOC = Path(__file__).resolve().parent.parent
SKILLS = sorted(p for p in (GOC / "skills").iterdir() if (p / "SKILL.md").is_file())


def _moi_truong_sach() -> dict:
    """Môi trường không có PYTHONPATH, để chắc chắn mã tự tìm được gói store_check."""
    env = dict(os.environ)
    env.pop("PYTHONPATH", None)
    return env


class PluginTest(unittest.TestCase):
    def test_manifest_va_phien_ban(self):
        plugin = json.loads((GOC / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        cho = json.loads((GOC / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertEqual(plugin["name"], "store-check")
        self.assertEqual(plugin["version"], __version__)
        self.assertEqual((GOC / "VERSION").read_text(encoding="utf-8").strip(), __version__)
        self.assertEqual([p["name"] for p in cho["plugins"]], ["store-check"])
        self.assertEqual(cho["plugins"][0]["source"], "./")

    def test_icon_vuong_dung_kich_thuoc(self):
        tep = GOC / ".claude-plugin/icon.png"
        du_lieu = tep.read_bytes()
        self.assertEqual(du_lieu[:8], b"\x89PNG\r\n\x1a\n")
        rong, cao = struct.unpack(">II", du_lieu[16:24])
        self.assertEqual(rong, cao)
        self.assertTrue(512 <= rong <= 2048, rong)
        self.assertLess(len(du_lieu), 2 * 1024 * 1024)

    def test_hooks_json_tro_toi_tep_co_that(self):
        hooks = json.loads((GOC / "hooks/hooks.json").read_text(encoding="utf-8"))
        lenh = hooks["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        self.assertIn("${CLAUDE_PLUGIN_ROOT}/hooks/pre_submit_hook.py", lenh)
        self.assertTrue((GOC / "hooks/pre_submit_hook.py").is_file())

    def test_skill_hop_le(self):
        self.assertEqual([p.name for p in SKILLS], ["bi-tu-choi", "store-check", "tu-kiem-tra"])
        for skill in SKILLS:
            nd = (skill / "SKILL.md").read_text(encoding="utf-8")
            dau = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", nd)
            self.assertIsNotNone(dau, f"{skill.name}: thiếu frontmatter")
            self.assertEqual(dau.group(1), skill.name)
            self.assertLessEqual(len(dau.group(2)), 1024, f"{skill.name}: description quá dài")

    def test_trinh_chay_giong_nhau(self):
        ban_goc = (GOC / "skills/store-check/scripts/chay.py").read_bytes()
        for skill in SKILLS:
            self.assertEqual((skill / "scripts/chay.py").read_bytes(), ban_goc, f"{skill.name}/scripts/chay.py khác bản gốc")

    def test_trinh_chay_tu_tim_goi(self):
        with tempfile.TemporaryDirectory() as tam:
            du_an_xau(Path(tam))
            kq = subprocess.run([sys.executable, "-I", str(GOC / "skills/bi-tu-choi/scripts/chay.py"), "scan", tam, "--json"],
                                capture_output=True, text=True, cwd=tam, env=_moi_truong_sach())
        self.assertEqual(kq.returncode, 2, kq.stderr)
        self.assertEqual(json.loads(kq.stdout)["ket_luan"], "BLOCKED")


class TimQuyTacTest(unittest.TestCase):
    def tim(self, tu: str) -> list[str]:
        ra = io.StringIO()
        with contextlib.redirect_stdout(ra):
            self.assertEqual(main(["rules", "--tim", tu, "--json"]), 0)
        return [q["id"] for q in json.loads(ra.getvalue())]

    def test_tim_theo_ma_huong_dan(self):
        self.assertEqual(self.tim("itms-91053"), ["APL-009"])
        self.assertIn("APL-012", self.tim("5.1.1(v)"))
        self.assertEqual(self.tim("không-có-từ-này"), [])


class HookTest(unittest.TestCase):
    def chay_hook(self, lenh: str, thu_muc: str) -> subprocess.CompletedProcess:
        dau_vao = json.dumps({"tool_input": {"command": lenh}, "cwd": thu_muc})
        return subprocess.run([sys.executable, "-I", str(GOC / "hooks/pre_submit_hook.py")], input=dau_vao,
                              capture_output=True, text=True, cwd=thu_muc, env=_moi_truong_sach())

    def test_chan_lenh_gui_duyet_khi_bi_chan(self):
        with tempfile.TemporaryDirectory() as tam:
            du_an_xau(Path(tam))
            kq = self.chay_hook("fastlane deliver", tam)
            self.assertEqual(kq.returncode, 2)
            self.assertIn("BỊ CHẶN", kq.stderr)
            self.assertEqual(self.chay_hook("ls -la", tam).returncode, 0)

    def test_cho_qua_khi_dat(self):
        with tempfile.TemporaryDirectory() as tam:
            du_an_tot(Path(tam))
            self.assertEqual(self.chay_hook("eas submit -p ios", tam).returncode, 0)


class DongGoiTest(unittest.TestCase):
    def test_zip_chay_doc_lap(self):
        with tempfile.TemporaryDirectory() as ra, tempfile.TemporaryDirectory() as giai_nen, \
                tempfile.TemporaryDirectory() as app:
            kq = subprocess.run([sys.executable, str(GOC / "scripts/build_skills.py"), "--out", ra],
                                capture_output=True, text=True)
            self.assertEqual(kq.returncode, 0, kq.stderr)
            self.assertEqual(sorted(p.name for p in Path(ra).iterdir()),
                             ["bi-tu-choi.zip", "store-check.zip", "tu-kiem-tra.zip"])
            with zipfile.ZipFile(Path(ra) / "store-check.zip") as z:
                ten = z.namelist()
                self.assertIn("store-check/SKILL.md", ten)
                self.assertIn("store-check/store_check/data/rules.json", ten)
                self.assertFalse(any("__pycache__" in t for t in ten))
                z.extractall(giai_nen)
            du_an_xau(Path(app))
            kq = subprocess.run([sys.executable, "-I", str(Path(giai_nen) / "store-check/scripts/chay.py"), "scan", app, "--json"],
                                capture_output=True, text=True, cwd=giai_nen, env=_moi_truong_sach())
            self.assertEqual(kq.returncode, 2, kq.stderr)


if __name__ == "__main__":
    unittest.main()
