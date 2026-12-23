# 🎛️ Linux Mint Mini Deck

> Web macro deck built with **Flask** to launch desktop apps and system actions on **Linux Mint** from a secondary device—including legacy tablets like **Android 4.4 (KitKat)** over USB (`adb reverse`) or local Wi-Fi.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Server-000000?style=flat-square&logo=flask&logoColor=white)
![OS](https://img.shields.io/badge/OS-Linux%20Mint-86BE43?style=flat-square&logo=linuxmint&logoColor=white)
![Transport](https://img.shields.io/badge/Link-ADB%20Reverse%20%7C%20LAN-B91C1C?style=flat-square)

---

## ✨ Why This Exists

Commercial macro pads and cloud-dependent companion apps are overkill for quick workstation triggers. This project keeps everything **local-first**, zero-subscription, and compatible with older hardware sitting on the desk:

- **Isolated Python setup:** Runs inside a `.venv` (respecting PEP 668 on Linux Mint).
- **Single source of truth:** Centralized `COMMANDS` map so AppImages (including **Gear Lever** entries) and native binaries don't collide.
- **Legacy-friendly client:** Works on desktop/mobile browsers and can be adapted to ES5 (`XMLHttpRequest` / hidden form sink) when old WebViews lack `fetch()`.
- **USB-first workflow:** Uses `adb reverse` for low latency and continuous charging.

---

## 🧩 Current Actions (`app.py`)

| Action ID | Target | Execution Mode | Notes |
| :--- | :--- | :--- | :--- |
| `firealpaca` | `/home/yeico/AppImages/firealpaca.appimage` | AppImage (Gear Lever) | Verified executable path; detached session |
| `kdenlive` | `kdenlive` | System binary | Video editing |
| `reaper` | `reaper` | System binary | Audio / DAW |
| `gimp` | `gimp` | System binary | Raster editing |
| `steam` | `steam` | System binary | Game launcher |
| `mute` | `pactl set-sink-mute @DEFAULT_SINK@ toggle` | PipeWire/PulseAudio | Master audio toggle |

> 🚧 **Work in progress:** Action list, UI grid styling, and per-app profiles are actively evolving.

---

## 🚀 Quick Start (Linux Mint)

### 1. Virtual Environment & Dependencies

```bash
mkdir -p ~/android-deck && cd ~/android-deck
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install flask
