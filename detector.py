import time
import statistics
import csv
import os
from datetime import datetime
from pynput import keyboard
from plyer import notification

# Settings
WINDOW_SIZE = 10          # Look at the last 10 keystrokes
MIN_AVG_DELAY = 0.03      # Less than 30ms between keys (~350+ WPM)
MAX_STD_DEV = 0.015       # Very uniform gap (robotic typing)
LOG_FILE = "incidents.csv"
COOLDOWN = 3.0            # Seconds between pop-up notifications so it doesn't spam

key_times = []
last_alert_time = 0

def log_incident(avg_ms, std_ms):
    file_exists = os.path.isfile(LOG_FILE)
    with open(LOG_FILE, mode="a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Timestamp", "Event", "Avg Delay (ms)", "Variation (ms)", "Action"])
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow([timestamp, "Possible BadUSB", f"{avg_ms:.1f}", f"{std_ms:.1f}", "Alert Triggered"])

def on_press(key):
    global last_alert_time
    now = time.perf_counter()
    key_times.append(now)

    if len(key_times) > WINDOW_SIZE:
        key_times.pop(0)

    if len(key_times) == WINDOW_SIZE:
        delays = [key_times[i] - key_times[i - 1] for i in range(1, len(key_times))]
        avg_delay = statistics.mean(delays)
        std_dev = statistics.stdev(delays)

        if avg_delay < MIN_AVG_DELAY and std_dev < MAX_STD_DEV:
            avg_ms = avg_delay * 1000
            std_ms = std_dev * 1000

            print(f"[ALERT] Possible BadUSB detected! Avg delay: {avg_ms:.1f} ms | Variation: {std_ms:.1f} ms")
            log_incident(avg_ms, std_ms)

            # Show Windows pop-up alert (max once every 3 seconds)
            if now - last_alert_time > COOLDOWN:
                notification.notify(
                    title="BadUSB Guard Alert!",
                    message=f"Robotic typing detected ({avg_ms:.1f} ms/key). Check your USB devices!",
                    app_name="BadUSB Guard",
                    timeout=5
                )
                last_alert_time = now

            key_times.clear()

print("BadUSB Detector (with Alerts & Logging) is running... Press Ctrl+C to stop.")
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()