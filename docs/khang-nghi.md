# Khi app bị từ chối

## Trước hết: đọc kỹ thông báo

Thông báo từ chối luôn nêu mã hướng dẫn (Apple, ví dụ "Guideline 5.1.1") hoặc tên chính sách (Google). Tra mã đó trong [danh mục quy tắc](danh-muc-quy-tac.md) để xem cách sửa. Một lần từ chối có thể nêu nhiều lý do; hãy xử lý hết trong một lần gửi lại.

Phân biệt hai loại:

| Loại | Dấu hiệu | Hướng xử lý |
|---|---|---|
| Lỗi thật | App crash, thiếu chuỗi mục đích, thiếu xóa tài khoản, sai target API | Sửa rồi gửi lại. Không cần tranh luận |
| Người duyệt hiểu nhầm | Tính năng có nhưng họ không tìm thấy, họ không đăng nhập được, họ cho rằng hàng vật lý là nội dung số | Trả lời kèm bằng chứng, chưa cần sửa mã |

## Apple App Store

1. **Trả lời trong App Store Connect.** Mở bản gửi duyệt bị từ chối và trả lời ngay trong luồng trao đổi với App Review. Đây là cách nhanh nhất khi cần làm rõ.
2. **Sửa và gửi lại** nếu là lỗi thật. Ghi trong "Notes for Review" bạn đã sửa gì và người duyệt xem ở đâu.
3. **Kháng nghị** lên App Review Board nếu bạn cho rằng hướng dẫn bị áp dụng sai. Chỉ dùng khi có lập luận rõ ràng; kháng nghị không phải là cách gửi lại.
4. **Yêu cầu duyệt gấp** chỉ dành cho trường hợp thật sự khẩn (lỗi nghiêm trọng, sự kiện có ngày cố định).

Lỗi hay gặp với app Việt Nam:

- **Người duyệt không đăng nhập được** vì đăng nhập bằng OTP số điện thoại Việt Nam. Cung cấp số thử với mã OTP cố định, hoặc tài khoản thử dạng email và mật khẩu.
- **App chỉ dùng được ở Việt Nam** (kiểm tra vị trí, chặn IP nước ngoài). Người duyệt ở nước ngoài sẽ thấy app không hoạt động. Mở cho tài khoản thử hoặc quay video minh họa.
- **Bán hàng vật lý bị hiểu là nội dung số.** Giải thích rõ trong ghi chú rằng hàng được giao ngoài đời nên thuộc 3.1.3(e).
- **Giấy tờ cho app tài chính, y tế, game.** Đính kèm giấy phép ngay từ lần gửi đầu.

## Google Play

1. **Xem trang Policy status** trong Play Console để biết chính xác bản build, màn hình hoặc mục khai báo nào vi phạm.
2. **Sửa và gửi bản mới** với versionCode cao hơn. Nếu vi phạm nằm ở một bản cũ còn hoạt động trong kênh thử nghiệm, phải thay cả bản đó; Google xét mọi kênh.
3. **Kháng nghị** từ chính trang thông báo vi phạm nếu bạn tin là quyết định sai.
4. **Tài khoản bị chấm dứt** là trường hợp nặng nhất và cũng kháng nghị được, nhưng tài khoản liên quan có thể bị ảnh hưởng theo. Đừng tạo tài khoản mới để lách.

Lỗi hay gặp:

- **Quyền do SDK tự thêm.** Bạn không khai báo `READ_SMS` hay `READ_MEDIA_IMAGES` nhưng thư viện có. Xem manifest đã gộp trong Android Studio và gỡ bằng `tools:node="remove"`.
- **Data safety không khớp.** Google đối chiếu với hành vi thật của bản build. Rà lại từng SDK.
- **Bản build cũ trong kênh thử nghiệm kín** vẫn vi phạm dù bản production đã sửa.

## Mẫu trả lời

Viết ngắn, lịch sự, có bằng chứng, bằng tiếng Anh.

Khi người duyệt không tìm thấy tính năng:

```
Hello,

Thank you for the review. Account deletion is available in the app:
Profile tab > Settings > Account > Delete account.

We have attached a screen recording showing the full flow with the
demo account (demo@example.com / password provided in App Review
Information).

Please let us know if anything else is needed.
```

Khi đã sửa:

```
Hello,

Thank you for the feedback regarding Guideline 5.1.1.

In build 1.4.2 (57) we have:
1. Added the NSCameraUsageDescription purpose string explaining that
   the camera is used to scan QR codes on receipts.
2. Removed the location permission request, which was no longer used.

The changes can be verified on the Scan screen.
```

## Sau khi được duyệt

Ghi lại lý do bị từ chối và cách sửa. Nếu store-check chưa có quy tắc cho trường hợp đó, hãy thêm vào `rules.json` để lần sau máy bắt được.
