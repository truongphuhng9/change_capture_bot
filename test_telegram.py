import os
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID") or os.getenv("TELEGRAM_CHAT_ID")

def test_telegram():
    if not BOT_TOKEN or not CHAT_ID:
        print("❌ LỖI: Chưa có BOT_TOKEN hoặc CHAT_ID trong file .env")
        print("Vui lòng mở file .env và điền thông tin vào.")
        return

    print(f"Testing with Token: {BOT_TOKEN[:5]}...*****")
    print(f"Target Chat ID: {CHAT_ID}")
    
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": "✅ Xin chào! Bot đã hoạt động ngon lành cành đào."}
    
    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            print("\n✅ THÀNH CÔNG! Hãy kiểm tra tin nhắn Telegram của bạn.")
        else:
            print(f"\n❌ THẤT BẠI. Telegram phản hồi: {response.text}")
    except Exception as e:
        print(f"\n❌ LỖI KẾT NỐI: {e}")

if __name__ == "__main__":
    test_telegram()
