import pyautogui
import time

# Wait 10 seconds to open WhatsApp Web
print("You have 10 seconds to open WhatsApp Web...")
time.sleep(10)

message = "Hello santhosh! This is automated message using 😄\n"
message += " This message is sent using Python and PyAutoGUI library. Hope you are doing well! Have a great day! 🌟"

for i in range(1):   # Send 5 times
    pyautogui.write(message, interval=0.05)
    pyautogui.press("enter")
    time.sleep(1)

print("Done sending messages!")