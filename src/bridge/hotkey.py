"""Global hotkey listener wired to the ROI capture pipeline.

`pynput` runs a background thread that polls the OS event stream, so the hotkey
fires whether or not the game window has focus — required, since the QR window
takes focus away from the game the moment it opens.
"""

from __future__ import annotations

from collections.abc import Callable
from threading import Event

from pynput import keyboard


def run_hotkey(binding: str, on_press: Callable[[], None], stop_event: Event) -> None:
    """Block until `stop_event` is set, firing `on_press` on every `binding` hit.

    `binding` uses pynput's format: `"<ctrl>+<alt>+q"` or similar. The bracketed
    tokens are modifier keys; unbracketed characters are literal.
    """

    def _fire() -> None:
        on_press()

    with keyboard.GlobalHotKeys({binding: _fire}) as _listener:
        stop_event.wait()
