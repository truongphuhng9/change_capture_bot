# Tool Monitor (GUI Auto-Click Version)

Tool này hoạt động bằng cách tự động di chuyển chuột để bấm nút Reload và chụp ảnh màn hình máy tính. Không can thiệp vào code web, không dùng Selenium.

## Cài đặt
1. Cài thư viện:
   ```bash
   pip install -r requirements.txt
   ```
2. Cấu hình Telegram trong file `.env`.

## Cách sử dụng

### Bước 1: Cấu hình toạ độ (Chạy 1 lần đầu)
Bạn cần chỉ cho tool biết nút Reload nằm ở đâu.

1. Mở trang web cần theo dõi lên. Để cửa sổ ở vị trí cố định (đừng di chuyển cửa sổ sau này).
2. Chạy lệnh:
   ```bash
   python calibrate.py
   ```
3. Làm theo hướng dẫn trên màn hình:
   - Di chuột vào nút Reload -> Nhấn Enter.
   - Di chuột vào góc Trái-Trên vùng cần chụp -> Nhấn Enter.
   - Di chuột vào góc Phải-Dưới vùng cần chụp -> Nhấn Enter.

Nó sẽ tạo ra file `config.json`.

### Bước 2: Chạy Tool
```bash
python monitor.py
```

⚠️ **Lưu ý quan trọng**:
- Trong khi tool chạy, **đừng thay đổi vị trí cửa sổ trình duyệt**.
- Mỗi 5 phút tool sẽ chiếm quyền điều khiển chuột khoảng 1 giây để click. Tránh dùng chuột vào lúc đó.
- Tool chụp ảnh màn hình máy tính nên nếu có popup hệ thống che mất web thì nó sẽ báo "Có thay đổi".
