
import os
import sys
import threading
import winreg

import pystray
from PIL import Image

from sumatra import get_active_document
from discord_presence import DiscordPresence


APP_NAME = "Reading Presence"
STARTUP_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
STARTUP_VALUE = "ReadingPresence"

stop_event = threading.Event()
paused = threading.Event()


def resource_path(filename):
    """Locate bundled resources or development files."""

    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, filename)


def get_startup_command():
    """Return the command used to launch this application."""

    if getattr(sys, "frozen", False):
        return f'"{sys.executable}"'

    script = os.path.abspath(__file__)
    return f'"{sys.executable}" "{script}"'


def startup_enabled():
    """Check whether Windows startup is enabled."""

    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            STARTUP_KEY,
            0,
            winreg.KEY_READ
        ) as key:

            value, _ = winreg.QueryValueEx(
                key,
                STARTUP_VALUE
            )

            return bool(value)

    except (FileNotFoundError, OSError):
        return False


def toggle_startup(icon, item):
    """Enable or disable automatic Windows startup."""

    try:
        with winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            STARTUP_KEY,
            0,
            winreg.KEY_SET_VALUE
        ) as key:

            if startup_enabled():
                winreg.DeleteValue(key, STARTUP_VALUE)
                print("Windows startup disabled.")

            else:
                winreg.SetValueEx(
                    key,
                    STARTUP_VALUE,
                    0,
                    winreg.REG_SZ,
                    get_startup_command()
                )

                print("Windows startup enabled.")

        icon.update_menu()

    except OSError as e:
        print("Startup configuration error:", e)


def toggle_pause(icon, item):
    """Pause or resume document monitoring."""

    if paused.is_set():
        paused.clear()
        print("Monitoring resumed.")

    else:
        paused.set()
        print("Monitoring paused.")

    update_tooltip(icon)
    icon.update_menu()


def update_tooltip(icon, filename=None):
    """Update the Windows tray tooltip."""

    if paused.is_set():
        icon.title = f"{APP_NAME} - Paused"

    elif filename:
        icon.title = f"{APP_NAME}: {filename}"[:127]

    else:
        icon.title = f"{APP_NAME} - Idle"


def create_menu():
    """Build the system tray menu."""

    return pystray.Menu(
        pystray.MenuItem(
            lambda item: (
                "Resume"
                if paused.is_set()
                else "Pause"
            ),
            toggle_pause
        ),

        pystray.MenuItem(
            "Start on System Startup",
            toggle_startup,
            checked=lambda item: startup_enabled()
        ),

        pystray.Menu.SEPARATOR,

        pystray.MenuItem(
            "Exit",
            exit_application
        )
    )


def exit_application(icon, item):
    """Stop the application."""

    print("Shutting down Reading Presence...")

    stop_event.set()
    icon.stop()


def monitor(icon):
    """Monitor SumatraPDF and update Discord."""

    presence = DiscordPresence()
    last_document = None

    print("Reading Presence started.")

    try:
        while not stop_event.is_set():

            if paused.is_set():

                if last_document is not None:
                    presence.update(None)
                    last_document = None

                update_tooltip(icon)
                stop_event.wait(1)
                continue

            try:
                document = get_active_document()

                if document != last_document:

                    if document:
                        filename = document["filename"]
                        print("Currently reading:", filename)
                    else:
                        filename = None
                        print("No document detected.")

                    last_document = document

                    update_tooltip(icon, filename)

                presence.update(document)

            except Exception as e:
                print("Monitoring error:", e)

            stop_event.wait(5)

    finally:
        presence.close()
        print("Reading Presence stopped.")


def main():

    image = Image.open(
        resource_path("reading_presence.ico")
    ).convert("RGBA")

    icon = pystray.Icon(
        "ReadingPresence",
        image,
        APP_NAME,
        menu=create_menu()
    )

    monitor_thread = threading.Thread(
        target=monitor,
        args=(icon,),
        daemon=True
    )

    monitor_thread.start()

    try:
        icon.run()

    finally:
        stop_event.set()
        monitor_thread.join(timeout=10)


if __name__ == "__main__":
    main()
