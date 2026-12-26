# BadUSB Guard — Keystroke Injection Detection & Endpoint Defense

A privacy-preserving endpoint defense tool that detects robotic, malicious USB-HID (BadUSB) keystroke injection attacks in real time using keystroke timing dynamics (no keystroke logging).

## Features
- **Real-Time Detection (`detector.py`)** — Monitors inter-keystroke delay and standard deviation using `pynput` to flag scripted, superhuman typing bursts.
- **Safe Attack Simulator (`simulator.py`)** — Simulates a harmless BadUSB payload via `pyautogui` for live testing and demos without specialized hardware.
- **Desktop Alerts & Logging** — Triggers Windows pop-up notifications (`plyer`) and logs events to `incidents.csv`.
- **Live Web Dashboard (`dashboard.py`)** — Auto-refreshing Flask dashboard displaying logged alerts at `http://127.0.0.1:5000`.

## Setup & Usage
```bash
py -m pip install pynput pyautogui plyer flask
