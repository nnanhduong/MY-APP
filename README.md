# Ghi Chú Nhanh

Package ID: `com.htmltoapk.ghichunhanh`
Version: `1.0.0` (1)

## Cách xuất ra file .APK

### Cách 1: Tự động trên GitHub Actions (Không cần cài đặt)
1. Đẩy toàn bộ thư mục này lên 1 repository GitHub.
2. Mở tab **Actions** -> chọn **Build Android APK**.
3. Tải file `app-debug.apk` ở phần Artifacts.

### Cách 2: Android Studio / Gradle
Chạy lệnh:
```bash
gradle assembleDebug
```
File APK sẽ nằm tại `app/build/outputs/apk/debug/app-debug.apk`.
