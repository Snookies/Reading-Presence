<p align="center">
  <img src="reading_presence_logo.png" width="200">
</p>

# Reading Presence

**Share what you're reading on Discord.**

Reading Presence is a lightweight Windows system tray application that detects your currently active document in [SumatraPDF](https://www.sumatrapdfreader.org/) and displays it as your Discord Rich Presence status.

Whether you're studying, researching, or enjoying a good book, Reading Presence lets your friends see what you're reading without requiring any manual updates.

![Reading Presence displayed on a Discord profile](images/discord-rich-presence.png)

## Features

- **Automatic Detection** — Detects the active document in SumatraPDF.
- **Discord Rich Presence** — Displays your current reading material on your Discord profile.
- **Automatic Updates** — Updates your status when you switch between documents.
- **System Tray Integration** — Runs quietly in the Windows notification area.
- **Pause & Resume** — Temporarily stop or resume document monitoring.
- **Launch at Startup** — Optionally start Reading Presence automatically when Windows starts.
- **Automatic Cleanup** — Clears your Discord status when you stop reading or close the application.

## Installation

### Option 1: Download the Executable

1. Visit the [Releases](../../releases) page.
2. Download the latest `ReadingPresence.exe`.
3. Place the executable wherever you'd like.
4. Run it.

Reading Presence will appear in your Windows system tray.

No Python installation or additional dependencies are required.

### Option 2: Run from Source

1. Clone or download this repository.
2. Install Python 3.10 or later.
3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python reading_presence.py
   ```

## System Tray Integration

Reading Presence runs in the background and can be controlled from the Windows system tray.

![Reading Presence running in the Windows system tray](images/system-tray.png)

Right-click the Reading Presence icon to access:

- **Pause / Resume** — Toggle document monitoring.
- **Start on System Startup** — Enable or disable automatic startup with Windows.
- **Exit** — Close the application.

The tray tooltip displays the currently detected document, or indicates when the application is idle or paused.

## Built With

- [Python](https://www.python.org/)
- [SumatraPDF](https://www.sumatrapdfreader.org/)
- [pypresence](https://github.com/qwertyquerty/pypresence)
- [pystray](https://github.com/moses-palmer/pystray)
- [Pillow](https://python-pillow.org/)
- [pywin32](https://github.com/mhammond/pywin32)

## License

See [LICENSE](LICENSE) for license information.