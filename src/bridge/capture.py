"""Screenshot a fixed region of interest that contains the loadout panel.

This module is deliberately dumb — it captures pixels and returns them. Any
game-specific OCR / template matching goes on top of this file; the goal is to
keep the capture path a single readable function so a per-game fork only
touches the ROI coordinates.
"""

from __future__ import annotations

from dataclasses import dataclass

import mss
from PIL import Image


@dataclass(frozen=True)
class ROI:
    """Rectangular region of interest in absolute screen coordinates."""

    left: int
    top: int
    width: int
    height: int

    def as_mss_dict(self) -> dict[str, int]:
        return {"left": self.left, "top": self.top, "width": self.width, "height": self.height}


def capture_roi(roi: ROI) -> Image.Image:
    """Return a PIL image of the pixels inside `roi` on the primary monitor.

    Uses `mss` which is 3-4x faster than `pyautogui.screenshot` on macOS
    because it goes through Quartz directly instead of round-tripping through
    Pillow's own capture path.
    """
    with mss.mss() as sct:
        raw = sct.grab(roi.as_mss_dict())
    return Image.frombytes("RGB", raw.size, raw.rgb)


def capture_full_screen() -> Image.Image:
    """Return the whole primary monitor as a PIL image.

    Useful during ROI calibration — snap the full screen once, open it in an
    image viewer, read pixel coordinates off the ruler, hardcode a `ROI` for
    your game and resolution.
    """
    with mss.mss() as sct:
        raw = sct.grab(sct.monitors[1])  # monitors[0] is the virtual "all"
    return Image.frombytes("RGB", raw.size, raw.rgb)
