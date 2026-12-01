<!-- Tệp này do scripts/gen_docs.py sinh ra. Đừng sửa tay; hãy sửa store_check/data/rules.json rồi chạy lại. -->

# Danh mục quy tắc

Phiên bản dữ liệu 1.0.0, cập nhật ngày 2026-11-30. Tổng cộng 75 quy tắc.

## Apple App Store (29 quy tắc)

| Mã | Mức | Nhóm | Quy tắc | Kiểm |
|---|---|---|---|---|
| [APL-001](#apl-001) | Chặn | Kỹ thuật | Phải build bằng Xcode 26 và SDK iOS 26 trở lên | Tự động |
| [APL-002](#apl-002) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích dùng camera (NSCameraUsageDescription) | Tự động |
| [APL-003](#apl-003) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích dùng micro (NSMicrophoneUsageDescription) | Tự động |
| [APL-004](#apl-004) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích truy cập thư viện ảnh | Tự động |
| [APL-005](#apl-005) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích dùng vị trí | Tự động |
| [APL-006](#apl-006) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích truy cập danh bạ | Tự động |
| [APL-007](#apl-007) | Chặn | Quyền riêng tư | Thiếu mô tả mục đích dùng Bluetooth, Face ID, lịch, chuyển động hoặc sức khỏe | Tự động |
| [APL-008](#apl-008) | Cảnh báo | Quyền riêng tư | Chuỗi mô tả mục đích quá ngắn hoặc chung chung | Tự động |
| [APL-009](#apl-009) | Chặn | Quyền riêng tư | Thiếu privacy manifest (PrivacyInfo.xcprivacy) khi dùng API cần khai báo lý do | Tự động |
| [APL-010](#apl-010) | Chặn | Quyền riêng tư | Theo dõi người dùng nhưng thiếu App Tracking Transparency | Tự động |
| [APL-011](#apl-011) | Cảnh báo | Tài khoản | Có đăng nhập bên thứ ba nhưng không thấy Sign in with Apple | Tự động |
| [APL-012](#apl-012) | Chặn | Tài khoản | Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản trong app | Tự động |
| [APL-013](#apl-013) | Cảnh báo | Thanh toán | Có cổng thanh toán ngoài nhưng không thấy In-App Purchase | Tự động |
| [APL-014](#apl-014) | Cảnh báo | Thanh toán | Có mua trong app nhưng không thấy nút khôi phục giao dịch | Tự động |
| [APL-015](#apl-015) | Cảnh báo | Thanh toán | Gói thuê bao thiếu liên kết Điều khoản sử dụng và Chính sách quyền riêng tư | Tự động |
| [APL-016](#apl-016) | Chặn | Kỹ thuật | Biểu tượng 1024x1024 có kênh alpha (trong suốt) | Tự động |
| [APL-017](#apl-017) | Chặn | Kỹ thuật | Thiếu màn hình khởi động (launch screen) | Tự động |
| [APL-018](#apl-018) | Cảnh báo | Kỹ thuật | Chưa khai báo mã hóa (ITSAppUsesNonExemptEncryption) | Tự động |
| [APL-019](#apl-019) | Cảnh báo | Kỹ thuật | Tắt App Transport Security toàn cục (NSAllowsArbitraryLoads) | Tự động |
| [APL-020](#apl-020) | Cảnh báo | Kỹ thuật | Khai báo chế độ chạy nền nhưng không thấy mã dùng tới | Tự động |
| [APL-021](#apl-021) | Cảnh báo | Nội dung | Nhắc tới Android hoặc Google Play trong app hay mô tả trên App Store | Tự động |
| [APL-022](#apl-022) | Cảnh báo | Quyền riêng tư | Gửi dữ liệu cá nhân cho AI bên thứ ba cần công bố và xin phép rõ ràng | Tự động |
| [APL-023](#apl-023) | Cảnh báo | Nội dung | Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn | Tự động |
| [APL-024](#apl-024) | Tự xác nhận | Hoàn thiện | Cung cấp tài khoản thử và hướng dẫn cho người duyệt | Thủ công |
| [APL-025](#apl-025) | Tự xác nhận | Hoàn thiện | Ảnh chụp màn hình và mô tả phải đúng với app thật | Thủ công |
| [APL-026](#apl-026) | Tự xác nhận | Hoàn thiện | Trả lời đủ bộ câu hỏi xếp hạng độ tuổi mới | Thủ công |
| [APL-027](#apl-027) | Tự xác nhận | Quyền riêng tư | Nhãn quyền riêng tư (App Privacy) phải khớp với dữ liệu app thật sự thu thập | Thủ công |
| [APL-028](#apl-028) | Cảnh báo | Nội dung | App chỉ là vỏ bọc trang web | Tự động |
| [APL-029](#apl-029) | Tự xác nhận | Tài chính | App tài chính, cho vay, tiền mã hóa phải do pháp nhân có giấy phép đăng | Thủ công |

### APL-001

**Phải build bằng Xcode 26 và SDK iOS 26 trở lên**

Từ 28/04/2026, mọi bản tải lên App Store Connect phải được build bằng Xcode 26 trở lên với SDK iOS 26, iPadOS 26, tvOS 26, visionOS 26 hoặc watchOS 26. Quy định này nói về SDK dùng để build, không phải phiên bản iOS tối thiểu mà app hỗ trợ.

- Cách sửa: Cập nhật Xcode lên 26 trở lên. Với Expo, nâng lên SDK 54 trở lên hoặc chỉ định image Xcode 26 trong eas.json. Với Flutter và React Native, nâng phiên bản framework tương thích Xcode 26.
- Căn cứ: Apple Upcoming Requirements: SDK minimum requirements
- Nguồn: <https://developer.apple.com/news/upcoming-requirements/>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-002

**Thiếu mô tả mục đích dùng camera (NSCameraUsageDescription)**

App gọi API camera mà Info.plist không có chuỗi giải thích mục đích sẽ bị từ chối ngay khi tải lên (lỗi ITMS-90683) hoặc bị crash khi xin quyền.

- Cách sửa: Thêm NSCameraUsageDescription vào Info.plist, viết rõ app dùng camera để làm gì, ví dụ: "Dùng camera để chụp ảnh đại diện của bạn".
- Căn cứ: Guideline 5.1.1(ii); ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-003

**Thiếu mô tả mục đích dùng micro (NSMicrophoneUsageDescription)**

App ghi âm hoặc quay video mà không khai báo mục đích dùng micro sẽ bị từ chối khi tải lên.

- Cách sửa: Thêm NSMicrophoneUsageDescription vào Info.plist với lý do cụ thể.
- Căn cứ: Guideline 5.1.1(ii); ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-004

**Thiếu mô tả mục đích truy cập thư viện ảnh**

App đọc hoặc lưu ảnh mà thiếu NSPhotoLibraryUsageDescription (đọc) hoặc NSPhotoLibraryAddUsageDescription (chỉ lưu).

- Cách sửa: Thêm khóa tương ứng vào Info.plist. Nếu chỉ cần cho người dùng chọn ảnh, hãy dùng PHPickerViewController vì không cần xin quyền.
- Căn cứ: Guideline 5.1.1(ii); ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-005

**Thiếu mô tả mục đích dùng vị trí**

App dùng định vị mà không có NSLocationWhenInUseUsageDescription. Nếu xin quyền "Luôn luôn" thì cần thêm NSLocationAlwaysAndWhenInUseUsageDescription.

- Cách sửa: Thêm khóa vào Info.plist và chỉ xin mức quyền thấp nhất đủ dùng. Apple thường từ chối app xin "Luôn luôn" mà không có tính năng nền rõ ràng.
- Căn cứ: Guideline 5.1.1(ii), 5.1.5; ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.5>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-006

**Thiếu mô tả mục đích truy cập danh bạ**

App đọc danh bạ mà thiếu NSContactsUsageDescription.

- Cách sửa: Thêm khóa vào Info.plist. Không được tải danh bạ lên máy chủ khi chưa có sự đồng ý rõ ràng, và không dùng danh bạ để gửi tin mời hàng loạt.
- Căn cứ: Guideline 5.1.1(ii), 5.1.2(iv); ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.2>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-007

**Thiếu mô tả mục đích dùng Bluetooth, Face ID, lịch, chuyển động hoặc sức khỏe**

Mỗi API nhạy cảm cần một chuỗi mục đích riêng: NSBluetoothAlwaysUsageDescription, NSFaceIDUsageDescription, NSCalendarsFullAccessUsageDescription, NSMotionUsageDescription, NSHealthShareUsageDescription.

- Cách sửa: Thêm đúng khóa cho từng API mà app (hoặc thư viện bên thứ ba) có gọi.
- Căn cứ: Guideline 5.1.1(ii); ITMS-90683
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-008

**Chuỗi mô tả mục đích quá ngắn hoặc chung chung**

Apple từ chối các chuỗi kiểu "App cần quyền camera" vì không nói rõ dùng để làm gì. Người duyệt muốn thấy mục đích cụ thể kèm ví dụ.

- Cách sửa: Viết lại theo mẫu: "<Tên app> dùng <quyền> để <việc cụ thể>, ví dụ <ví dụ>". Nên có bản tiếng Việt trong InfoPlist.strings.
- Căn cứ: Guideline 5.1.1(ii)
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-009

**Thiếu privacy manifest (PrivacyInfo.xcprivacy) khi dùng API cần khai báo lý do**

App dùng các API thuộc nhóm "required reason" (UserDefaults, thời gian sửa tệp, thời gian khởi động máy, dung lượng đĩa, bàn phím đang bật) phải khai báo lý do trong PrivacyInfo.xcprivacy, nếu không sẽ nhận lỗi ITMS-91053.

- Cách sửa: Tạo tệp PrivacyInfo.xcprivacy trong target chính, khai báo NSPrivacyAccessedAPITypes với mã lý do phù hợp, và cập nhật các SDK bên thứ ba lên bản có kèm privacy manifest.
- Căn cứ: ITMS-91053; Privacy manifest files
- Nguồn: <https://developer.apple.com/documentation/bundleresources/privacy-manifest-files>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-010

**Theo dõi người dùng nhưng thiếu App Tracking Transparency**

App có SDK quảng cáo hoặc đo lường dùng IDFA phải hiện hộp thoại xin phép theo dõi và có NSUserTrackingUsageDescription. Không được chặn tính năng hay thưởng tiền để ép người dùng đồng ý.

- Cách sửa: Thêm NSUserTrackingUsageDescription, gọi ATTrackingManager.requestTrackingAuthorization trước khi khởi tạo SDK theo dõi, và khai báo đúng trong nhãn quyền riêng tư của app.
- Căn cứ: Guideline 5.1.2(i)
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.2>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-011

**Có đăng nhập bên thứ ba nhưng không thấy Sign in with Apple**

App dùng đăng nhập Google, Facebook hoặc tương tự làm cách đăng nhập chính phải cung cấp thêm một lựa chọn tương đương về quyền riêng tư: chỉ thu tên và email, cho ẩn email, không theo dõi để quảng cáo. Sign in with Apple là cách đáp ứng phổ biến nhất.

- Cách sửa: Thêm Sign in with Apple, hoặc xác nhận app thuộc ngoại lệ (chỉ dùng tài khoản riêng của công ty, app doanh nghiệp, giáo dục, hoặc dùng định danh do nhà nước cấp).
- Căn cứ: Guideline 4.8
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#4.8>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-012

**Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản trong app**

App cho phép tạo tài khoản thì phải cho người dùng bắt đầu xóa tài khoản ngay trong app. Chỉ vô hiệu hóa tạm thời, hoặc bắt gọi điện hay gửi email, là không đủ.

- Cách sửa: Thêm mục "Xóa tài khoản" trong phần cài đặt tài khoản, xóa thật dữ liệu trên máy chủ, và thu hồi token Sign in with Apple nếu có dùng. Nếu đã có mà công cụ không nhận ra, hãy bỏ qua quy tắc này trong .store-check.json kèm lý do.
- Căn cứ: Guideline 5.1.1(v)
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-013

**Có cổng thanh toán ngoài nhưng không thấy In-App Purchase**

Nội dung số, tính năng mở khóa, gói thuê bao và vật phẩm trong game phải bán qua In-App Purchase. Cổng thanh toán ngoài (MoMo, ZaloPay, VNPay, Stripe, PayPal) chỉ hợp lệ cho hàng hóa và dịch vụ dùng ngoài app.

- Cách sửa: Nếu app bán nội dung số, chuyển sang StoreKit. Nếu chỉ bán hàng hóa vật lý hoặc dịch vụ ngoài đời, ghi rõ điều đó trong ghi chú gửi người duyệt và bỏ qua quy tắc này.
- Căn cứ: Guideline 3.1.1, 3.1.3(e)
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#3.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-014

**Có mua trong app nhưng không thấy nút khôi phục giao dịch**

App bán vật phẩm không tiêu hao hoặc gói thuê bao phải có cách khôi phục giao dịch đã mua.

- Cách sửa: Thêm nút "Khôi phục giao dịch mua" gọi AppStore.sync() hoặc restoreCompletedTransactions().
- Căn cứ: Guideline 3.1.1
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#3.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-015

**Gói thuê bao thiếu liên kết Điều khoản sử dụng và Chính sách quyền riêng tư**

Màn hình mua gói tự gia hạn phải nêu tên gói, thời hạn, giá, và có liên kết hoạt động tới Điều khoản sử dụng (EULA) và Chính sách quyền riêng tư, cả trong app lẫn trong mô tả trên App Store.

- Cách sửa: Thêm hai liên kết này vào màn hình paywall và vào phần mô tả hoặc trường EULA trong App Store Connect.
- Căn cứ: Guideline 3.1.2
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#3.1.2>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-016

**Biểu tượng 1024x1024 có kênh alpha (trong suốt)**

App Store Connect từ chối biểu tượng marketing 1024x1024 có kênh alpha hoặc vùng trong suốt.

- Cách sửa: Xuất lại biểu tượng dạng PNG không có alpha (RGB), nền đặc.
- Căn cứ: App Store Connect: yêu cầu về biểu tượng
- Nguồn: <https://developer.apple.com/design/human-interface-guidelines/app-icons>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-017

**Thiếu màn hình khởi động (launch screen)**

Info.plist phải có UILaunchStoryboardName hoặc UILaunchScreen. Thiếu khóa này app sẽ chạy ở chế độ tương thích màn hình nhỏ và bị từ chối khi tải lên.

- Cách sửa: Thêm LaunchScreen.storyboard và khai báo UILaunchStoryboardName, hoặc dùng từ điển UILaunchScreen.
- Căn cứ: Guideline 2.1; yêu cầu launch storyboard của App Store Connect
- Nguồn: <https://developer.apple.com/documentation/bundleresources/information-property-list/uilaunchscreen>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-018

**Chưa khai báo mã hóa (ITSAppUsesNonExemptEncryption)**

Thiếu khóa này thì mỗi lần tải bản build lên bạn phải trả lời tay câu hỏi về tuân thủ xuất khẩu mã hóa, và bản build bị kẹt ở trạng thái "Missing Compliance".

- Cách sửa: Nếu app chỉ dùng HTTPS và mã hóa chuẩn của hệ điều hành, thêm ITSAppUsesNonExemptEncryption = NO vào Info.plist.
- Căn cứ: App Store Connect: Export compliance
- Nguồn: <https://developer.apple.com/documentation/security/complying-with-encryption-export-regulations>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-019

**Tắt App Transport Security toàn cục (NSAllowsArbitraryLoads)**

Cho phép mọi kết nối HTTP không mã hóa khiến người duyệt yêu cầu giải trình và làm lộ dữ liệu người dùng.

- Cách sửa: Bỏ NSAllowsArbitraryLoads, chuyển máy chủ sang HTTPS. Nếu buộc phải có ngoại lệ, chỉ khai báo cho từng tên miền trong NSExceptionDomains.
- Căn cứ: Guideline 2.5; App Transport Security
- Nguồn: <https://developer.apple.com/documentation/bundleresources/information-property-list/nsapptransportsecurity>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-020

**Khai báo chế độ chạy nền nhưng không thấy mã dùng tới**

UIBackgroundModes chỉ được khai báo cho đúng mục đích: phát nhạc, định vị, VoIP... Khai báo thừa là lý do từ chối quen thuộc.

- Cách sửa: Xóa các chế độ nền không dùng khỏi Info.plist, hoặc ghi rõ tính năng dùng tới chúng trong ghi chú gửi người duyệt.
- Căn cứ: Guideline 2.5.4
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.5.4>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-021

**Nhắc tới Android hoặc Google Play trong app hay mô tả trên App Store**

Apple không cho nhắc tên nền tảng khác trong mô tả, ảnh chụp màn hình hay giao diện app.

- Cách sửa: Xóa các chuỗi nhắc tới Android, Google Play, APK khỏi mô tả và giao diện phiên bản iOS.
- Căn cứ: Guideline 2.3.10
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.3.10>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-022

**Gửi dữ liệu cá nhân cho AI bên thứ ba cần công bố và xin phép rõ ràng**

Từ bản hướng dẫn tháng 11/2025, app phải nói rõ dữ liệu cá nhân được chia sẻ cho bên thứ ba nào, kể cả AI bên thứ ba, và phải được người dùng cho phép rõ ràng trước khi chia sẻ.

- Cách sửa: Trước lần đầu gửi dữ liệu tới dịch vụ AI, hiện màn hình nêu tên nhà cung cấp, loại dữ liệu gửi đi và nút đồng ý. Cập nhật chính sách quyền riêng tư và nhãn quyền riêng tư cho khớp.
- Căn cứ: Guideline 5.1.2(i)
- Nguồn: <https://developer.apple.com/news/?id=ey6d8onl>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-023

**Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn**

App có bài đăng, bình luận, chat hoặc hồ sơ công khai phải có bộ lọc nội dung xấu, nút báo cáo, khả năng chặn người dùng, và thông tin liên hệ.

- Cách sửa: Thêm nút "Báo cáo" và "Chặn" cho từng nội dung và từng người dùng, kèm điều khoản không khoan nhượng với nội dung xấu.
- Căn cứ: Guideline 1.2
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#1.2>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-024

**Cung cấp tài khoản thử và hướng dẫn cho người duyệt**

App cần đăng nhập thì phải kèm tài khoản thử còn hoạt động. Nếu đăng nhập bằng OTP số điện thoại Việt Nam, người duyệt ở nước ngoài không nhận được mã, nên cần số thử với mã cố định hoặc chế độ demo.

- Cách sửa: Điền tài khoản thử vào mục App Review Information, kiểm tra lại ngay trước khi gửi, và mô tả cách tới các tính năng khó tìm.
- Căn cứ: Guideline 2.1
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-025

**Ảnh chụp màn hình và mô tả phải đúng với app thật**

Ảnh chụp phải là giao diện thật của app đang dùng, không phải chỉ màn hình chào hay ảnh quảng cáo. Từ bản hướng dẫn tháng 10/2026, hình ảnh hiển thị ở kết quả tìm kiếm không được chứa giá khuyến mãi (2.3.14).

- Cách sửa: Chụp lại ảnh từ bản build gửi duyệt, đủ kích cỡ cho các thiết bị đã khai báo hỗ trợ, bỏ thông tin giá và khuyến mãi khỏi hình.
- Căn cứ: Guideline 2.3.3, 2.3.14
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.3>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### APL-026

**Trả lời đủ bộ câu hỏi xếp hạng độ tuổi mới**

Apple đã chuyển sang hệ thống xếp hạng 4+, 9+, 13+, 16+, 18+ và yêu cầu trả lời bộ câu hỏi mới từ 31/01/2026. Từ 16/11/2026 có thêm các mục mô tả nội dung mới, mọi app phải hoàn tất trước 12/01/2027. Xếp hạng độ tuổi riêng cho Việt Nam được cập nhật từ 18/06/2026.

- Cách sửa: Vào App Information trong App Store Connect, trả lời lại toàn bộ bảng câu hỏi xếp hạng độ tuổi, kể cả phần về mạng xã hội và AI.
- Căn cứ: Apple Upcoming Requirements: Age Rating Updates
- Nguồn: <https://developer.apple.com/news/upcoming-requirements/>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-027

**Nhãn quyền riêng tư (App Privacy) phải khớp với dữ liệu app thật sự thu thập**

Khai báo trong App Store Connect phải bao gồm cả dữ liệu do SDK bên thứ ba thu thập. Lệnh quét sẽ liệt kê các SDK phát hiện được để bạn đối chiếu.

- Cách sửa: Rà lại từng SDK (phân tích, quảng cáo, báo lỗi), cập nhật mục App Privacy và chính sách quyền riêng tư.
- Căn cứ: Guideline 5.1.1(i), 5.1.2
- Nguồn: <https://developer.apple.com/app-store/app-privacy-details/>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-028

**App chỉ là vỏ bọc trang web**

App chỉ mở một WebView tới trang web có sẵn, không có tính năng riêng của thiết bị, thường bị từ chối vì thiếu chức năng tối thiểu.

- Cách sửa: Thêm tính năng gốc có giá trị (thông báo đẩy, chế độ ngoại tuyến, camera, widget) và giao diện điều hướng gốc.
- Căn cứ: Guideline 4.2
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#4.2>
- Độ tin cậy: Đã đối chiếu trang chính thức

### APL-029

**App tài chính, cho vay, tiền mã hóa phải do pháp nhân có giấy phép đăng**

Dịch vụ thuộc nhóm quản lý chặt (ngân hàng, cho vay, chứng khoán, sàn tiền mã hóa, y tế) phải được gửi từ tài khoản tổ chức của chính pháp nhân cung cấp dịch vụ, không phải tài khoản cá nhân.

- Cách sửa: Dùng tài khoản Apple Developer dạng tổ chức đúng tên pháp nhân có giấy phép, đính kèm giấy phép trong ghi chú gửi người duyệt.
- Căn cứ: Guideline 5.1.1(ix), 3.2.1(viii)
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

## Google Play (22 quy tắc)

| Mã | Mức | Nhóm | Quy tắc | Kiểm |
|---|---|---|---|---|
| [GGL-001](#ggl-001) | Chặn | Kỹ thuật | targetSdkVersion phải từ 36 (Android 16) trở lên | Tự động |
| [GGL-002](#ggl-002) | Chặn | Thanh toán | Play Billing Library phải từ phiên bản 8 trở lên | Tự động |
| [GGL-003](#ggl-003) | Chặn | Kỹ thuật | Thư viện native (.so) chưa hỗ trợ trang nhớ 16 KB | Tự động |
| [GGL-004](#ggl-004) | Chặn | Quyền | Dùng quyền SMS hoặc nhật ký cuộc gọi | Tự động |
| [GGL-005](#ggl-005) | Cảnh báo | Quyền | Dùng quyền truy cập toàn bộ tệp (MANAGE_EXTERNAL_STORAGE) | Tự động |
| [GGL-006](#ggl-006) | Cảnh báo | Quyền | Dùng quyền xem mọi app đã cài (QUERY_ALL_PACKAGES) | Tự động |
| [GGL-007](#ggl-007) | Cảnh báo | Quyền | Dùng quyền vị trí chạy nền (ACCESS_BACKGROUND_LOCATION) | Tự động |
| [GGL-008](#ggl-008) | Cảnh báo | Quyền | Dùng quyền đọc toàn bộ danh bạ (READ_CONTACTS) | Tự động |
| [GGL-009](#ggl-009) | Cảnh báo | Quyền | Dùng quyền đọc toàn bộ ảnh và video (READ_MEDIA_IMAGES, READ_MEDIA_VIDEO) | Tự động |
| [GGL-010](#ggl-010) | Cảnh báo | Quyền | Dùng quyền nhạy cảm cần khai báo riêng | Tự động |
| [GGL-011](#ggl-011) | Chặn | Kỹ thuật | Dịch vụ chạy nền trước (foreground service) thiếu khai báo loại | Tự động |
| [GGL-012](#ggl-012) | Chặn | Kỹ thuật | Manifest bật android:debuggable hoặc bản phát hành ký bằng khóa debug | Tự động |
| [GGL-013](#ggl-013) | Cảnh báo | Kỹ thuật | Cho phép kết nối HTTP không mã hóa (usesCleartextTraffic) | Tự động |
| [GGL-014](#ggl-014) | Chặn | Tài khoản | Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản | Tự động |
| [GGL-015](#ggl-015) | Chặn | Kỹ thuật | Tên gói còn là mặc định (com.example) | Tự động |
| [GGL-016](#ggl-016) | Cảnh báo | Nội dung | Nhắc tới App Store hoặc iOS trong mô tả trên Google Play | Tự động |
| [GGL-017](#ggl-017) | Cảnh báo | Thanh toán | Có cổng thanh toán ngoài nhưng không thấy Google Play Billing | Tự động |
| [GGL-018](#ggl-018) | Cảnh báo | Nội dung | Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn | Tự động |
| [GGL-019](#ggl-019) | Tự xác nhận | Quyền riêng tư | Biểu mẫu Data safety phải khớp với dữ liệu app và SDK thu thập | Thủ công |
| [GGL-020](#ggl-020) | Tự xác nhận | Tài khoản nhà phát triển | Tài khoản cá nhân mới phải chạy thử nghiệm kín trước khi phát hành | Thủ công |
| [GGL-021](#ggl-021) | Tự xác nhận | Tài khoản nhà phát triển | Hoàn tất xác minh nhà phát triển và đăng ký app | Thủ công |
| [GGL-022](#ggl-022) | Cảnh báo | Tài chính | App cho vay cá nhân phải công bố điều kiện vay và có giấy phép | Tự động |

### GGL-001

**targetSdkVersion phải từ 36 (Android 16) trở lên**

Từ 31/08/2026, app mới và bản cập nhật cho điện thoại, máy tính bảng phải nhắm tới Android 16 (API 36). Hạn gia hạn tới 01/11/2026 cũng đã qua. Wear OS và Android Automotive yêu cầu API 35; Android TV và Android XR yêu cầu API 34.

- Cách sửa: Đặt targetSdk = 36 và compileSdk = 36 trong build.gradle, kiểm thử các thay đổi hành vi của Android 16. Với Flutter, React Native, Expo: nâng phiên bản framework có mặc định API 36.
- Căn cứ: Target API level requirements for Google Play apps
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/11926878>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-002

**Play Billing Library phải từ phiên bản 8 trở lên**

Từ 31/08/2026, app mới và bản cập nhật phải dùng Play Billing Library 8 trở lên. Phiên bản 8 sẽ hết hạn ngày 31/08/2027.

- Cách sửa: Nâng com.android.billingclient:billing lên 8.x hoặc 9.x. Nếu dùng thư viện bọc (react-native-iap, in_app_purchase, RevenueCat), nâng lên bản có kèm PBL 8 trở lên.
- Căn cứ: Play Billing Library version deprecation
- Nguồn: <https://developer.android.com/google/play/billing/deprecation-faq>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-003

**Thư viện native (.so) chưa hỗ trợ trang nhớ 16 KB**

App nhắm tới Android 15 trở lên có thư viện native 64-bit phải hỗ trợ kích thước trang nhớ 16 KB. Tệp .so có đoạn LOAD căn lề nhỏ hơn 16384 byte sẽ bị Play Console từ chối.

- Cách sửa: Build lại bằng NDK r28 trở lên (hoặc thêm cờ -Wl,-z,max-page-size=16384), dùng AGP 8.5.1 trở lên, và cập nhật các SDK có kèm .so dựng sẵn.
- Căn cứ: Support 16 KB page sizes
- Nguồn: <https://developer.android.com/guide/practices/page-sizes>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-004

**Dùng quyền SMS hoặc nhật ký cuộc gọi**

Các quyền READ_SMS, SEND_SMS, RECEIVE_SMS, READ_CALL_LOG, WRITE_CALL_LOG, PROCESS_OUTGOING_CALLS chỉ dành cho app là trình nhắn tin, gọi điện hoặc trợ lý mặc định, và phải nộp biểu mẫu khai báo quyền. Từ 27/01/2027, xác minh tài khoản qua cuộc gọi không còn là lý do hợp lệ cho READ_CALL_LOG.

- Cách sửa: Để đọc mã OTP, dùng SMS Retriever API hoặc SMS User Consent API vì không cần quyền. Xóa các quyền này khỏi manifest, kể cả quyền do thư viện bên thứ ba tự thêm (dùng tools:node="remove").
- Căn cứ: SMS and Call Log Permissions policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/10208820>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-005

**Dùng quyền truy cập toàn bộ tệp (MANAGE_EXTERNAL_STORAGE)**

Chỉ app quản lý tệp, sao lưu, diệt virus mới được duyệt quyền này, và phải nộp biểu mẫu khai báo.

- Cách sửa: Dùng Storage Access Framework hoặc MediaStore. Xóa quyền nếu không thuộc nhóm được phép.
- Căn cứ: All files access permission policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/10467955>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-006

**Dùng quyền xem mọi app đã cài (QUERY_ALL_PACKAGES)**

Quyền này chỉ dành cho app mà chức năng cốt lõi cần biết toàn bộ app đã cài (trình khởi chạy, diệt virus, quản lý thiết bị).

- Cách sửa: Khai báo các gói cần hỏi trong thẻ <queries> thay cho quyền này.
- Căn cứ: Package visibility policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/10158779>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-007

**Dùng quyền vị trí chạy nền (ACCESS_BACKGROUND_LOCATION)**

Phải có tính năng cốt lõi cần vị trí khi app không mở, có màn hình giải thích nổi bật trước khi xin quyền, nộp biểu mẫu khai báo kèm video minh họa.

- Cách sửa: Nếu chỉ cần vị trí khi đang dùng app, xóa quyền này. Nếu thật sự cần, chuẩn bị video và màn hình công bố nổi bật.
- Căn cứ: Location permissions policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9799150>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-008

**Dùng quyền đọc toàn bộ danh bạ (READ_CONTACTS)**

Chính sách Contacts Permissions có hiệu lực từ 28/10/2026: app chỉ cần chọn vài liên hệ để chia sẻ hoặc mời bạn phải dùng Android Contact Picker; READ_CONTACTS chỉ dành cho app không thể hoạt động nếu thiếu, và phải nộp khai báo trong Play Console.

- Cách sửa: Chuyển sang Contact Picker hoặc Sharesheet và xóa READ_CONTACTS. Nếu app thật sự cần toàn bộ danh bạ, nộp Play Developer Declaration.
- Căn cứ: Contacts Permissions policy (hiệu lực 28/10/2026)
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/16909972>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-009

**Dùng quyền đọc toàn bộ ảnh và video (READ_MEDIA_IMAGES, READ_MEDIA_VIDEO)**

Chỉ app có chức năng cốt lõi là quản lý hoặc chỉnh sửa ảnh, video mới được giữ quyền này. App chỉ thỉnh thoảng cần chọn ảnh phải dùng trình chọn ảnh của hệ thống.

- Cách sửa: Dùng Android Photo Picker và xóa các quyền READ_MEDIA_*. Kiểm tra cả quyền do thư viện chọn ảnh tự thêm vào manifest.
- Căn cứ: Photo and Video Permissions policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/14115180>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-010

**Dùng quyền nhạy cảm cần khai báo riêng**

Các quyền REQUEST_INSTALL_PACKAGES, USE_EXACT_ALARM, USE_FULL_SCREEN_INTENT, SYSTEM_ALERT_WINDOW, BIND_ACCESSIBILITY_SERVICE, BIND_VPN_SERVICE đều có điều kiện sử dụng riêng và thường phải khai báo trong Play Console.

- Cách sửa: Chỉ giữ quyền nếu là chức năng cốt lõi. Với báo thức chính xác, dùng SCHEDULE_EXACT_ALARM có xin phép người dùng thay cho USE_EXACT_ALARM, trừ app đồng hồ hoặc lịch.
- Căn cứ: Permissions and APIs that Access Sensitive Information
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/16909972>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-011

**Dịch vụ chạy nền trước (foreground service) thiếu khai báo loại**

App nhắm tới Android 14 trở lên phải ghi android:foregroundServiceType cho từng dịch vụ, xin quyền FOREGROUND_SERVICE_<LOẠI> tương ứng, và khai báo mục đích trong Play Console. Geofencing không còn là trường hợp được duyệt cho foreground service.

- Cách sửa: Thêm foregroundServiceType cho từng thẻ <service> và quyền tương ứng. Việc ngắn nên chuyển sang WorkManager.
- Căn cứ: Foreground service types; Play Console FGS declaration
- Nguồn: <https://developer.android.com/develop/background-work/services/fgs/service-types>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-012

**Manifest bật android:debuggable hoặc bản phát hành ký bằng khóa debug**

Play Console từ chối bản build có debuggable=true hoặc ký bằng chứng chỉ debug. Mẫu dự án React Native mặc định cho bản release dùng khóa debug.

- Cách sửa: Xóa android:debuggable khỏi manifest; tạo signingConfig riêng cho release và bật Play App Signing.
- Căn cứ: Play Console: yêu cầu ký và tải lên
- Nguồn: <https://developer.android.com/studio/publish/app-signing>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-013

**Cho phép kết nối HTTP không mã hóa (usesCleartextTraffic)**

Truyền dữ liệu người dùng qua HTTP vi phạm yêu cầu xử lý dữ liệu an toàn và dễ bị cảnh báo bảo mật trước khi phát hành.

- Cách sửa: Đặt usesCleartextTraffic=false, chuyển máy chủ sang HTTPS, nếu cần ngoại lệ thì khai báo theo từng tên miền trong network_security_config.
- Căn cứ: User Data policy: xử lý dữ liệu an toàn
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/10144311>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-014

**Cho tạo tài khoản nhưng không thấy chức năng xóa tài khoản**

App cho tạo tài khoản phải có đường dẫn xóa tài khoản trong app, và một liên kết web để yêu cầu xóa tài khoản và dữ liệu mà không cần cài lại app. Liên kết này phải điền vào biểu mẫu Data safety.

- Cách sửa: Thêm mục "Xóa tài khoản" trong app, dựng một trang web yêu cầu xóa, điền URL vào Play Console.
- Căn cứ: User Data policy: Account deletion requirement
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/13327111>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-015

**Tên gói còn là mặc định (com.example)**

Play Console không nhận applicationId bắt đầu bằng com.example, và tên gói không đổi được sau khi phát hành.

- Cách sửa: Đổi applicationId sang tên miền đảo ngược của bạn trước lần tải lên đầu tiên.
- Căn cứ: Play Console: yêu cầu về tên gói
- Nguồn: <https://developer.android.com/build/configure-app-module>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-016

**Nhắc tới App Store hoặc iOS trong mô tả trên Google Play**

Chính sách Metadata không cho nhắc tới nền tảng khác, từ khóa nhồi nhét, lời chứng thực hay xếp hạng trong tiêu đề và mô tả.

- Cách sửa: Xóa các cụm nhắc App Store, iPhone, iOS cùng các từ như "số 1", "miễn phí", "tốt nhất" khỏi tiêu đề và mô tả ngắn.
- Căn cứ: Metadata policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9898842>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-017

**Có cổng thanh toán ngoài nhưng không thấy Google Play Billing**

Nội dung số và gói thuê bao trong app phát hành trên Play phải dùng hệ thống thanh toán của Google Play, trừ các chương trình thanh toán thay thế mà Google cho phép theo từng quốc gia. Hàng hóa vật lý và dịch vụ ngoài đời thì không cần.

- Cách sửa: Xác định app bán gì. Nếu là nội dung số, tích hợp Play Billing. Nếu là hàng vật lý, bỏ qua quy tắc này kèm lý do.
- Căn cứ: Payments policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9858738>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-018

**Có nội dung do người dùng tạo nhưng không thấy báo cáo và chặn**

App có nội dung do người dùng tạo phải có điều khoản sử dụng, hệ thống báo cáo và chặn trong app, và kiểm duyệt. Chat ẩn danh và chat ngẫu nhiên chịu thêm chính sách an toàn trẻ em từ 26/08/2026.

- Cách sửa: Thêm nút báo cáo và chặn, công bố tiêu chuẩn an toàn trẻ em nếu là app mạng xã hội hoặc hẹn hò.
- Căn cứ: User Generated Content policy; Child Safety Standards policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9876937>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-019

**Biểu mẫu Data safety phải khớp với dữ liệu app và SDK thu thập**

Khai báo sai hoặc thiếu trong Data safety là lý do gỡ app phổ biến. Phải tính cả dữ liệu do SDK bên thứ ba gửi đi. Lệnh quét sẽ liệt kê SDK phát hiện được.

- Cách sửa: Rà từng SDK bằng Google Play SDK Index, cập nhật biểu mẫu Data safety và chính sách quyền riêng tư.
- Căn cứ: User Data policy: Data safety section
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/10787469>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-020

**Tài khoản cá nhân mới phải chạy thử nghiệm kín trước khi phát hành**

Tài khoản cá nhân tạo sau 13/11/2023 phải có thử nghiệm kín với ít nhất 12 người tham gia liên tục trong 14 ngày rồi mới được xin quyền phát hành chính thức.

- Cách sửa: Mời đủ 12 người thử qua Google Groups hoặc danh sách email, giữ họ tham gia đủ 14 ngày liên tục, sau đó nộp đơn xin quyền production.
- Căn cứ: App testing requirements for new personal developer accounts
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/14151465>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-021

**Hoàn tất xác minh nhà phát triển và đăng ký app**

Xác minh nhà phát triển Android có hiệu lực từ 30/09/2026 tại Brazil, Indonesia, Singapore và Thái Lan, và sẽ mở rộng dần. App chưa được nhà phát triển đã xác minh đăng ký có thể không cài được trên thiết bị Android được chứng nhận.

- Cách sửa: Kiểm tra trang chủ Play Console, hoàn tất xác minh danh tính và đăng ký các app còn sót.
- Căn cứ: Android developer verification
- Nguồn: <https://developer.android.com/distribute/play-policies>
- Độ tin cậy: Đã đối chiếu trang chính thức

### GGL-022

**App cho vay cá nhân phải công bố điều kiện vay và có giấy phép**

App cho vay phải công bố thời hạn trả tối thiểu và tối đa, lãi suất năm tối đa, ví dụ tổng chi phí khoản vay, không được truy cập ảnh và danh bạ, và phải nộp giấy phép theo từng quốc gia.

- Cách sửa: Điền khai báo Financial features trong Play Console, công bố điều kiện vay trong mô tả, gỡ các quyền nhạy cảm.
- Căn cứ: Financial Services policy: Personal loans
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9876821>
- Độ tin cậy: Đã đối chiếu trang chính thức

## Chung cho cả hai kho (8 quy tắc)

| Mã | Mức | Nhóm | Quy tắc | Kiểm |
|---|---|---|---|---|
| [CHG-001](#chg-001) | Cảnh báo | Hoàn thiện | Còn nội dung giữ chỗ hoặc dữ liệu thử | Tự động |
| [CHG-002](#chg-002) | Cảnh báo | Hoàn thiện | Mã nguồn còn trỏ tới máy chủ thử hoặc máy cục bộ | Tự động |
| [CHG-003](#chg-003) | Cảnh báo | Quyền riêng tư | Không thấy liên kết chính sách quyền riêng tư | Tự động |
| [CHG-004](#chg-004) | Chặn | Bảo mật | Khóa bí mật nằm trong mã nguồn | Tự động |
| [CHG-005](#chg-005) | Tự xác nhận | Quyền riêng tư | Không ép người dùng cấp quyền để dùng app | Thủ công |
| [CHG-006](#chg-006) | Tự xác nhận | Trẻ em | App cho trẻ em không được có quảng cáo theo hành vi hay SDK phân tích không được chứng nhận | Thủ công |
| [CHG-007](#chg-007) | Tự xác nhận | Nội dung | Không dùng thương hiệu, hình ảnh, nhạc của người khác khi chưa được phép | Thủ công |
| [CHG-008](#chg-008) | Tự xác nhận | Game | Công bố tỉ lệ rơi vật phẩm của hộp quà ngẫu nhiên | Thủ công |

### CHG-001

**Còn nội dung giữ chỗ hoặc dữ liệu thử**

Văn bản Lorem ipsum, nút chưa làm xong, dòng "Coming soon" hay dữ liệu thử khiến app bị xem là chưa hoàn thiện.

- Cách sửa: Xóa hoặc thay toàn bộ nội dung giữ chỗ, ẩn các tính năng chưa xong.
- Căn cứ: Apple Guideline 2.1; Google Play Minimum Functionality
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-002

**Mã nguồn còn trỏ tới máy chủ thử hoặc máy cục bộ**

Bản gửi duyệt gọi tới localhost, 10.0.2.2 hoặc máy chủ staging sẽ không chạy được trên máy người duyệt và bị từ chối vì lỗi.

- Cách sửa: Tách cấu hình theo môi trường và bảo đảm bản release dùng máy chủ chính thức.
- Căn cứ: Apple Guideline 2.1; Google Play Broken Functionality
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#2.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-003

**Không thấy liên kết chính sách quyền riêng tư**

Cả hai kho đều bắt buộc có chính sách quyền riêng tư: một URL công khai điền trên trang quản trị và một liên kết dễ tìm trong app.

- Cách sửa: Đăng chính sách quyền riêng tư lên một URL công khai (không phải PDF), thêm liên kết trong màn hình cài đặt và màn hình đăng ký.
- Căn cứ: Apple Guideline 5.1.1(i); Google Play User Data policy
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-004

**Khóa bí mật nằm trong mã nguồn**

Khóa API bí mật, khóa riêng hay mật khẩu nằm trong app có thể bị trích ra từ bản phát hành. Google Play gửi cảnh báo bảo mật cho trường hợp này, và kẻ xấu có thể lạm dụng dịch vụ bằng danh nghĩa của bạn.

- Cách sửa: Thu hồi khóa đã lộ, chuyển lời gọi cần khóa bí mật về máy chủ của bạn, và chỉ giữ khóa công khai có giới hạn phạm vi trong app.
- Căn cứ: Google Play: cảnh báo lộ khóa API trong app; Apple Guideline 1.6
- Nguồn: <https://support.google.com/faqs/answer/9287711>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### CHG-005

**Không ép người dùng cấp quyền để dùng app**

App không được bắt bật thông báo, vị trí hay theo dõi mới cho dùng tính năng không liên quan, và phải có phương án thay thế khi người dùng từ chối.

- Cách sửa: Xin quyền đúng lúc cần, giải thích trước bằng màn hình của app, và cho dùng tiếp khi bị từ chối.
- Căn cứ: Apple Guideline 5.1.1(iv), 5.1.2(i); Google Play Permissions policy
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#5.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-006

**App cho trẻ em không được có quảng cáo theo hành vi hay SDK phân tích không được chứng nhận**

App thuộc danh mục Kids (Apple) hoặc chương trình Families (Google) không được gửi dữ liệu định danh cho bên thứ ba, phải dùng SDK quảng cáo đã được chứng nhận, và phải có cổng xác nhận phụ huynh cho liên kết ra ngoài và giao dịch mua.

- Cách sửa: Gỡ SDK quảng cáo và phân tích không đạt chuẩn, thêm cổng phụ huynh, khai báo đúng nhóm tuổi mục tiêu.
- Căn cứ: Apple Guideline 1.3, 5.1.4; Google Play Families Policy
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9893335>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-007

**Không dùng thương hiệu, hình ảnh, nhạc của người khác khi chưa được phép**

Tên app, biểu tượng, ảnh chụp màn hình và nội dung trong app không được dùng thương hiệu hay tài sản có bản quyền của bên khác. Từ bản hướng dẫn tháng 11/2025, Apple cấm rõ việc dùng tên và biểu tượng của nhà phát triển khác (4.1).

- Cách sửa: Rà lại tên, biểu tượng, phông chữ, nhạc, hình ảnh; chuẩn bị giấy cấp phép nếu có dùng tài sản của bên thứ ba.
- Căn cứ: Apple Guideline 4.1, 5.2; Google Play Intellectual Property, Impersonation
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#4.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

### CHG-008

**Công bố tỉ lệ rơi vật phẩm của hộp quà ngẫu nhiên**

Game bán hộp quà ngẫu nhiên (loot box, gacha) phải công bố tỉ lệ nhận từng loại vật phẩm trước khi người chơi mua.

- Cách sửa: Thêm màn hình hiển thị tỉ lệ ngay tại nơi mua.
- Căn cứ: Apple Guideline 3.1.1; Google Play Payments policy
- Nguồn: <https://developer.apple.com/app-store/review/guidelines/#3.1.1>
- Độ tin cậy: Đã đối chiếu trang chính thức

## Quy định tại Việt Nam (16 quy tắc)

| Mã | Mức | Nhóm | Quy tắc | Kiểm |
|---|---|---|---|---|
| [VN-001](#vn-001) | Chặn | Game | Game phát hành tại Việt Nam phải có giấy phép hoặc giấy chứng nhận | Tự động |
| [VN-002](#vn-002) | Tự xác nhận | Game | Game phải xác thực người chơi bằng số điện thoại và giới hạn giờ chơi của người dưới 18 tuổi | Thủ công |
| [VN-003](#vn-003) | Chặn | Game | Game mô phỏng sòng bạc, đánh bài, cá cược không được cấp phép tại Việt Nam | Tự động |
| [VN-004](#vn-004) | Cảnh báo | Dữ liệu cá nhân | Thu thập dữ liệu cá nhân phải có sự đồng ý rõ ràng, tự nguyện của người dùng | Tự động |
| [VN-005](#vn-005) | Cảnh báo | Dữ liệu cá nhân | App cho người dùng Việt Nam nên có giao diện và chính sách bằng tiếng Việt | Tự động |
| [VN-006](#vn-006) | Cảnh báo | Dữ liệu cá nhân | Xử lý dữ liệu cá nhân nhạy cảm phải thông báo rõ cho người dùng | Tự động |
| [VN-007](#vn-007) | Tự xác nhận | Dữ liệu cá nhân | Xử lý dữ liệu của trẻ em cần sự đồng ý của người đại diện, và của cả trẻ từ đủ 7 tuổi | Thủ công |
| [VN-008](#vn-008) | Cảnh báo | Dữ liệu cá nhân | Chuyển dữ liệu cá nhân ra nước ngoài phải lập hồ sơ đánh giá tác động | Tự động |
| [VN-009](#vn-009) | Tự xác nhận | Dữ liệu cá nhân | Có quy trình thông báo khi lộ dữ liệu và xử lý yêu cầu của người dùng | Thủ công |
| [VN-010](#vn-010) | Cảnh báo | Mạng xã hội | Tính năng mạng xã hội phải xác thực người dùng và gỡ nội dung vi phạm đúng hạn | Tự động |
| [VN-011](#vn-011) | Cảnh báo | Thương mại điện tử | App bán hàng hoặc sàn giao dịch phải làm thủ tục với Bộ Công Thương và công khai thông tin | Tự động |
| [VN-012](#vn-012) | Cảnh báo | Trí tuệ nhân tạo | Tính năng AI phải báo cho người dùng biết và gắn nhãn nội dung do AI tạo | Tự động |
| [VN-013](#vn-013) | Cảnh báo | Nội dung | Bản đồ phải thể hiện đúng chủ quyền Việt Nam | Tự động |
| [VN-014](#vn-014) | Tự xác nhận | An ninh mạng | Kiểm tra nghĩa vụ lưu trữ dữ liệu tại Việt Nam | Thủ công |
| [VN-015](#vn-015) | Cảnh báo | Tài chính | Dịch vụ ví điện tử, thanh toán, cho vay cần giấy phép của Ngân hàng Nhà nước | Tự động |
| [VN-016](#vn-016) | Tự xác nhận | Hoàn thiện | Kiểm tra xếp hạng độ tuổi và trang sản phẩm cho thị trường Việt Nam | Thủ công |

### VN-001

**Game phát hành tại Việt Nam phải có giấy phép hoặc giấy chứng nhận**

Theo Nghị định 147/2024/NĐ-CP (hiệu lực 25/12/2024), game G1 cần giấy phép cung cấp dịch vụ và quyết định phát hành cho từng game; game G2, G3, G4 cần giấy chứng nhận cung cấp dịch vụ và giấy xác nhận phát hành. Kho ứng dụng phải yêu cầu nhà phát hành xuất trình giấy phép và gỡ game không phép khi cơ quan chức năng yêu cầu. Apple yêu cầu điền số giấy phép và đường dẫn liên quan vào phần mô tả của bản địa hóa hiển thị tại Việt Nam.

- Cách sửa: Xin giấy phép hoặc giấy chứng nhận qua cơ quan quản lý (thông tin tại game.gov.vn), rồi điền số giấy phép và URL vào mô tả cho thị trường Việt Nam trong App Store Connect. Nếu chưa có giấy phép, bỏ Việt Nam khỏi danh sách quốc gia phát hành.
- Căn cứ: Nghị định 147/2024/NĐ-CP; thông báo của Apple về phát hành game tại Việt Nam
- Nguồn: <https://developer.apple.com/news/?id=06h4gf33>
- Độ tin cậy: Đã đối chiếu trang chính thức

### VN-002

**Game phải xác thực người chơi bằng số điện thoại và giới hạn giờ chơi của người dưới 18 tuổi**

Nghị định 147/2024/NĐ-CP yêu cầu xác thực tài khoản người chơi bằng số điện thoại di động tại Việt Nam; người dưới 16 tuổi do cha mẹ hoặc người giám hộ đăng ký; người dưới 18 tuổi chơi không quá 60 phút mỗi ngày cho một game và không quá 180 phút mỗi ngày cho tất cả game của cùng doanh nghiệp. Đang có dự thảo sửa đổi siết thêm với người dưới 16 tuổi.

- Cách sửa: Tích hợp xác thực OTP số điện thoại Việt Nam, hệ thống đếm giờ chơi theo tài khoản, và hiển thị phân loại độ tuổi của game.
- Căn cứ: Nghị định 147/2024/NĐ-CP; Nghị định 174/2026/NĐ-CP (xử phạt)
- Nguồn: <https://luatvietnam.vn/bai-viet-lien-quan/147-2024-nd-cp-372523.html>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-003

**Game mô phỏng sòng bạc, đánh bài, cá cược không được cấp phép tại Việt Nam**

Việt Nam không cấp phép game mô phỏng trò chơi có thưởng trong casino và game dùng hình ảnh lá bài. Cá cược và đánh bạc trực tuyến bị cấm. Apple và Google đã gỡ hàng trăm game loại này theo yêu cầu của cơ quan chức năng.

- Cách sửa: Không phát hành loại game này tại Việt Nam: bỏ Việt Nam khỏi danh sách quốc gia, hoặc bỏ hẳn cơ chế đánh bạc khỏi game.
- Căn cứ: Nghị định 147/2024/NĐ-CP; Apple Guideline 5.3; Google Play Real-Money Gambling
- Nguồn: <https://vietnamnet.vn/en/vietnam-tightens-online-gaming-rules-bans-casino-style-and-card-based-games-2346909.html>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-004

**Thu thập dữ liệu cá nhân phải có sự đồng ý rõ ràng, tự nguyện của người dùng**

Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (hiệu lực 01/01/2026) và Nghị định 356/2025/NĐ-CP yêu cầu người dùng được biết về việc xử lý dữ liệu, được đồng ý hoặc không đồng ý, rút lại sự đồng ý, xem, sửa và yêu cầu xóa dữ liệu. Im lặng hoặc ô đánh dấu sẵn không được coi là đồng ý. Nghị định 330/2026/NĐ-CP (hiệu lực 19/08/2026) quy định mức phạt, có thể tới 3 tỷ đồng với một số vi phạm.

- Cách sửa: Hiện màn hình đồng ý bằng tiếng Việt trước khi SDK phân tích hoặc quảng cáo bắt đầu thu thập; nêu rõ mục đích, loại dữ liệu, bên nhận; cho từ chối từng mục đích; có nơi rút lại sự đồng ý trong phần cài đặt.
- Căn cứ: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; Nghị định 356/2025/NĐ-CP; Nghị định 330/2026/NĐ-CP
- Nguồn: <https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-005

**App cho người dùng Việt Nam nên có giao diện và chính sách bằng tiếng Việt**

Sự đồng ý chỉ có giá trị khi người dùng hiểu được nội dung thông báo. App nhắm tới người dùng Việt Nam mà không có bản địa hóa tiếng Việt khó chứng minh điều này, và cũng bất lợi khi làm thủ tục với cơ quan quản lý.

- Cách sửa: Thêm bản địa hóa tiếng Việt (vi.lproj, values-vi, tệp vi.json hoặc app_vi.arb) cho giao diện, màn hình đồng ý và chính sách quyền riêng tư.
- Căn cứ: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; Luật Bảo vệ quyền lợi người tiêu dùng 2023
- Nguồn: <https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-006

**Xử lý dữ liệu cá nhân nhạy cảm phải thông báo rõ cho người dùng**

Vị trí, sinh trắc học, tình trạng sức khỏe, thông tin tài chính, quan điểm chính trị và tôn giáo thuộc nhóm dữ liệu cá nhân nhạy cảm theo Nghị định 356/2025/NĐ-CP. Khi xử lý phải cho người dùng biết đây là dữ liệu nhạy cảm và áp dụng biện pháp bảo vệ cao hơn.

- Cách sửa: Ghi rõ trong màn hình đồng ý rằng dữ liệu thuộc loại nhạy cảm, mã hóa khi lưu và khi truyền, giới hạn người truy cập, và chỉ định bộ phận hoặc nhân sự bảo vệ dữ liệu nếu thuộc diện phải có.
- Căn cứ: Nghị định 356/2025/NĐ-CP
- Nguồn: <https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-007

**Xử lý dữ liệu của trẻ em cần sự đồng ý của người đại diện, và của cả trẻ từ đủ 7 tuổi**

Xử lý dữ liệu cá nhân của trẻ em phải có sự đồng ý của người đại diện theo pháp luật; với trẻ từ đủ 7 tuổi trở lên cần sự đồng ý của cả trẻ và người đại diện. Nghị định 330/2026/NĐ-CP có chế tài riêng cho vi phạm này.

- Cách sửa: Thêm bước hỏi tuổi và luồng xin đồng ý của cha mẹ, không thu thập dữ liệu trước khi có đủ sự đồng ý.
- Căn cứ: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; Nghị định 330/2026/NĐ-CP
- Nguồn: <https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-008

**Chuyển dữ liệu cá nhân ra nước ngoài phải lập hồ sơ đánh giá tác động**

App gửi dữ liệu người dùng Việt Nam tới máy chủ hoặc dịch vụ đặt ở nước ngoài (Firebase, AWS, dịch vụ AI, SDK phân tích) là chuyển dữ liệu cá nhân xuyên biên giới. Bên chuyển phải lập hồ sơ đánh giá tác động và gửi cơ quan chuyên trách trong vòng 60 ngày kể từ ngày đầu tiên chuyển dữ liệu, trừ các trường hợp được miễn.

- Cách sửa: Lập danh sách các dịch vụ nước ngoài đang nhận dữ liệu, kiểm tra app có thuộc diện miễn trừ không, lập và nộp hồ sơ đánh giá tác động theo mẫu của Nghị định 356/2025/NĐ-CP.
- Căn cứ: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15; Nghị định 356/2025/NĐ-CP
- Nguồn: <https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-009

**Có quy trình thông báo khi lộ dữ liệu và xử lý yêu cầu của người dùng**

Khi phát hiện vi phạm quy định bảo vệ dữ liệu cá nhân có nguy cơ gây hại, bên kiểm soát phải thông báo cho cơ quan chuyên trách chậm nhất 72 giờ. Doanh nghiệp cũng phải xử lý yêu cầu xem, sửa, xóa, rút lại đồng ý của người dùng trong thời hạn luật định.

- Cách sửa: Viết quy trình ứng phó sự cố, chỉ định người chịu trách nhiệm, tạo kênh tiếp nhận yêu cầu về dữ liệu (email hoặc biểu mẫu trong app) và ghi lại nhật ký xử lý.
- Căn cứ: Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15
- Nguồn: <https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Luat-Bao-ve-du-lieu-ca-nhan-2025-so-91-2025-QH15-625628.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-010

**Tính năng mạng xã hội phải xác thực người dùng và gỡ nội dung vi phạm đúng hạn**

Theo Nghị định 147/2024/NĐ-CP, chỉ tài khoản đã xác thực bằng số điện thoại di động tại Việt Nam (hoặc số định danh cá nhân) mới được đăng bài, bình luận, livestream; nội dung vi phạm phải gỡ trong 24 giờ khi có yêu cầu. Luật An ninh mạng 2025 (hiệu lực 01/07/2026) rút ngắn thời hạn với trường hợp khẩn cấp. Mạng xã hội trong nước có thể phải xin giấy phép hoặc thông báo tùy quy mô. Luật Bảo vệ dữ liệu cá nhân cấm mạng xã hội yêu cầu ảnh, video giấy tờ tùy thân làm yếu tố xác thực tài khoản.

- Cách sửa: Thêm xác thực OTP số điện thoại trước khi cho đăng nội dung, dựng quy trình tiếp nhận và gỡ nội dung theo yêu cầu, kiểm tra nghĩa vụ cấp phép hoặc thông báo với cơ quan quản lý nhà nước về thông tin điện tử.
- Căn cứ: Nghị định 147/2024/NĐ-CP; Luật An ninh mạng 116/2025/QH15; Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15
- Nguồn: <https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-011

**App bán hàng hoặc sàn giao dịch phải làm thủ tục với Bộ Công Thương và công khai thông tin**

Luật Thương mại điện tử số 122/2025/QH15 và Nghị định 248/2026/NĐ-CP có hiệu lực từ 01/07/2026. Chủ quản nền tảng phải công khai thông tin về chủ sở hữu, hàng hóa, giá, điều kiện giao dịch; nền tảng trung gian phải đăng ký, xác thực người bán và gỡ hàng hóa vi phạm trong 24 giờ khi có yêu cầu; nền tảng có livestream bán hàng phải công khai quy chế. App đã được xác nhận thông báo hoặc đăng ký trước 01/07/2026 được tiếp tục hoạt động theo nội dung đã xác nhận.

- Cách sửa: Xác định app thuộc loại nền tảng nào theo luật mới, làm thủ tục tương ứng trên Cổng thông tin quản lý hoạt động thương mại điện tử của Bộ Công Thương, và hiển thị thông tin doanh nghiệp, chính sách đổi trả, giao hàng, thanh toán trong app.
- Căn cứ: Luật Thương mại điện tử 122/2025/QH15; Nghị định 248/2026/NĐ-CP
- Nguồn: <https://thuvienphapluat.vn/van-ban/Thuong-mai/Luat-Thuong-mai-dien-tu-2025-so-122-2025-QH15-662035.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-012

**Tính năng AI phải báo cho người dùng biết và gắn nhãn nội dung do AI tạo**

Luật Trí tuệ nhân tạo số 134/2025/QH15 có hiệu lực từ 01/03/2026, yêu cầu minh bạch khi người dùng tương tác với hệ thống AI và gắn dấu hiệu nhận biết cho nội dung do AI tạo ra (hình ảnh, video, âm thanh), cấm che giấu hoặc dùng AI để lừa dối. Hệ thống AI được phân loại theo mức rủi ro với nghĩa vụ khác nhau.

- Cách sửa: Ghi rõ "Bạn đang trò chuyện với AI" ở chatbot, gắn nhãn "Tạo bởi AI" lên nội dung sinh ra, và xác định mức rủi ro của hệ thống theo luật.
- Căn cứ: Luật Trí tuệ nhân tạo 134/2025/QH15
- Nguồn: <https://thuvienphapluat.vn/van-ban/EN/Cong-nghe-thong-tin/Law-134-2025-QH15-Artificial-Intelligence/689735/tieng-anh.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-013

**Bản đồ phải thể hiện đúng chủ quyền Việt Nam**

Sản phẩm hiển thị bản đồ thiếu quần đảo Hoàng Sa, Trường Sa hoặc có "đường lưỡi bò" vi phạm pháp luật Việt Nam và đã có nhiều sản phẩm bị gỡ, bị phạt. Nhà cung cấp bản đồ quốc tế có thể hiển thị khác nhau tùy vùng.

- Cách sửa: Kiểm tra bản đồ trong app ở mức thu phóng toàn Biển Đông với cấu hình vùng Việt Nam; kiểm tra cả ảnh minh họa, ảnh nền và hình trong game.
- Căn cứ: Luật Đo đạc và bản đồ 2018; Nghị định 147/2024/NĐ-CP (nội dung bị cấm)
- Nguồn: <https://luatvietnam.vn/bai-viet-lien-quan/147-2024-nd-cp-372523.html>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-014

**Kiểm tra nghĩa vụ lưu trữ dữ liệu tại Việt Nam**

Luật An ninh mạng số 116/2025/QH15 (hiệu lực 01/07/2026) yêu cầu doanh nghiệp cung cấp dịch vụ trên mạng viễn thông, Internet và dịch vụ gia tăng có thu thập, xử lý dữ liệu người dùng tại Việt Nam phải lưu trữ dữ liệu đó tại Việt Nam; doanh nghiệp nước ngoài thuộc diện áp dụng phải đặt chi nhánh hoặc văn phòng đại diện. Phạm vi và điều kiện cụ thể do nghị định hướng dẫn quy định.

- Cách sửa: Đối chiếu loại dịch vụ của app với văn bản hướng dẫn; nếu thuộc diện áp dụng, lập kế hoạch lưu bản dữ liệu người dùng Việt Nam tại trung tâm dữ liệu trong nước.
- Căn cứ: Luật An ninh mạng 116/2025/QH15
- Nguồn: <https://thuvienphapluat.vn/van-ban/Cong-nghe-thong-tin/Luat-An-ninh-mang-2025-so-116-2025-QH15-666020.aspx>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-015

**Dịch vụ ví điện tử, thanh toán, cho vay cần giấy phép của Ngân hàng Nhà nước**

Cung ứng dịch vụ trung gian thanh toán, ví điện tử, cho vay tại Việt Nam cần giấy phép hoặc phải hợp tác với tổ chức được cấp phép. App ngân hàng và ví còn chịu yêu cầu kỹ thuật an toàn của Ngân hàng Nhà nước, như chống chạy trên thiết bị đã bị can thiệp và xác thực sinh trắc học cho giao dịch lớn. Cả hai kho ứng dụng đều yêu cầu nộp giấy phép cho app tài chính.

- Cách sửa: Chuẩn bị bản sao giấy phép hoặc hợp đồng với đối tác được cấp phép để nộp cho Apple và Google; rà soát yêu cầu an toàn của Ngân hàng Nhà nước áp dụng cho loại dịch vụ của bạn.
- Căn cứ: Quy định của Ngân hàng Nhà nước về trung gian thanh toán và an toàn dịch vụ trực tuyến; Apple Guideline 5.1.1(ix); Google Play Financial Services
- Nguồn: <https://support.google.com/googleplay/android-developer/answer/9876821>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc

### VN-016

**Kiểm tra xếp hạng độ tuổi và trang sản phẩm cho thị trường Việt Nam**

Apple đã cập nhật xếp hạng độ tuổi riêng cho Việt Nam từ 18/06/2026. Mô tả, ảnh chụp màn hình và tên app trên trang Việt Nam nên có bản tiếng Việt, và không chứa nội dung bị cấm theo pháp luật Việt Nam.

- Cách sửa: Xem lại xếp hạng hiển thị tại Việt Nam trong App Store Connect, thêm bản địa hóa tiếng Việt cho trang sản phẩm trên cả hai kho.
- Căn cứ: Thông báo của Apple về cập nhật xếp hạng độ tuổi tại Việt Nam
- Nguồn: <https://developer.apple.com/news/>
- Độ tin cậy: Cần tự đối chiếu văn bản gốc
