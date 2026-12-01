---
name: bi-tu-choi
description: Giúp xử lý khi app bị App Store hoặc Google Play từ chối hay gỡ: đọc thư từ chối, tra mã hướng dẫn (Guideline 5.1.1, ITMS-91053, tên chính sách Google Play), chỉ ra cách sửa, và soạn thư trả lời hoặc kháng nghị bằng tiếng Anh. Dùng khi người dùng dán nội dung thư từ chối, ảnh chụp Resolution Center hay Policy status, hoặc hỏi "app bị reject phải làm sao".
---

# Khi app bị từ chối

Nói với người dùng bằng tiếng Việt. Thư gửi cho Apple hoặc Google viết bằng tiếng Anh.

## Công cụ

Trình chạy nằm trong thư mục của skill này (cần Python 3.9 trở lên):

```bash
python3 <thư mục skill>/scripts/chay.py rules --tim "5.1.1"       # tra theo mã hướng dẫn hoặc tên chính sách
python3 <thư mục skill>/scripts/chay.py rules --id <MÃ>           # chi tiết, cách sửa, nguồn
python3 <thư mục skill>/scripts/chay.py scan <thư-mục-app> --json # quét lại mã nguồn nếu có
```

## Các bước

### 1. Đọc thư từ chối

- Tách từng lý do. Một lần từ chối có thể nêu nhiều lý do, và nên xử lý hết trong một lần gửi lại.
- Ghi lại mã của từng lý do: Apple dùng "Guideline x.y.z" hoặc mã `ITMS-9xxxx`; Google dùng tên chính sách (ví dụ "User Data policy", "Target API level").
- Nếu người dùng chỉ kể lại bằng lời, hỏi xin nguyên văn thư hoặc ảnh chụp. Mã hướng dẫn quyết định cách sửa.

### 2. Tra quy tắc

Với từng mã, chạy `rules --tim "<mã>"`. Thử cả dạng ngắn: "5.1.1(v)" thì thử thêm "5.1.1"; tên chính sách Google thì thử một vài từ chính. Xem `--id` các quy tắc tìm được để lấy `cach_sua` và `nguon`.

Nếu không có quy tắc nào khớp, nói rõ store-check chưa có quy tắc cho lý do này, rồi giải thích dựa trên nguyên văn thư và trang chính sách chính thức. Không bịa số điều khoản.

### 3. Phân loại từng lý do

| Loại | Dấu hiệu | Hướng xử lý |
|---|---|---|
| Lỗi thật | App crash, thiếu chuỗi mục đích, thiếu xóa tài khoản, sai target API | Sửa rồi gửi lại, không cần tranh luận |
| Người duyệt hiểu nhầm | Tính năng có nhưng họ không thấy, họ không đăng nhập được, họ nghĩ hàng vật lý là nội dung số | Trả lời kèm bằng chứng (đường dẫn trong app, video quay màn hình), chưa cần sửa mã |

Nếu có mã nguồn, chạy `scan` để xem còn lỗi chặn nào khác chưa bị nêu, tránh bị từ chối thêm vòng nữa.

### 4. Hướng xử lý theo kho

**Apple App Store**

1. Trả lời ngay trong luồng trao đổi với App Review trên App Store Connect khi cần làm rõ. Đây là cách nhanh nhất.
2. Nếu là lỗi thật: sửa, gửi bản mới, ghi trong "Notes for Review" đã sửa gì và xem ở đâu.
3. Kháng nghị lên App Review Board chỉ khi có lập luận rõ rằng hướng dẫn bị áp dụng sai. Kháng nghị không phải là cách gửi lại.

**Google Play**

1. Xem trang Policy status trong Play Console để biết chính xác bản build, màn hình hay mục khai báo nào vi phạm.
2. Sửa và gửi bản mới với versionCode cao hơn. Google xét mọi kênh, nên bản cũ vi phạm trong kênh thử nghiệm cũng phải được thay.
3. Kháng nghị từ chính trang thông báo vi phạm nếu tin là quyết định sai. Tài khoản bị chấm dứt cũng kháng nghị được; đừng tạo tài khoản mới để lách.

### 5. Soạn thư trả lời

Viết ngắn, lịch sự, bằng tiếng Anh, có bằng chứng cụ thể. Dùng thông tin thật người dùng cung cấp, không tự bịa số build, đường dẫn hay tài khoản. Mẫu:

Khi người duyệt không tìm thấy tính năng:

```
Hello,

Thank you for the review. <Tính năng> is available in the app:
<Tab> > <Màn hình> > <Nút>.

We have attached a screen recording showing the full flow with the
demo account provided in App Review Information.

Please let us know if anything else is needed.
```

Khi đã sửa:

```
Hello,

Thank you for the feedback regarding Guideline <mã>.

In build <phiên bản> (<số build>) we have:
1. <Việc đã sửa thứ nhất>.
2. <Việc đã sửa thứ hai>.

The changes can be verified on the <tên màn hình> screen.
```

Kèm bản dịch tiếng Việt ngắn để người dùng hiểu mình sắp gửi gì.

## Lỗi hay gặp với app Việt Nam

- Người duyệt không đăng nhập được vì chỉ có OTP số điện thoại Việt Nam: cung cấp số thử có mã OTP cố định hoặc tài khoản email và mật khẩu.
- App chặn người dùng ngoài Việt Nam: mở cho tài khoản thử, hoặc gửi video minh họa.
- Bán hàng vật lý bị hiểu là nội dung số: giải thích hàng được giao ngoài đời, thuộc Guideline 3.1.3(e).
- App tài chính, y tế, game: đính kèm giấy phép ngay từ lần gửi đầu.
- Google báo quyền mà mã không khai báo (`READ_SMS`, `READ_MEDIA_IMAGES`): quyền do thư viện tự thêm. Xem manifest đã gộp trong Android Studio, gỡ bằng `tools:node="remove"`.

## Không được làm

- Không tự gửi thư trả lời hay kháng nghị thay người dùng. Chỉ soạn để người dùng xem và tự gửi.
- Không khuyên tạo tài khoản nhà phát triển mới để lách lệnh cấm.
- Sau khi được duyệt, nếu store-check chưa có quy tắc cho lý do này, gợi ý người dùng góp quy tắc mới cho dự án tại https://github.com/hau1412/store-check.
