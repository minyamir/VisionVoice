import time
import pyautogui


print("Taking screenshot in 3 seconds...")

time.sleep(3)

screenshot = pyautogui.screenshot()

screenshot.save(
    "telegram_screen.png"
)

print(
    "Screenshot saved as telegram_screen.png"
)