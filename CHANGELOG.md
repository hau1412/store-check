# Nhật ký thay đổi

## 1.1.0 (01/12/2026)

- Đóng gói thành plugin Claude Code (`.claude-plugin/`). Cài bằng `/plugin marketplace add hau1412/store-check`, không cần `pip install`.
- Bộ 3 skill trong `skills/`: `store-check` (quét mã nguồn), `tu-kiem-tra` (checklist hỏi đáp cho người không có mã nguồn), `bi-tu-choi` (tra thư từ chối và soạn thư trả lời).
- `scripts/build_skills.py` đóng gói từng skill thành zip tự đủ để tải lên claude.ai hoặc Claude Desktop. Workflow phát hành đính kèm các zip này khi gắn tag `v*`.
- Lệnh `rules --tim` tìm quy tắc theo mã hướng dẫn ("5.1.1", "ITMS-91053") hoặc từ khóa.
- Sửa hook chặn lệnh gửi duyệt: tự tìm gói store_check nằm cạnh nó, và cảnh báo thay vì im lặng cho qua khi không chạy được.
- Thư mục `skill/` đổi thành `skills/store-check/`.
- Icon plugin `.claude-plugin/icon.png`, vẽ lại được bằng `python3 scripts/gen_icon.py`.

## 1.0.0 (30/11/2026)

Bản đầu tiên.

- Lệnh `scan` cho dự án iOS gốc, Android gốc, Flutter, React Native, Expo, Unity.
- 75 quy tắc: 29 Apple App Store, 22 Google Play, 8 chung, 16 quy định tại Việt Nam.
- Lệnh `rules`, `deadlines`, `monitor`.
- Skill và hook cho AI agent, script cài đặt.
- Tài liệu tiếng Việt: danh mục quy tắc, checklist, quy định Việt Nam, kháng nghị, ghi chú theo framework.
