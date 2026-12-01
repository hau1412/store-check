#!/usr/bin/env bash
# Cài store-check và các skill cho Claude Code theo cách thủ công (không qua plugin).
# Cách khuyên dùng là cài plugin: /plugin marketplace add hau1412/store-check
#   scripts/install.sh              cài gói + chép skill
#   scripts/install.sh --hook       thêm cả hook chặn lệnh gửi duyệt vào ~/.claude/settings.json
#   scripts/install.sh --dry-run    chỉ in ra việc sẽ làm
#   scripts/install.sh --uninstall  gỡ skill và hook
set -euo pipefail

GOC="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
THU_MUC_CLAUDE="${CLAUDE_HOME:-$HOME/.claude}"
THU_MUC_SKILL="$THU_MUC_CLAUDE/skills"
DICH="$THU_MUC_SKILL/store-check"
CAC_SKILL="store-check tu-kiem-tra bi-tu-choi"
CAI_DAT="$THU_MUC_CLAUDE/settings.json"
LENH_HOOK="python3 $DICH/pre_submit_hook.py"
THU=0; HOOK=0; GO=0

for doi_so in "$@"; do
  case "$doi_so" in
    --dry-run) THU=1 ;;
    --hook) HOOK=1 ;;
    --uninstall) GO=1 ;;
    -h|--help) sed -n '2,7p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "Không hiểu tham số: $doi_so" >&2; exit 1 ;;
  esac
done

chay() { if [ "$THU" = 1 ]; then echo "[thử] $*"; else "$@"; fi; }

sua_cai_dat() {  # $1 = them | go
  if [ "$THU" = 1 ]; then echo "[thử] $1 hook trong $CAI_DAT"; return; fi
  [ -f "$CAI_DAT" ] && cp "$CAI_DAT" "$CAI_DAT.bak.$(date +%Y%m%d%H%M%S)"
  python3 - "$CAI_DAT" "$LENH_HOOK" "$1" <<'PY'
import json, os, sys
tep, lenh, viec = sys.argv[1:4]
du_lieu = {}
if os.path.isfile(tep):
    with open(tep, encoding="utf-8") as f:
        du_lieu = json.load(f)
nhom = du_lieu.setdefault("hooks", {}).setdefault("PreToolUse", [])
for muc in nhom:
    muc["hooks"] = [h for h in muc.get("hooks", []) if h.get("command") != lenh]
nhom[:] = [muc for muc in nhom if muc.get("hooks")]
if viec == "them":
    nhom.append({"matcher": "Bash", "hooks": [{"type": "command", "command": lenh}]})
os.makedirs(os.path.dirname(tep), exist_ok=True)
with open(tep, "w", encoding="utf-8") as f:
    json.dump(du_lieu, f, ensure_ascii=False, indent=2)
PY
}

if [ "$GO" = 1 ]; then
  [ -f "$CAI_DAT" ] && sua_cai_dat go
  for ten in $CAC_SKILL; do chay rm -rf "$THU_MUC_SKILL/$ten"; done
  echo "Đã gỡ skill và hook. Gỡ gói Python bằng: pip uninstall store-check"
  exit 0
fi

command -v python3 >/dev/null || { echo "Cần Python 3.9 trở lên." >&2; exit 1; }
chay python3 -m pip install --quiet -e "$GOC"
for ten in $CAC_SKILL; do
  chay rm -rf "$THU_MUC_SKILL/$ten"
  chay mkdir -p "$THU_MUC_SKILL"
  chay cp -R "$GOC/skills/$ten" "$THU_MUC_SKILL/$ten"
done
chay cp "$GOC/hooks/pre_submit_hook.py" "$DICH/"
echo "Đã chép các skill ($CAC_SKILL) vào $THU_MUC_SKILL"

if [ "$HOOK" = 1 ]; then
  sua_cai_dat them
  echo "Đã thêm hook vào $CAI_DAT (bản cũ được sao lưu bên cạnh nếu có)."
else
  echo "Chưa thêm hook. Chạy lại với --hook nếu muốn chặn lệnh gửi duyệt khi có lỗi."
fi
echo "Xong. Thử: store-check scan <thư-mục-app>"
