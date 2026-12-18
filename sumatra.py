
import os
import re
import win32gui


SETTINGS_PATH = os.path.join(
    os.environ.get("LOCALAPPDATA", ""),
    "SumatraPDF",
    "SumatraPDF-settings.txt"
)


def get_file_states():
    """Read document paths from SumatraPDF settings."""

    if not os.path.exists(SETTINGS_PATH):
        return []

    entries = []

    try:
        with open(SETTINGS_PATH, "r", encoding="utf-8") as file:
            for line in file:

                match = re.match(
                    r"\s*FilePath\s*=\s*(.*)",
                    line
                )

                if match:
                    entries.append(match.group(1).strip())

    except OSError as e:
        print("SumatraPDF settings error:", e)

    return entries


def get_active_document():
    """Identify the active SumatraPDF document."""

    documents = []

    def callback(hwnd, extra):

        if not win32gui.IsWindowVisible(hwnd):
            return

        window_title = win32gui.GetWindowText(hwnd)

        if not window_title.endswith(" - SumatraPDF"):
            return

        window_title = window_title.removesuffix(
            " - SumatraPDF"
        ).strip()

        # Remove optional bracketed display title.
        match = re.search(
            r"\s+-\s+\[(.*?)\]\s*$",
            window_title
        )

        if match:
            filename = window_title[:match.start()].strip()
        else:
            filename = window_title

        documents.append({
            "hwnd": hwnd,
            "filename": filename
        })

    win32gui.EnumWindows(callback, None)

    if not documents:
        return None

    # Prefer the foreground SumatraPDF window.
    foreground = win32gui.GetForegroundWindow()

    document = next(
        (
            doc for doc in documents
            if doc["hwnd"] == foreground
        ),
        documents[0]
    )

    filename = document["filename"]

    # Match against saved document paths.
    matching_paths = [
        path for path in get_file_states()
        if os.path.basename(path).casefold()
        == filename.casefold()
    ]

    if matching_paths:
        filename = os.path.basename(matching_paths[-1])

    return {
        "filename": os.path.splitext(filename)[0]
    }
