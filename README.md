# store-check

Kiểm tra app iOS và Android **trước khi** gửi lên App Store và Google Play, để biết trước những lý do dễ bị từ chối. Công cụ viết cho lập trình viên Việt Nam: kết quả bằng tiếng Việt và có riêng một nhóm quy tắc về pháp luật Việt Nam (dữ liệu cá nhân, game, thương mại điện tử, mạng xã hội, AI).

```
$ store-check scan .

PHẢI SỬA TRƯỚC KHI GỬI DUYỆT (2)
 Google Play
  [CHẶN] GGL-001  targetSdkVersion phải từ 36 (Android 16) trở lên
      tại: android/app/build.gradle: targetSdk = 34
      cách sửa: Đặt targetSdk = 36 và compileSdk = 36 trong build.gradle ...
 Quy định tại Việt Nam
  [CHẶN] VN-001  Game phát hành tại Việt Nam phải có giấy phép hoặc giấy chứng nhận
      ...

 KẾT LUẬN: BỊ CHẶN (BLOCKED)   2 lỗi chặn, 5 cảnh báo, 13 mục tự xác nhận, 27 mục đạt
```

> store-check là công cụ hỗ trợ rà soát. Nó không phải tư vấn pháp lý và không bảo đảm app được duyệt. Kết luận "ĐẠT" chỉ có nghĩa là máy không tìm thấy lỗi chặn trong những gì nó kiểm được.

## Có gì trong repo

| Thành phần | Vị trí | Để làm gì |
|---|---|---|
| Lệnh quét | `store_check/` | Quét thư mục dự án, báo BỊ CHẶN, ĐẠT hoặc CHƯA KIỂM TRA |
| Bộ quy tắc | `store_check/data/rules.json` | 75 quy tắc: 29 Apple, 22 Google Play, 8 chung, 16 Việt Nam |
| Hạn chót | `store_check/data/deadlines.json` | Các mốc chính sách của Apple, Google và luật Việt Nam |
| Tài liệu | `docs/` | Danh mục quy tắc, checklist, quy định Việt Nam, cách kháng nghị, ghi chú theo framework |
| Plugin Claude Code | `.claude-plugin/`, `skills/`, `hooks/` | 3 skill và một hook chặn lệnh submit khi còn lỗi chặn |
| Skill cho claude.ai | `scripts/build_skills.py` | Đóng gói từng skill thành tệp zip để tải lên claude.ai hoặc Claude Desktop |
| Theo dõi chính sách | `store-check monitor` | Báo khi trang chính sách chính thức thay đổi |

Trong 75 quy tắc, 58 quy tắc máy tự kiểm và 17 quy tắc bạn phải tự xác nhận (ví dụ: tài khoản thử cho người duyệt, ảnh chụp màn hình, biểu mẫu Data safety).

## Cài đặt

Cần Python 3.9 trở lên. Không có thư viện phụ thuộc nào khác.

```bash
git clone https://github.com/hau1412/store-check.git
cd store-check
pip install -e .
```

Hoặc chạy thẳng không cần cài:

```bash
python3 -m store_check scan /đường/dẫn/tới/app
```

## Cách dùng

```bash
store-check scan .                      # quét thư mục hiện tại
store-check scan . --only google        # chỉ nhóm Google Play (apple, google, vietnam)
store-check scan . --json               # kết quả dạng JSON cho CI hoặc AI agent
store-check scan . --markdown bao-cao.md  # ghi thêm báo cáo Markdown
store-check scan . --strict             # có cảnh báo cũng coi là không đạt

store-check rules                       # liệt kê quy tắc
store-check rules --id VN-001           # xem chi tiết một quy tắc
store-check rules --tim "5.1.1"         # tìm theo mã hướng dẫn trong thư từ chối hoặc từ khóa
store-check deadlines                   # các hạn chót sắp tới
store-check deadlines --all             # cả các mốc đang có hiệu lực
store-check monitor                     # trang chính sách nào đã thay đổi
```

Công cụ nhận ra dự án iOS gốc, Android gốc, Flutter, React Native, Expo và Unity.

### Kết luận và mã thoát

| Kết luận | Mã thoát | Nghĩa là |
|---|---|---|
| ĐẠT (`CLEAR`) | 0 | Không có lỗi chặn. Vẫn phải tự xác nhận các mục thủ công |
| có cảnh báo, dùng `--strict` | 1 | Không có lỗi chặn nhưng còn cảnh báo |
| BỊ CHẶN (`BLOCKED`) | 2 | Có ít nhất một lỗi chặn, đừng gửi duyệt |
| CHƯA KIỂM TRA (`NOT_CHECKED`) | 3 | Không tìm thấy dự án iOS hay Android trong thư mục |

### Ba mức của quy tắc

- **Chặn**: gần như chắc chắn bị từ chối hoặc vi phạm pháp luật. Phải sửa hoặc bỏ qua có lý do.
- **Cảnh báo**: máy thấy dấu hiệu cần người xem lại. Nhiều quy tắc ở mức này dựa trên phỏng đoán nên có thể báo nhầm.
- **Tự xác nhận**: máy không kiểm được, bạn tự đánh dấu trong [checklist](docs/checklist.md).

## Cấu hình

Đặt tệp `.store-check.json` ở thư mục gốc của app:

```json
{
  "thi_truong": ["VN"],
  "loai_app": ["game", "mxh"],
  "bo_qua": {
    "APL-013": "App chỉ bán hàng hóa vật lý, không bán nội dung số"
  },
  "nguon_theo_doi": [
    {"id": "trang-rieng", "ten": "Trang chính sách tôi muốn theo dõi", "url": "https://example.com/policy"}
  ]
}
```

| Khóa | Ý nghĩa |
|---|---|
| `thi_truong` | Mặc định `["VN"]`. Bỏ `VN` thì nhóm quy tắc Việt Nam không chạy |
| `loai_app` | Khai báo loại app để bật các quy tắc riêng: `game`, `mxh` (mạng xã hội), `tmdt` (thương mại điện tử), `tai_chinh`, `ai`, `tre_em` |
| `bo_qua` | Mã quy tắc kèm lý do. Quy tắc bị bỏ qua vẫn hiện trong báo cáo cùng lý do |
| `nguon_theo_doi` | Thêm trang để lệnh `monitor` theo dõi |

## Dùng với Claude

store-check có sẵn bộ 3 skill. Bạn chỉ cần nói chuyện với Claude bằng tiếng Việt, ví dụ "kiểm tra app này trước khi gửi duyệt", "app tôi cần chuẩn bị gì để lên store", hay dán thư từ chối của Apple vào.

| Skill | Dành cho | Làm gì |
|---|---|---|
| `store-check` | Có mã nguồn (thư mục hoặc tệp zip) | Quét app, báo lỗi chặn kèm tệp và dòng, đề nghị sửa rồi quét lại |
| `tu-kiem-tra` | Không có hoặc không đọc được mã nguồn | Hỏi vài câu về app rồi lập checklist: việc tự làm, câu cần hỏi người làm app, lưu ý pháp luật Việt Nam |
| `bi-tu-choi` | App vừa bị từ chối | Tra mã hướng dẫn trong thư từ chối, chỉ cách sửa, soạn thư trả lời bằng tiếng Anh |

Cài một lần, cả 3 skill có mặt. Chọn cách cài theo nơi bạn dùng Claude:

| Nơi dùng | Cách cài | Hook chặn lệnh gửi duyệt |
|---|---|---|
| claude.ai, ứng dụng Claude Desktop (chat và Cowork) | Plugin, qua **Customize > Plugins** | Chỉ chạy trong Cowork |
| Claude Code (terminal, IDE, tab Code của Claude Desktop) | Plugin, qua lệnh `/plugin` | Có |
| Nơi không cài được plugin | Tải skill dạng zip | Không |

### claude.ai và Claude Desktop: cài plugin (khuyên dùng)

1. Bật chạy mã, vì skill cần chạy Python: mở **Settings > Capabilities**, bật **Code execution and file creation** (bản mới có thể ghi là **Create and edit files**).
2. Mở **Customize > Plugins** (<https://claude.ai/customize/plugins>), chọn **Add > Add marketplace**, nhập `hau1412/store-check`.
3. Cài plugin **store-check** trong marketplace vừa thêm. Bật **Sync automatically** để nhận bản mới khi dự án cập nhật.
4. Mở cuộc trò chuyện mới. Muốn quét mã nguồn thì nén thư mục app thành tệp zip và gửi kèm.

Trong chat, hook chặn lệnh gửi duyệt không chạy; trong Cowork thì có. Tài khoản Team hoặc Enterprise có thể bị quản trị viên chặn thêm marketplace; khi đó hãy nhờ quản trị viên, hoặc dùng bản zip bên dưới.

### Claude Code: cài plugin

Gõ trong Claude Code:

```
/plugin marketplace add hau1412/store-check
/plugin install store-check@store-check
```

Plugin mang theo mã nguồn store-check nên không cần `pip install`, chỉ cần Python 3.9 trở lên. Plugin cũng bật một hook: khi Claude định chạy lệnh gửi duyệt (`fastlane deliver`, `eas submit`, `xcrun altool`, `gradlew publish...`) mà kết quả quét là BỊ CHẶN, lệnh sẽ bị chặn lại kèm danh sách lỗi. Đặt biến môi trường `STORE_CHECK_SKIP=1` nếu muốn gửi bất chấp.

Claude Code mặc định **không** tự cập nhật marketplace bên thứ ba. Bật trong `/plugin` > **Marketplaces** > chọn `store-check` > bật tự cập nhật, hoặc cập nhật tay bằng `claude plugin update store-check@store-check` rồi chạy `/reload-plugins`.

### Tải skill dạng zip (khi không cài được plugin)

Dùng cách này khi gói tài khoản hoặc tổ chức của bạn không cho cài plugin, hoặc khi skill trong plugin báo "Không tìm thấy gói store_check".

1. Tải các tệp `store-check.zip`, `tu-kiem-tra.zip`, `bi-tu-choi.zip` ở trang [Releases](https://github.com/hau1412/store-check/releases), hoặc tự đóng gói bằng `python3 scripts/build_skills.py` (ghi vào `dist/skills/`). Đừng giải nén.
2. Bật chạy mã như bước 1 ở phần trên.
3. Mở **Customize > Skills**, bấm **+ > Create skill > Upload a skill**, tải lên từng tệp zip, rồi bật skill trong danh sách.

Skill tải lên kiểu này không tự cập nhật. Khi có bản mới, xóa skill cũ rồi tải lên tệp zip mới.

Khi chạy trên claude.ai, mục phiên bản Xcode (`APL-001`) thành mục tự xác nhận vì môi trường đó không có Xcode để kiểm.

Tên các mục menu ở trên lấy theo tài liệu của Anthropic tháng 12/2026 và có thể đổi theo phiên bản ứng dụng.

### Cài thủ công (không qua plugin)

```bash
scripts/install.sh              # cài gói và chép 3 skill vào ~/.claude/skills/
scripts/install.sh --hook       # thêm hook vào ~/.claude/settings.json (có sao lưu)
scripts/install.sh --dry-run    # chỉ in ra những gì sẽ làm
scripts/install.sh --uninstall  # gỡ skill và hook
```

Với công cụ khác (Cursor, Codex CLI, Gemini CLI...), trỏ agent tới [AGENTS.md](AGENTS.md); tệp đó mô tả cách gọi lệnh và đọc JSON.

## Plugin chạy gì và dữ liệu đi đâu

store-check chạy hoàn toàn trên máy của bạn, hoặc trong môi trường chạy mã của claude.ai khi dùng ở đó. Công cụ không gửi mã nguồn, kết quả quét hay bất kỳ dữ liệu nào của bạn ra ngoài, và không có đo lường hay thống kê sử dụng.

| Thành phần | Chạy khi nào | Làm gì |
|---|---|---|
| Lệnh `scan` (skill `store-check` gọi tới) | Khi bạn hoặc Claude yêu cầu quét | Chỉ đọc các tệp trong thư mục app, bỏ qua `node_modules`, `Pods`, `build`... và tệp lớn hơn 1,5 MB. Không sửa tệp nào. Chỉ ghi tệp khi bạn dùng `--markdown`. |
| Kiểm tra phiên bản Xcode (`APL-001`) | Trong lúc quét, nếu máy có Xcode | Chạy `xcodebuild -version` để đọc số phiên bản. |
| Lệnh `rules`, `deadlines` (skill `tu-kiem-tra`, `bi-tu-choi` gọi tới) | Khi tra quy tắc hoặc hạn chót | Chỉ đọc dữ liệu có sẵn trong gói (`store_check/data/`). |
| Hook chặn lệnh gửi duyệt (`hooks/pre_submit_hook.py`) | Mỗi khi Claude định chạy một lệnh Bash | Đọc nội dung lệnh. Nếu đó là lệnh gửi duyệt (`fastlane deliver`, `eas submit`, `xcrun altool`, `gradlew publish...`), hook quét thư mục hiện tại và chặn lệnh khi kết quả là BỊ CHẶN. Các lệnh khác được cho qua ngay. Đặt `STORE_CHECK_SKIP=1` để tắt. |
| Lệnh `monitor` | **Chỉ** khi bạn tự chạy `store-check monitor`; không skill nào gọi lệnh này | Tải các trang chính sách công khai liệt kê trong `store_check/data/sources.json` (và trong `nguon_theo_doi` nếu bạn khai báo), rồi lưu mã băm vào `.store-check/monitor-state.json`. Đây là phần duy nhất truy cập mạng. |
| `scripts/install.sh --hook` | Chỉ khi bạn tự chạy | Thêm hook vào `~/.claude/settings.json`, có sao lưu bản cũ. Cài qua plugin thì không cần bước này. |

Các workflow trong `.github/workflows/` chỉ chạy trên repo GitHub của dự án, không chạy trên máy người dùng.

**In English:** store-check runs entirely on your machine (or in claude.ai's code execution sandbox). It never uploads your source code, scan results or any other data, and has no telemetry. The `scan` command only reads files in the app folder and may run `xcodebuild -version`. The PreToolUse hook inspects each Bash command Claude is about to run, and only when it is an app store submission command does it scan the current folder and block the command if blocking issues are found (set `STORE_CHECK_SKIP=1` to bypass). The only network access is the `monitor` command, which runs only when you invoke it yourself and fetches the public policy pages listed in `store_check/data/sources.json`.

## Dùng trong CI

```yaml
- uses: actions/setup-python@v5
  with: { python-version: "3.12" }
- run: pip install git+https://github.com/hau1412/store-check.git
- run: store-check scan . --markdown store-check.md
- uses: actions/upload-artifact@v4
  if: always()
  with: { name: store-check, path: store-check.md }
```

## Theo dõi thay đổi chính sách

`store-check monitor` tải các trang trong `store_check/data/sources.json`, bỏ phần trình bày, băm nội dung và so với lần chạy trước (lưu ở `.store-check/monitor-state.json`). Lệnh trả mã thoát 1 khi có trang thay đổi, nên có thể chạy theo lịch trong CI để mở issue nhắc cập nhật quy tắc. Công cụ chỉ báo **trang đã đổi**, không tự hiểu nội dung thay đổi; người bảo trì phải đọc và sửa `rules.json`.

## Tài liệu

- [Danh mục quy tắc](docs/danh-muc-quy-tac.md): toàn bộ quy tắc, lý do, cách sửa, nguồn
- [Checklist trước khi gửi duyệt](docs/checklist.md): dùng được cho người không lập trình
- [Quy định tại Việt Nam](docs/viet-nam.md): các luật và nghị định ảnh hưởng tới app
- [Khi bị từ chối](docs/khang-nghi.md): cách phản hồi và kháng nghị
- [Ghi chú theo framework](docs/framework.md): Flutter, React Native, Expo, Unity

## Giới hạn cần biết

- Công cụ đọc mã nguồn và tệp cấu hình, không build và không chạy app. Lỗi lúc chạy (crash, treo, đăng nhập hỏng) nằm ngoài khả năng của nó.
- Nhiều phép kiểm dựa trên mẫu văn bản. Chúng có thể báo nhầm hoặc bỏ sót, nhất là các quy tắc về tài khoản, thanh toán và nội dung người dùng tạo.
- Quyền Android do thư viện bên thứ ba thêm vào lúc gộp manifest không nằm trong mã nguồn nên không được thấy. Hãy xem manifest đã gộp trong Android Studio.
- Thư viện `.so` trong `node_modules` hoặc tải từ Maven không được quét cho yêu cầu 16 KB.
- Nhóm quy tắc Việt Nam tóm tắt văn bản pháp luật ở mức tổng quát. Các quy tắc ghi "cần tự đối chiếu văn bản gốc" được tổng hợp từ nguồn thứ cấp. Với việc quan trọng, hãy hỏi luật sư.
- Dữ liệu được cập nhật tới ngày ghi trong `rules.json`. Chính sách đổi thường xuyên; chạy `store-check monitor` để biết khi nào cần xem lại.

## Đóng góp

1. Sửa hoặc thêm quy tắc trong `store_check/data/rules.json`. Mỗi quy tắc cần có nguồn là một URL `https://`.
2. Chạy `python3 scripts/gen_docs.py` để sinh lại tài liệu.
3. Chạy `python3 -m unittest discover -s tests`.

Cách viết một quy tắc được mô tả trong [AGENTS.md](AGENTS.md).

## Giấy phép

[MIT](LICENSE).
