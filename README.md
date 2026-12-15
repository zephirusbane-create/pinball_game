# pinball_game
Cyber Neon Pinball is a lightweight, zero-dependency desktop arcade game built with python. Styled with a high-contrast synthwave neon palette (deep void black, electric cyan flippers, and a glowing magenta ball), it uses sub-stepped vector collision physics to deliver responsive, high-speed flipper action without requiring external game engines.
# ⚡ CYBER NEON BAR // REACTIVE FLASH

```text
╔══════════════════════════════════════════════════════╗
║  SCORE // 00420                        [ NEON MODE ] ║
║  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .  .   ║
║                                                      ║
║                  *  .  *                             ║
║                .   (O)   .   <-- Color-Shifting Ball ║
║                  *  .  *                             ║
║                    \                                 ║
║                     \   (( ◉ ))  <-- Impact Wave     ║
║               [═══════════════]  <-- Gold Neon Bar   ║
║                 ◄───     ───►                        ║
╚══════════════════════════════════════════════════════╝
```

A lightweight, zero-dependency Python desktop arcade game built with `tkinter`. Styled with a high-contrast synthwave neon palette (void black background, vivid violet walls, electric gold horizontal bar, and a color-cycling neon ball), it delivers snappy momentum-based bounces, expanding shockwaves, and reactive neon flashes on every impact.

---

## ✨ Features
* **Zero External Dependencies:** Runs natively using Python's built-in `tkinter`, `math`, and `random` libraries.
* **Reactive Flash & Shockwaves:** Every bounce triggers a white-hot/acid-lime surge on the bar, a border flash, and an expanding circular shockwave at the exact point of contact.
* **Color-Cycling Neon Ball:** Dynamically shifts through 5 neon colors (*Hot Magenta, Electric Cyan, Acid Lime, Cyber Gold, Neon Orange*) on every bar hit.
* **Momentum-Based Physics:** Bar movement velocity and impact offset transfer directly into the ball's launch angle and speed.

---

## 🎮 Controls

| Key | Action |
| :--- | :--- |
| **`◄` / `►` (Left / Right Arrows)** | Slide the neon bar horizontally |
| **`SPACE`** | Trigger manual neon pulse flash (in-game) / Reboot after Game Over |

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd pinball_game
   ```

2. **Run the game (Python 3.x):**
   ```bash
   python neon_bar_flash.py
   ```
   *(Replace `neon_bar_flash.py` with your saved `.py` filename if different.)*

---

## 📦 Optional: Build Standalone Desktop App (`.exe`)
Package the game into a single clickable desktop executable using [PyInstaller](https://pyinstaller.org):
```bash
pip install pyinstaller
pyinstaller --onefile --windowed neon_bar_flash.py
```
