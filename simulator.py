import time
import pyautogui

print("Click inside an empty Notepad window right now!")
print("Starting simulated BadUSB attack in 3 seconds...")
time.sleep(3)

payload = "echo This is a harmless simulated BadUSB keystroke injection test."
pyautogui.write(payload, interval=0.01)  # Types 1 key every 10ms
print("Simulation finished.")