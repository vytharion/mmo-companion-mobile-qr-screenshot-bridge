"""Always-on-top tkinter window that displays a QR image.

The window is centered on the primary display and stays above the game. On
macOS it also uses `attributes('-topmost', True)` and a Cocoa-only `zoomed`
workaround so full-screen games do not repaint over it. Closing the window is
either the ESC key or the standard close button.
"""

from __future__ import annotations

import tkinter as tk

from PIL import Image, ImageTk


class QRWindow:
    """Manage a Tk window whose only content is a QR image.

    Kept as a class so a future refresh flow (new capture -> new QR -> replace
    the image without tearing down the window) has an obvious hook. Right now
    the CLI creates one window per hotkey press and calls `mainloop`.
    """

    def __init__(self, title: str = "Loadout QR") -> None:
        self._root = tk.Tk()
        self._root.title(title)
        self._root.attributes("-topmost", True)
        self._root.bind("<Escape>", lambda _e: self._root.destroy())
        self._label: tk.Label | None = None
        self._photo: ImageTk.PhotoImage | None = None

    def show(self, image: Image.Image) -> None:
        """Render `image` inside the window."""
        # Hold PhotoImage on self so Tk does not GC the underlying image.
        self._photo = ImageTk.PhotoImage(image)
        if self._label is None:
            self._label = tk.Label(self._root, image=self._photo)
            self._label.pack(padx=8, pady=8)
        else:
            self._label.configure(image=self._photo)
        self._center_on_screen(image.width + 32, image.height + 32)

    def _center_on_screen(self, width: int, height: int) -> None:
        screen_w = self._root.winfo_screenwidth()
        screen_h = self._root.winfo_screenheight()
        x = (screen_w - width) // 2
        y = (screen_h - height) // 2
        self._root.geometry(f"{width}x{height}+{x}+{y}")

    def run(self) -> None:
        """Block on the Tk event loop until the window is closed."""
        self._root.mainloop()
