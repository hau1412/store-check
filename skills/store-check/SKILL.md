---
name: store-check
description: Quét mã nguồn app iOS và Android để tìm lỗi khiến App Store hoặc Google Play từ chối, gồm cả quy định tại Việt Nam (giấy phép game, dữ liệu cá nhân, thương mại điện tử, mạng xã hội, AI). Dùng khi người dùng sắp gửi duyệt (submit, upload, TestFlight, fastlane, eas submit, phát hành), hỏi app có bị từ chối không, hoặc tải lên mã nguồn app (thư mục hay tệp zip) để kiểm tra.
---

# store-check: quét app trước khi gửi duyệt

Người dùng có thể là lập trình viên, hoặc người không lập trình (tự làm app bằng công cụ AI, thuê người làm). Hãy nói bằng tiếng Việt, ngắn gọn, tránh thuật ngữ khi người dùng không phải dân kỹ thuật.

Nếu người dùng **không có mã nguồn** (chỉ có ý tưởng, bản thiết kế, app đã build, hoặc app do bên khác làm), dùng skill `tu-kiem-tra`. Nếu app **vừa bị từ chối**, dùng skill `bi-tu-choi`.

## Cách chạy

Trình chạy nằm trong thư mục của skill này, không cần cài gì thêm ngoài Python 3.9 trở lên:

```bash
python3 <thư mục skill>/scripts/chay.py scan <thư-mục-app> --json
```

Nếu máy đã cài lệnh `store-check` thì dùng `store-check scan <thư-mục-app> --json` cũng được.

### Tìm thư mục app

- Thư mục gốc là nơi có `pubspec.yaml`, `package.json`, `app.json`, thư mục `ios/`, `android/`, tệp `.xcodeproj` hoặc `ProjectSettings/` (Unity).
- Người dùng tải lên tệp zip: giải nén vào một thư mục tạm mới, rồi tìm thư mục gốc bên trong. Zip thường có thêm một cấp thư mục bọc ngoài.
- Kết luận `NOT_CHECKED` nghĩa là chưa tìm đúng thư mục gốc, hoặc trong đó không có dự án iOS hay Android. Hãy thử thư mục con trước khi báo lại người dùng.

## Đọc kết quả

- `ket_luan`: `BLOCKED` (mã thoát 2), `CLEAR` (0), `NOT_CHECKED` (3).
- Mỗi mục trong `ket_qua` có `trang_thai`:
  - `LOI`: vi phạm. `muc_do` là `chan` (phải sửa) hoặc `canh_bao` (nên xem lại).
  - `CAN_XEM`: máy thấy dấu hiệu, cần người xem lại.
  - `THU_CONG`: máy không kiểm được, người dùng phải tự xác nhận.
  - `DAT`, `BO_QUA`.
- `bang_chung` ghi tệp và dòng. `cach_sua` ghi việc cần làm. `nguon` là đường dẫn tới chính sách gốc.

## Trả lời người dùng

Trình bày theo thứ tự sau:

1. Kết luận một dòng: **BỊ CHẶN**, **ĐẠT** hay **CHƯA KIỂM TRA**, kèm số lỗi chặn, số cảnh báo, số mục tự xác nhận.
2. Từng lỗi chặn: tên lỗi, `bang_chung` (tệp và dòng), `cach_sua`. Với người không lập trình, giải thích thêm một câu vì sao store từ chối.
3. Cảnh báo (`LOI` mức `canh_bao`, và `CAN_XEM`): gom ngắn gọn, nói rõ có thể là báo nhầm.
4. Các mục `THU_CONG` dạng danh sách đánh dấu, để người dùng tự xác nhận.

Nếu sửa được trong mã (chuỗi mục đích Info.plist, targetSdk, quyền thừa, privacy manifest, ký bản release), đề nghị sửa giúp. Sửa xong thì quét lại để xác nhận.

## Quy tắc ứng xử

- Kết luận `BLOCKED` thì không chạy lệnh gửi duyệt. Nói rõ lý do và chờ người dùng quyết định.
- `CLEAR` không bảo đảm app được duyệt; máy chỉ không thấy lỗi chặn trong những gì nó kiểm được. Luôn nhắc các mục `THU_CONG`.
- Một số quy tắc dựa trên mẫu văn bản nên có thể báo nhầm. Nếu người dùng xác nhận là báo nhầm, đề nghị thêm mã quy tắc vào `bo_qua` trong `.store-check.json` kèm lý do. Không tự thêm khi chưa được đồng ý.
- Quy tắc có `do_tin_cay` là `can_xac_minh` được tổng hợp từ nguồn thứ cấp. Nói rõ đó không phải tư vấn pháp lý, và gợi ý người dùng đọc văn bản gốc trong `nguon`.
- Kết quả về phiên bản Xcode (`APL-001`) dựa vào máy đang chạy lệnh quét, không phải máy build thật. Trong môi trường không có Xcode, mục này sẽ là tự xác nhận.

## Lệnh khác

```bash
python3 <thư mục skill>/scripts/chay.py rules --id <MÃ>        # chi tiết một quy tắc
python3 <thư mục skill>/scripts/chay.py rules --tim "5.1.1"    # tìm theo mã hướng dẫn hoặc từ khóa
python3 <thư mục skill>/scripts/chay.py deadlines --json       # các hạn chót sắp tới
```

## Khai báo loại app

Nếu app là game, mạng xã hội, thương mại điện tử, tài chính, có AI hoặc dành cho trẻ em, hỏi người dùng có muốn ghi vào `.store-check.json` ở thư mục gốc của app không:

```json
{ "loai_app": ["game"] }
```

Các giá trị: `game`, `mxh`, `tmdt`, `tai_chinh`, `ai`, `tre_em`. Khai báo này bật thêm các quy tắc riêng cho loại app đó. App không phát hành tại Việt Nam thì đặt `"thi_truong": []` để tắt nhóm quy tắc Việt Nam.
