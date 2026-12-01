# Hướng dẫn cho AI agent

Tệp này dành cho các công cụ AI lập trình làm việc trong repo store-check hoặc dùng store-check để kiểm tra app của người dùng.

## Khi dùng store-check để kiểm tra một app

1. Chạy `store-check scan <thư-mục-app> --json` (hoặc `python3 -m store_check scan ...`).
2. Đọc `ket_luan`: `BLOCKED`, `CLEAR` hoặc `NOT_CHECKED`. Mã thoát tương ứng là 2, 0, 3.
3. Mỗi phần tử của `ket_qua` có `trang_thai`:
   - `LOI`: vi phạm. `muc_do` cho biết là `chan` hay `canh_bao`.
   - `CAN_XEM`: có dấu hiệu, cần người xem lại.
   - `THU_CONG`: máy không kiểm được.
   - `DAT`, `BO_QUA`.
4. Trả lời người dùng bằng tiếng Việt. Nêu lỗi chặn trước, kèm `bang_chung` (tệp và dòng) và `cach_sua`.
5. Không chạy lệnh gửi duyệt khi kết luận là `BLOCKED`, trừ khi người dùng yêu cầu rõ sau khi đã biết kết quả.
6. Không tự thêm mục vào `bo_qua` của `.store-check.json`. Chỉ thêm khi người dùng đồng ý và có lý do cụ thể.
7. `CLEAR` không có nghĩa là app chắc chắn được duyệt. Luôn nhắc các mục `THU_CONG`.
8. Quy tắc có `do_tin_cay` là `can_xac_minh` được tổng hợp từ nguồn thứ cấp. Nói rõ điều đó và đừng trình bày như kết luận pháp lý.

## Khi sửa repo này

- Mã nguồn và tài liệu dùng tiếng Việt cho tên biến nghiệp vụ, thông báo và chú thích. Giữ nguyên quy ước đó.
- Không thêm thư viện phụ thuộc; chỉ dùng thư viện chuẩn của Python.
- Sau khi sửa `store_check/data/rules.json`, chạy `python3 scripts/gen_docs.py` và `python3 -m unittest discover -s tests`.

### Plugin và skill

- Thư mục gốc repo cũng là thư mục gốc plugin Claude Code: `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `skills/<tên>/SKILL.md`, `hooks/hooks.json`.
- Mỗi skill gọi CLI qua `scripts/chay.py` trong thư mục skill của nó. Các bản `chay.py` phải giống hệt nhau; sửa một bản thì chép sang các skill còn lại.
- Skill phải tự đủ để còn chạy được khi đóng gói zip cho claude.ai: không tham chiếu tệp ngoài thư mục skill, trừ gói `store_check` (do `scripts/build_skills.py` chép vào zip).
- Khi đổi phiên bản, sửa đồng thời `VERSION`, `store_check/__init__.py`, `.claude-plugin/plugin.json` và thêm mục vào `CHANGELOG.md`.
- Nội dung kháng nghị trong `skills/bi-tu-choi/SKILL.md` tóm tắt từ `docs/khang-nghi.md`; sửa tệp này thì xem lại tệp kia.

### Cấu trúc một quy tắc

```json
{
  "id": "GGL-023",
  "nen_tang": "apple | google | chung | vietnam",
  "nhom": "Tên nhóm hiển thị",
  "muc_do": "chan | canh_bao | thu_cong",
  "tieu_de": "Một câu mô tả vi phạm",
  "mo_ta": "Vì sao bị từ chối",
  "cach_sua": "Việc cụ thể cần làm",
  "can_cu": "Tên chính sách hoặc số hiệu văn bản",
  "nguon": "https://...",
  "do_tin_cay": "nguon_chinh_thuc | can_xac_minh",
  "loai_app": "game | mxh | tmdt | tai_chinh | ai | tre_em (tùy chọn)",
  "kiem_tra": null
}
```

`kiem_tra` là `null` với quy tắc `thu_cong`. Các loại kiểm tra tự động:

| `loai` | Trường | Kết quả `LOI` khi |
|---|---|---|
| `cam` | `pham_vi`, `mau` | Có mẫu khớp |
| `yeu_cau` | `pham_vi`, `mau` | Không mẫu nào khớp |
| `kich_hoat_yeu_cau` | `kich_hoat`, `yeu_cau` | `kich_hoat` khớp mà `yeu_cau` không khớp |
| `nhac_khi` | `kich_hoat` | Không bao giờ; trả `CAN_XEM` khi khớp |
| `plist_khoa` | `khoa`, `kich_hoat` (tùy chọn) | Thiếu khóa trong Info.plist |
| `quyen_android` | `quyen` | Manifest có một trong các quyền |
| `tuy_bien` | `ham` | Hàm trong `store_check/checks.py` quyết định |

`kich_hoat` và `yeu_cau` là một nhóm `{"pham_vi": [...], "mau": [...]}` hoặc danh sách nhiều nhóm. Mẫu là biểu thức chính quy Python, mặc định không phân biệt hoa thường.

Các phạm vi: `ma_nguon`, `phu_thuoc`, `gradle`, `manifest`, `plist_van_ban`, `chuoi`, `chuoi_ios`, `metadata`, `metadata_ios`, `metadata_android`, `privacy_manifest`.

Nguyên tắc viết mẫu: tên SDK chỉ tìm trong `phu_thuoc` và `gradle`; trong `ma_nguon` chỉ dùng định danh đủ riêng (tên lớp, tên miền). Từ chung như `adjust`, `segment`, `subscription`, `register(` gây báo nhầm.

### Nguồn và độ tin cậy

Thứ tự ưu tiên khi viết hoặc sửa quy tắc:

1. Trang chính thức của Apple, Google, và văn bản pháp luật gốc.
2. Trang tra cứu văn bản và bản tin pháp luật của hãng luật.
3. Báo chí, blog kỹ thuật.

Chỉ đặt `do_tin_cay` là `nguon_chinh_thuc` khi đã đọc nguồn loại 1. Không bịa số điều khoản, ngày hiệu lực hay URL; nếu không chắc, viết ở mức tổng quát và đặt `can_xac_minh`.
