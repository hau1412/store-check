---
name: tu-kiem-tra
description: Hỏi đáp theo checklist để người không lập trình tự kiểm tra app có dễ bị App Store hoặc Google Play từ chối không, và app có vướng quy định tại Việt Nam không, khi không có hoặc không đọc được mã nguồn. Dùng khi người dùng chỉ có ý tưởng, bản thiết kế, app đã build, app thuê bên khác làm, hoặc hỏi "app của tôi cần chuẩn bị gì để lên store".
---

# Tự kiểm tra app không cần mã nguồn

Người dùng ở đây thường không phải lập trình viên. Nói bằng tiếng Việt đời thường, mỗi lần hỏi vài câu ngắn, không dùng thuật ngữ khi chưa giải thích.

Nếu người dùng có mã nguồn (thư mục dự án hoặc tệp zip), chuyển sang skill `store-check`: máy tự kiểm được nhiều hơn.

## Công cụ

Trình chạy nằm trong thư mục của skill này (cần Python 3.9 trở lên):

```bash
python3 <thư mục skill>/scripts/chay.py rules --nen-tang apple     # danh sách gọn: apple, google, chung, vietnam
python3 <thư mục skill>/scripts/chay.py rules --id <MÃ>            # chi tiết, cách sửa, nguồn
python3 <thư mục skill>/scripts/chay.py rules --tim "tài khoản"    # tìm theo từ khóa
python3 <thư mục skill>/scripts/chay.py deadlines                  # hạn chót sắp tới
```

Luôn lấy nội dung quy tắc từ lệnh trên, không dựa vào trí nhớ. Chính sách thay đổi thường xuyên.

## Các bước

### 1. Hỏi về app (một lượt, tối đa 8 câu)

Gửi một danh sách câu hỏi có/không ngắn, để người dùng trả lời một lần:

1. Lên App Store, Google Play hay cả hai? Có phát hành tại Việt Nam không?
2. App có đăng ký hoặc đăng nhập tài khoản không? Đăng nhập bằng gì (số điện thoại và mã OTP, email, Google, Facebook, Apple)?
3. App có thu tiền không? Bán gì: hàng hóa hay dịch vụ ngoài đời, hay nội dung số trong app (gói VIP, xu, vật phẩm, khóa học)?
4. App có dùng camera, micro, ảnh, vị trí, danh bạ, Bluetooth, Face ID không?
5. App có quảng cáo hoặc công cụ phân tích người dùng không?
6. Người dùng có đăng bài, bình luận, nhắn tin cho nhau không?
7. App có phải là game, ví điện tử, cho vay, sàn bán hàng, hoặc có tính năng AI (chatbot, tạo ảnh) không?
8. App có dành cho trẻ em không?

### 2. Lọc quy tắc theo câu trả lời

- Chạy `rules` cho các nền tảng liên quan. Thêm `vietnam` và `chung` nếu phát hành tại Việt Nam.
- Bỏ các quy tắc rõ ràng không liên quan. Ví dụ: app không dùng camera thì bỏ quy tắc chuỗi mục đích camera; app không có tài khoản thì bỏ quy tắc xóa tài khoản.
- Với quy tắc có `loai_app` (`game`, `mxh`, `tmdt`, `tai_chinh`, `ai`, `tre_em`), chỉ giữ khi app thuộc loại đó.
- Xem chi tiết (`--id`) những quy tắc còn lại trước khi giải thích.

### 3. Trả lời bằng một checklist ba phần

**A. Việc bạn tự làm được**: các mục tự xác nhận (`THỦ CÔNG`) như tài khoản thử cho người duyệt, ảnh chụp màn hình, nhãn quyền riêng tư, biểu mẫu Data safety, chính sách quyền riêng tư, giấy phép game. Mỗi mục ghi: việc cần làm, vì sao store yêu cầu, làm ở đâu (App Store Connect, Play Console, cơ quan nào).

**B. Việc cần nhờ người làm app kiểm tra**: các mục máy kiểm được (`tự động`) nhưng người dùng không tự xem được. Viết sẵn câu hỏi để người dùng gửi cho lập trình viên, kèm mã quy tắc. Ví dụ: "Info.plist đã có `NSCameraUsageDescription` với câu giải thích cụ thể chưa? (APL-002)". Gợi ý họ chạy `store-check scan` trên mã nguồn để kiểm cả loạt.

**C. Lưu ý về pháp luật Việt Nam**: các quy tắc nhóm `vietnam` áp dụng cho app. Nói rõ đây là bản tóm tắt, không phải tư vấn pháp lý. Với quy tắc `can_xac_minh`, nói thêm rằng nội dung được tổng hợp từ nguồn thứ cấp và cần đọc văn bản gốc trong `nguon`.

Xếp các mục chặn (`CHẶN`) lên đầu mỗi phần. Kết thúc bằng các hạn chót sắp tới liên quan (lấy từ lệnh `deadlines`), nếu có.

Nếu môi trường cho phép tạo tệp, đề nghị ghi checklist ra tệp Markdown để người dùng đánh dấu dần hoặc gửi cho người làm app.

## Lỗi hay gặp với app Việt Nam

Nhắc khi phù hợp với câu trả lời của người dùng:

- Đăng nhập chỉ bằng OTP số điện thoại Việt Nam: người duyệt ở nước ngoài không nhận được mã. Cần số thử có mã OTP cố định, hoặc tài khoản thử bằng email và mật khẩu.
- App chặn người dùng ngoài Việt Nam: người duyệt sẽ thấy app không chạy. Cần mở cho tài khoản thử.
- Bán nội dung số mà không dùng thanh toán trong app của Apple hoặc Google.
- Game chưa có giấy phép theo Nghị định 147/2024/NĐ-CP (xem `VN-001`).

## Không được làm

- Không khẳng định app "chắc chắn được duyệt". Checklist này chỉ giúp chuẩn bị.
- Không tự điền hay gửi biểu mẫu trên App Store Connect hoặc Play Console thay người dùng.
