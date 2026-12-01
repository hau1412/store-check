---
name: store-check
description: Kiểm tra app iOS và Android trước khi gửi lên App Store hoặc Google Play, gồm cả quy định tại Việt Nam. Dùng khi người dùng sắp gửi duyệt, hỏi vì sao app bị từ chối, hoặc hỏi về tuân thủ chính sách kho ứng dụng.
---

# store-check

Dùng skill này khi người dùng:

- sắp gửi app lên App Store hoặc Google Play (nhắc tới submit, upload, TestFlight, fastlane, eas submit, phát hành);
- hỏi app có bị từ chối không, hoặc vừa bị từ chối và cần biết cách sửa;
- hỏi về quy định Việt Nam cho app: giấy phép game, dữ liệu cá nhân, thương mại điện tử, mạng xã hội, AI.

## Các bước

1. Xác định thư mục gốc của app (nơi có `pubspec.yaml`, `package.json`, thư mục `ios/` hoặc `android/`).
2. Chạy:

   ```bash
   store-check scan <thư-mục> --json
   ```

   Nếu chưa cài lệnh, dùng `python3 -m store_check scan <thư-mục> --json` từ thư mục repo store-check.
3. Đọc `ket_luan` và `ket_qua` trong JSON.
4. Báo lại cho người dùng bằng tiếng Việt theo thứ tự:
   - Kết luận một dòng: BỊ CHẶN, ĐẠT hay CHƯA KIỂM TRA.
   - Từng lỗi chặn (`trang_thai` là `LOI`, `muc_do` là `chan`): tên, tệp và dòng trong `bang_chung`, `cach_sua`.
   - Cảnh báo (`LOI` với `canh_bao`, và `CAN_XEM`), gom ngắn gọn.
   - Các mục `THU_CONG` dưới dạng danh sách để người dùng tự xác nhận.
5. Đề nghị sửa các lỗi chặn sửa được trong mã (chuỗi mục đích, targetSdk, quyền thừa, privacy manifest). Sau khi sửa, quét lại để xác nhận.

## Quy tắc ứng xử

- Kết luận `BLOCKED` thì không chạy lệnh gửi duyệt. Nói rõ lý do và chờ người dùng quyết định.
- Kết luận `CLEAR` không bảo đảm app được duyệt. Luôn nhắc các mục tự xác nhận.
- Một số quy tắc dựa trên phỏng đoán và có thể báo nhầm. Nếu người dùng xác nhận là báo nhầm, đề nghị thêm mã quy tắc vào `bo_qua` trong `.store-check.json` kèm lý do; không tự thêm khi chưa được đồng ý.
- Quy tắc nhóm Việt Nam có `do_tin_cay` là `can_xac_minh` là bản tóm tắt, không phải tư vấn pháp lý. Nói điều đó khi trình bày và gợi ý người dùng đọc văn bản gốc trong `nguon`.
- Với câu hỏi về hạn chót, chạy `store-check deadlines --json`.
- Với câu hỏi về một quy tắc cụ thể, chạy `store-check rules --id <MÃ>`.

## Khai báo loại app

Nếu biết app là game, mạng xã hội, thương mại điện tử, tài chính, có AI hoặc cho trẻ em, hỏi người dùng có muốn ghi vào `.store-check.json` không:

```json
{ "loai_app": ["game"] }
```

Các giá trị: `game`, `mxh`, `tmdt`, `tai_chinh`, `ai`, `tre_em`. Khai báo này bật thêm các quy tắc riêng cho loại app đó.
