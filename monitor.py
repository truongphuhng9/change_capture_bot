import time
import os
import json
import random
import pyautogui
from PIL import Image, ImageChops
import requests
from dotenv import load_dotenv

# Load env for Telegram keys
load_dotenv()

CONFIG_FILE = "config.json"
# Random Interval Config
MIN_INTERVAL = int(os.getenv("MIN_INTERVAL", 15))
MAX_INTERVAL = int(os.getenv("MAX_INTERVAL", 30))

BOT_TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID") or os.getenv("TELEGRAM_CHAT_ID")

def load_config():
    if not os.path.exists(CONFIG_FILE):
        print(f"Error: {CONFIG_FILE} not found. Please run 'python calibrate.py' first!")
        return None
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)

def send_telegram_alert(image_path):
    if not BOT_TOKEN or not CHAT_ID:
        print("Telegram keys missing in .env")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
    try:
        with open(image_path, 'rb') as f:
            files = {'photo': f}
            data = {'chat_id': CHAT_ID, 'caption': '🔔 Có thay đổi mới!'}
            requests.post(url, files=files, data=data)
            print("Telegram alert sent.")
    except Exception as e:
        print(f"Telegram error: {e}")

def main():
    config = load_config()
    if not config:
        return
        
    reload_x = config["reload_button"]["x"]
    reload_y = config["reload_button"]["y"]
    region = (
        config["monitor_region"]["left"],
        config["monitor_region"]["top"],
        config["monitor_region"]["width"],
        config["monitor_region"]["height"]
    )
    
    print("Monitor started. Press Ctrl+C to stop.")
    print(f"Reload button at: {reload_x}, {reload_y}")
    print(f"Watching region: {region}")
    
    # Create assets dir if not exists
    if not os.path.exists("assets"):
        os.makedirs("assets")

    last_img_path = os.path.join("assets", "last.png")
    curr_img_path = os.path.join("assets", "current.png")
    
    # 1. Take initial baseline
    print("Taking baseline screenshot...")
    pyautogui.screenshot(last_img_path, region=region)
    print("Baseline saved.")
    
    while True:
        try:
            sleep_time = random.uniform(MIN_INTERVAL, MAX_INTERVAL)
            print(f"Waiting {sleep_time:.1f} seconds (Random {MIN_INTERVAL}-{MAX_INTERVAL}s)...")
            time.sleep(sleep_time)
            
            # 2. Click Reload
            print("Clicking Reload...")
            orig_x, orig_y = pyautogui.position()
            
            # Human-like move to reload
            move_duration = random.uniform(0.5, 1.0)
            pyautogui.moveTo(reload_x, reload_y, duration=move_duration, tween=pyautogui.easeOutQuad)
            pyautogui.click()
            
            # Human-like move back
            # Wait a tiny bit before moving back to simulate reaction
            time.sleep(random.uniform(0.1, 0.3)) 
            pyautogui.moveTo(orig_x, orig_y, duration=move_duration, tween=pyautogui.easeOutQuad)
            
            # 3. Wait for load
            print("Waiting for page load (10s)...")
            time.sleep(10) 
            
            # 4. Screenshot
            print("Checking for changes...")
            pyautogui.screenshot(curr_img_path, region=region)
            
            # 5. Compare
            img1 = Image.open(last_img_path).convert("RGB")
            img2 = Image.open(curr_img_path).convert("RGB")
            
            diff = ImageChops.difference(img1, img2)
            if diff.getbbox():
                print(">>> CHANGE DETECTED! <<<")
                send_telegram_alert(curr_img_path)
                
                # Update baseline to current
                # We save current as last, so next loop compares against this new state
                # This prevents spamming if the change persists
                img2.save(last_img_path) 
            else:
                print("No change.")
                # Update baseline anyway to handle minor drifts? 
                # If we don't, subtle pixel shifts might accumulate. 
                # Let's simple overwrite last with current.
                img2.save(last_img_path)
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
