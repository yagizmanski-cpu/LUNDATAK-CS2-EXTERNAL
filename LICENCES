# LUNDATAK CS2 External Overlay

Lightweight, standalone external overlay and utility suite for **Counter-Strike 2 (CS2)** written in Python with zero external pip dependencies (uses standard library `tkinter` and `ctypes`).

## Features

- **Visuals (ESP):** 2D Box, 3D Box, Box Glow, Skeleton ESP, Skeleton Glow, Snaplines (Distance Line), Health Bar, Player Name, Distance Indicator, Team Check.
- **Aimbot & Assistance:** Smooth Aimbot with configurable FOV radius and target bone selection (`Head`, `Neck`, `Chest`), Triggerbot, Bunnyhop.
- **Misc & Customization:** FOV Changer, OBS & Discord Capture Bypass (`SetWindowDisplayAffinity`), Bilingual UI (`TR` / `EN`), Custom `.rs` Offset Loader, JSON Config Save/Load (`lundatak_orange_cfg.json`).

## Requirements

- **OS:** Windows 10 / Windows 11 (64-bit)
- **Game Mode:** Counter-Strike 2 in **Fullscreen Windowed** or **Windowed** mode (Exclusive Fullscreen is not supported by transparent overlays).
- **Runtime:** Python 3.11+ (if running from source) or the standalone `.exe` from the [Releases](../../releases) page.

## Usage

1. Launch **Counter-Strike 2** and set video mode to **Fullscreen Windowed** or **Windowed**.
2. Run the executable (or `python lundatak_orange_v3.py`) **as Administrator**.
3. Press **`INSERT`** to toggle the menu open or closed.
4. *(Optional)* Load updated Rust offsets (`.rs` files such as `offsets.rs` / `client_dll.rs`) via the **Add Offset (.rs)** button inside the menu.

## Building from Source

To compile the standalone executable locally using PyInstaller:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --uac-admin --name "LUNDATAK_CS2" lundatak_orange_v3.py
