"""Command-line entry point.

Two commands:

* `bridge demo` — encode a hardcoded sample loadout and pop the QR window. No
  hotkey, no screen capture. Useful for smoke-testing the phone scanner.
* `bridge run` — start the hotkey listener; every hotkey press captures the
  configured ROI (for a real fork, decode into a Loadout first) and shows the
  QR window.
"""

from __future__ import annotations

import argparse
import sys
from threading import Event, Thread

from bridge.hotkey import run_hotkey
from bridge.qr import encode_loadout
from bridge.schema import Loadout, Slot
from bridge.window import QRWindow

DEFAULT_HOTKEY = "<ctrl>+<alt>+q"


def _sample_loadout() -> Loadout:
    return Loadout(
        char_id=42,
        level=87,
        slots=[
            Slot(slot_id=0, item_id=101, tier=5),
            Slot(slot_id=1, item_id=202, tier=4),
            Slot(slot_id=2, item_id=303, tier=3),
        ],
    )


def _cmd_demo() -> int:
    img = encode_loadout(_sample_loadout(), box_size=12, border=4)
    window = QRWindow(title="Loadout QR (demo)")
    window.show(img)
    window.run()
    return 0


def _cmd_run(binding: str) -> int:
    print(f"Listening for {binding} — press to publish current loadout as QR.")
    stop = Event()

    def _on_press() -> None:
        # A real fork replaces this hardcoded loadout with the output of a
        # game-specific decoder (OCR, template match, etc.) fed by
        # capture.capture_roi().
        img = encode_loadout(_sample_loadout(), box_size=12, border=4)
        window = QRWindow(title="Loadout QR")
        window.show(img)
        Thread(target=window.run, daemon=True).start()

    try:
        run_hotkey(binding, _on_press, stop)
    except KeyboardInterrupt:
        stop.set()
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="bridge", description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo", help="show a QR for a hardcoded sample loadout")
    run = sub.add_parser("run", help="listen for hotkey and show live QR")
    run.add_argument("--hotkey", default=DEFAULT_HOTKEY)
    args = parser.parse_args(argv)

    if args.cmd == "demo":
        return _cmd_demo()
    if args.cmd == "run":
        return _cmd_run(args.hotkey)
    parser.error(f"unknown command: {args.cmd}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
