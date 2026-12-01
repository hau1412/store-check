<!-- Tệp này do scripts/gen_docs.py sinh ra. Đừng sửa tay; hãy sửa store_check/data/rules.json rồi chạy lại. -->

# Checklist trước khi gửi duyệt

Dùng cho cả người không lập trình. Mục có chữ **(máy kiểm)** được lệnh `store-check scan` kiểm tự động; các mục còn lại bạn phải tự xác nhận.

## Apple App Store

### Kỹ thuật

- [ ] `APL-001` Phải build bằng Xcode 26 và SDK iOS 26 trở lên **(máy kiểm)**
- [ ] `APL-016` Biểu tượng 1024x1024 có kênh alpha (trong suốt) **(máy kiểm)**
- [ ] `APL-017` Thiếu màn hình khởi động (launch screen) **(máy kiểm)**
- [ ] `APL-018` Chưa khai báo mã hóa (ITSAppUsesNonExemptEncryption) **(máy kiểm)**
- [ ] `APL-019` Tắt App Transport Security toàn cục (NSAllowsArbitraryLoads) **(máy kiểm)**
- [ ] `APL-020` Khai báo chế độ chạy nền nhưng không thấy mã dùng tới **(máy kiểm)**

### Quyền riêng tư

- [ ] `APL-002` Thiếu mô tả mục đích dùng camera (NSCameraUsageDescription) **(máy kiểm)**
- [ ] `APL-003` Thiếu mô tả mục đích dùng micro (NSMicrophoneUsageDescription) **(máy kiểm)**
- [ ] `APL-004` Thiếu mô tả mục đích truy cập thư viện ảnh **(máy kiểm)**
- [ ] `APL-005` Thiếu mô tả mục đích dùng vị trí **(máy kiểm)**
- [ ] `APL-006` Thiếu mô tả mục đích truy cập danh bạ **(máy kiểm)**
- [ ] `APL-007` Thiếu mô tả mục đích dùng Bluetooth, Face ID, lịch, chuyển động hoặc sức khỏe **(máy kiểm)**
- [ ] `APL-008` Chuỗi mô tả mục đích quá ngắn hoặc chung chung **(máy kiểm)**
- [ ] `APL-009` Thiếu privacy manifest (PrivacyInfo.xcprivacy) khi dùng API cần khai báo lý do **(máy kiểm)**
- [ ] `APL-010` Theo dõi người dùng nhưng thiếu App Tracking Transparency **(máy kiểm)**
- [ ] `APL-022` Gửi dữ liệu cá nhân cho AI bên thứ ba cần công bố và xin phép rõ ràng **(máy kiểm)**
- [ ] `APL-027` Nhãn quyền riêng tư (App Privacy) phải khớp với dữ liệu app thật sự thu thập

### Tài khoản

- [ ] `APL-011` Có đăng nhập bên thứ ba nhưng không thấy Sign in with Apple **(máy kiểm)**
- [ ] `APL-012` Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản trong app **(máy kiểm)**

### Thanh toán

- [ ] `APL-013` Có cổng thanh toán ngoài nhưng không thấy In-App Purchase **(máy kiểm)**
- [ ] `APL-014` Có mua trong app nhưng không thấy nút khôi phục giao dịch **(máy kiểm)**
- [ ] `APL-015` Gói thuê bao thiếu liên kết Điều khoản sử dụng và Chính sách quyền riêng tư **(máy kiểm)**

### Nội dung

- [ ] `APL-021` Nhắc tới Android hoặc Google Play trong app hay mô tả trên App Store **(máy kiểm)**
- [ ] `APL-023` Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn **(máy kiểm)**
- [ ] `APL-028` App chỉ là vỏ bọc trang web **(máy kiểm)**

### Hoàn thiện

- [ ] `APL-024` Cung cấp tài khoản thử và hướng dẫn cho người duyệt
- [ ] `APL-025` Ảnh chụp màn hình và mô tả phải đúng với app thật
- [ ] `APL-026` Trả lời đủ bộ câu hỏi xếp hạng độ tuổi mới

### Tài chính

- [ ] `APL-029` App tài chính, cho vay, tiền mã hóa phải do pháp nhân có giấy phép đăng

## Google Play

### Kỹ thuật

- [ ] `GGL-001` targetSdkVersion phải từ 36 (Android 16) trở lên **(máy kiểm)**
- [ ] `GGL-003` Thư viện native (.so) chưa hỗ trợ trang nhớ 16 KB **(máy kiểm)**
- [ ] `GGL-011` Dịch vụ chạy nền trước (foreground service) thiếu khai báo loại **(máy kiểm)**
- [ ] `GGL-012` Manifest bật android:debuggable hoặc bản phát hành ký bằng khóa debug **(máy kiểm)**
- [ ] `GGL-013` Cho phép kết nối HTTP không mã hóa (usesCleartextTraffic) **(máy kiểm)**
- [ ] `GGL-015` Tên gói còn là mặc định (com.example) **(máy kiểm)**

### Thanh toán

- [ ] `GGL-002` Play Billing Library phải từ phiên bản 8 trở lên **(máy kiểm)**
- [ ] `GGL-017` Có cổng thanh toán ngoài nhưng không thấy Google Play Billing **(máy kiểm)**

### Quyền

- [ ] `GGL-004` Dùng quyền SMS hoặc nhật ký cuộc gọi **(máy kiểm)**
- [ ] `GGL-005` Dùng quyền truy cập toàn bộ tệp (MANAGE_EXTERNAL_STORAGE) **(máy kiểm)**
- [ ] `GGL-006` Dùng quyền xem mọi app đã cài (QUERY_ALL_PACKAGES) **(máy kiểm)**
- [ ] `GGL-007` Dùng quyền vị trí chạy nền (ACCESS_BACKGROUND_LOCATION) **(máy kiểm)**
- [ ] `GGL-008` Dùng quyền đọc toàn bộ danh bạ (READ_CONTACTS) **(máy kiểm)**
- [ ] `GGL-009` Dùng quyền đọc toàn bộ ảnh và video (READ_MEDIA_IMAGES, READ_MEDIA_VIDEO) **(máy kiểm)**
- [ ] `GGL-010` Dùng quyền nhạy cảm cần khai báo riêng **(máy kiểm)**

### Tài khoản

- [ ] `GGL-014` Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản **(máy kiểm)**

### Nội dung

- [ ] `GGL-016` Nhắc tới App Store hoặc iOS trong mô tả trên Google Play **(máy kiểm)**
- [ ] `GGL-018` Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn **(máy kiểm)**

### Quyền riêng tư

- [ ] `GGL-019` Biểu mẫu Data safety phải khớp với dữ liệu app và SDK thu thập

### Tài khoản nhà phát triển

- [ ] `GGL-020` Tài khoản cá nhân mới phải chạy thử nghiệm kín trước khi phát hành
- [ ] `GGL-021` Hoàn tất xác minh nhà phát triển và đăng ký app

### Tài chính

- [ ] `GGL-022` App cho vay cá nhân phải công bố điều kiện vay và có giấy phép **(máy kiểm)**

## Chung cho cả hai kho

### Hoàn thiện

- [ ] `CHG-001` Còn nội dung giữ chỗ hoặc dữ liệu thử **(máy kiểm)**
- [ ] `CHG-002` Mã nguồn còn trỏ tới máy chủ thử hoặc máy cục bộ **(máy kiểm)**

### Quyền riêng tư

- [ ] `CHG-003` Không thấy liên kết chính sách quyền riêng tư **(máy kiểm)**
- [ ] `CHG-005` Không ép người dùng cấp quyền để dùng app

### Bảo mật

- [ ] `CHG-004` Khóa bí mật nằm trong mã nguồn **(máy kiểm)**

### Trẻ em

- [ ] `CHG-006` App cho trẻ em không được có quảng cáo theo hành vi hay SDK phân tích không được chứng nhận

### Nội dung

- [ ] `CHG-007` Không dùng thương hiệu, hình ảnh, nhạc của người khác khi chưa được phép

### Game

- [ ] `CHG-008` Công bố tỉ lệ rơi vật phẩm của hộp quà ngẫu nhiên

## Quy định tại Việt Nam

### Game

- [ ] `VN-001` Game phát hành tại Việt Nam phải có giấy phép hoặc giấy chứng nhận **(máy kiểm)**
- [ ] `VN-002` Game phải xác thực người chơi bằng số điện thoại và giới hạn giờ chơi của người dưới 18 tuổi
- [ ] `VN-003` Game mô phỏng sòng bạc, đánh bài, cá cược không được cấp phép tại Việt Nam **(máy kiểm)**

### Dữ liệu cá nhân

- [ ] `VN-004` Thu thập dữ liệu cá nhân phải có sự đồng ý rõ ràng, tự nguyện của người dùng **(máy kiểm)**
- [ ] `VN-005` App cho người dùng Việt Nam nên có giao diện và chính sách bằng tiếng Việt **(máy kiểm)**
- [ ] `VN-006` Xử lý dữ liệu cá nhân nhạy cảm phải thông báo rõ cho người dùng **(máy kiểm)**
- [ ] `VN-007` Xử lý dữ liệu của trẻ em cần sự đồng ý của người đại diện, và của cả trẻ từ đủ 7 tuổi
- [ ] `VN-008` Chuyển dữ liệu cá nhân ra nước ngoài phải lập hồ sơ đánh giá tác động **(máy kiểm)**
- [ ] `VN-009` Có quy trình thông báo khi lộ dữ liệu và xử lý yêu cầu của người dùng

### Mạng xã hội

- [ ] `VN-010` Tính năng mạng xã hội phải xác thực người dùng và gỡ nội dung vi phạm đúng hạn **(máy kiểm)**

### Thương mại điện tử

- [ ] `VN-011` App bán hàng hoặc sàn giao dịch phải làm thủ tục với Bộ Công Thương và công khai thông tin **(máy kiểm)**

### Trí tuệ nhân tạo

- [ ] `VN-012` Tính năng AI phải báo cho người dùng biết và gắn nhãn nội dung do AI tạo **(máy kiểm)**

### Nội dung

- [ ] `VN-013` Bản đồ phải thể hiện đúng chủ quyền Việt Nam **(máy kiểm)**

### An ninh mạng

- [ ] `VN-014` Kiểm tra nghĩa vụ lưu trữ dữ liệu tại Việt Nam

### Tài chính

- [ ] `VN-015` Dịch vụ ví điện tử, thanh toán, cho vay cần giấy phép của Ngân hàng Nhà nước **(máy kiểm)**

### Hoàn thiện

- [ ] `VN-016` Kiểm tra xếp hạng độ tuổi và trang sản phẩm cho thị trường Việt Nam
