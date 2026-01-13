import pyautogui
import time
import json
import os

CONFIG_FILE = "config.json"

def get_mouse_pos_on_enter(prompt):
    print(prompt)
    print("Move your mouse to the target position...")
    input("Press Enter when ready >> ")
    x, y = pyautogui.position()
    print(f"Captured: {x}, {y}")
    return x, y

def main():
    print("=== Config Setup Tool ===")
    print("This tool will help you find the coordinates for the monitor script.")
    print("-------------------------------------------------------------------")
    
    # 1. Reload Button
    print("\n[STEP 1] Setup Reload Button")
    rx, ry = get_mouse_pos_on_enter("Move mouse over the browser's RELOAD button.")
    
    # 2. Screenshot Region
    print("\n[STEP 2] Setup Screenshot Area")
    print("Imagine a box around the content you want to watch.")
    x1, y1 = get_mouse_pos_on_enter("Move mouse to the TOP-LEFT corner of that box.")
    x2, y2 = get_mouse_pos_on_enter("Move mouse to the BOTTOM-RIGHT corner of that box.")
    
    # Calculate width/height
    left = min(x1, x2)
    top = min(y1, y2)
    width = abs(x1 - x2)
    height = abs(y1 - y2)
    
    config = {
        "reload_button": {"x": rx, "y": ry},
        "monitor_region": {"left": left, "top": top, "width": width, "height": height}
    }
    
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)
        
    print(f"\nSaved config to {CONFIG_FILE}!")
    print("You can now run 'python monitor.py'.")

if __name__ == "__main__":
    main()
