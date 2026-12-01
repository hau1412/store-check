# Ghi chú theo framework

store-check nhận ra framework qua các tệp ở thư mục gốc. Hãy chạy lệnh ở thư mục gốc của app (nơi có `pubspec.yaml`, `package.json` hoặc `ProjectSettings/`).

## Flutter

| Việc | Ở đâu |
|---|---|
| Chuỗi mục đích iOS | `ios/Runner/Info.plist` |
| Privacy manifest | `ios/Runner/PrivacyInfo.xcprivacy` (thêm vào target Runner trong Xcode) |
| Quyền Android | `android/app/src/main/AndroidManifest.xml` |
| targetSdk | `android/app/build.gradle(.kts)`: mặc định là `flutter.targetSdkVersion` |

- Khi `targetSdk = flutter.targetSdkVersion`, giá trị thật do phiên bản Flutter quyết định, nên store-check báo "tự xác nhận". Nâng Flutter lên bản có mặc định API 36, hoặc ghi thẳng `targetSdk = 36`.
- Plugin thường tự thêm quyền Android. `image_picker`, `file_picker`, `permission_handler` là các nguồn hay gặp của `READ_MEDIA_IMAGES`.
- `permission_handler` trên iOS kéo theo mã của mọi quyền trừ khi bạn tắt bằng macro trong `Podfile`. Apple có thể hỏi về quyền bạn không dùng.
- Yêu cầu 16 KB: nâng Flutter và các plugin có mã native; kiểm tra bản AAB bằng APK Analyzer.

## React Native

| Việc | Ở đâu |
|---|---|
| Chuỗi mục đích iOS | `ios/<TênApp>/Info.plist` |
| Privacy manifest | `ios/<TênApp>/PrivacyInfo.xcprivacy` (có sẵn trong mẫu dự án từ 0.74) |
| targetSdk | `android/build.gradle`, khối `ext { targetSdkVersion = ... }` |
| Ký bản release | `android/app/build.gradle`, khối `buildTypes.release` |

- Mẫu dự án mặc định cho bản release ký bằng khóa debug. store-check báo lỗi chặn `GGL-012` cho trường hợp này.
- Lõi React Native liên kết tĩnh vào app và có dùng `UserDefaults`, nên app phải tự có privacy manifest (`APL-009`).
- Thư viện native nằm trong `node_modules` không được quét. Với yêu cầu 16 KB, hãy kiểm tra bản AAB.

## Expo

| Việc | Ở đâu |
|---|---|
| Chuỗi mục đích iOS | `app.json` > `expo.ios.infoPlist`, hoặc tùy chọn của config plugin |
| Privacy manifest | `app.json` > `expo.ios.privacyManifests` |
| Quyền Android | `app.json` > `expo.android.permissions` và `blockedPermissions` |
| targetSdk | plugin `expo-build-properties` |
| Phiên bản Xcode | `eas.json` > `build.<profile>.ios.image` |

- Với dự án không có thư mục `ios/` và `android/`, store-check đọc `app.json`. Nếu bạn dùng `app.config.js` có logic động, hãy chạy `npx expo prebuild` rồi quét lại để có kết quả chính xác hơn.
- Expo SDK dưới 54 mặc định build bằng Xcode cũ hơn 26; nâng SDK hoặc chỉ định image Xcode 26.
- Dùng `android.blockedPermissions` để gỡ quyền do thư viện thêm vào.

## Unity

- store-check nhận ra dự án Unity qua `ProjectSettings/ProjectVersion.txt` và coi đó là game, nên quy tắc `VN-001` (giấy phép game) được bật.
- Các tệp Info.plist và AndroidManifest chỉ xuất hiện sau khi xuất dự án. Hãy quét thư mục dự án Xcode và Gradle đã xuất để kiểm các quy tắc kỹ thuật.
- Yêu cầu 16 KB cần phiên bản Unity có hỗ trợ; kiểm tra ghi chú phát hành của Unity và của từng plugin native.
- SDK quảng cáo (Unity Ads, AppLovin, ironSource) kéo theo yêu cầu App Tracking Transparency trên iOS và khai báo Data safety trên Android.

## iOS gốc

- Dự án Xcode mới có thể không có tệp `Info.plist` riêng mà dùng các khóa `INFOPLIST_KEY_*` trong cấu hình build. Khi đó store-check báo "tự xác nhận" cho các quy tắc về chuỗi mục đích.
- Chuỗi mục đích nên có bản tiếng Việt trong `vi.lproj/InfoPlist.strings`.

## Android gốc

- Dự án nhiều module: store-check lấy `targetSdk` của module `app` trước.
- Version catalog (`gradle/libs.versions.toml`) được đọc cho phiên bản Play Billing.
