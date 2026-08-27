# mmo-companion-mobile-qr-screenshot-bridge

Companion repository for the article at https://jx.nicedx.com/mmo-companion-mobile-qr-screenshot-bridge/.

External MMO loadout sync. The desktop reads the loadout panel by taking a screenshot of a fixed
region of interest (ROI), packs the extracted build into a compact JSON payload, encodes it as a
QR code, and shows the QR in an always-on-top window that the phone camera scans. No process
memory read, no packet capture, no client hook — every step happens on the pixels the game has
already drawn to the screen.

## What this project demonstrates

1. A stable, versioned schema for loadout payloads so the phone-side scanner can reject data it
   does not understand instead of guessing.
2. A cross-platform screenshot ROI capture pipeline using `mss`, wired to a global hotkey so the
   game itself is untouched.
3. An always-on-top QR display window built with `tkinter` that renders a `qrcode` image large
   enough for a phone camera to focus at arm's length.
4. A phone-side static PWA scanner using `@zxing/library` from a CDN — no build step, no server,
   servable from any static host.

## Tech stack

- Python 3.11+
- `uv` for env + dependency management
- `qrcode[pil]` for QR generation
- `mss` for cross-platform screenshot capture
- `pynput` for the global hotkey listener
- `Pillow` for image manipulation and tkinter interop
- HTML + `@zxing/library` (CDN, no build) for the phone-side scanner
- `pytest` for the payload round-trip tests

## Prerequisites

- Python 3.11 or newer (`brew install python@3.11` on macOS,
  https://www.python.org/downloads/ elsewhere)
- `uv` (https://github.com/astral-sh/uv — `curl -LsSf https://astral.sh/uv/install.sh | sh`)
- A phone with a modern browser (any Chromium or Safari from the last two years scans fine)

On Linux you also need Tk installed at the OS level (`sudo apt install python3-tk` on Debian /
Ubuntu). macOS ships Tk with the official Python installer.

## Quick start

```bash
git clone https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge.git
cd mmo-companion-mobile-qr-screenshot-bridge
uv sync
uv run pytest -q
```

Expected output: `4 passed` from the payload round-trip tests.

To try the QR display end-to-end without the game running:

```bash
uv run python -m bridge.cli demo
```

A window pops up with a QR encoding a sample loadout. Open `phone/index.html` in your phone
browser, point the camera, and the payload appears on the phone.

## Commit walkthrough

Step through the lessons chronologically. Each commit leaves the tree in a runnable state —
`uv run pytest -q` passes at every commit after Lesson 1.

| Step | Commit | Description |
|---|---|---|
| 0 | [`00be640`](https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge/commit/00be640) | init: project scaffold |
| 1 | [`d55a6aa`](https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge/commit/d55a6aa) | Loadout payload schema + QR encoder |
| 2 | [`8ca3c17`](https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge/commit/8ca3c17) | Screenshot ROI capture + hotkey trigger |
| 3 | [`79335b4`](https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge/commit/79335b4) | Always-on-top QR display window + CLI |
| 4 | [`03fda94`](https://github.com/vytharion/mmo-companion-mobile-qr-screenshot-bridge/commit/03fda94) | Phone-side zxing PWA scanner |

To replay a specific step:

```bash
git checkout <step-sha>
uv run pytest -q
```

## Repo layout

```
src/bridge/
  schema.py     — Pydantic Loadout model + wire codec
  qr.py         — qrcode wrapper (Loadout -> PIL image)
  capture.py    — mss ROI capture + PIL cropping
  hotkey.py     — pynput global hotkey listener
  window.py     — tkinter always-on-top QR display
  cli.py        — command-line entry point (`bridge demo` / `bridge run`)
phone/
  index.html    — zxing browser scanner (no build)
tests/
  test_schema.py — payload round-trip + version rejection
```

## License

MIT.
