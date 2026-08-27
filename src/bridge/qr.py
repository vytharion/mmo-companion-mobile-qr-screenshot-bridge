"""Encode a Loadout into a QR image sized for a phone camera at arm's length."""

from __future__ import annotations

import qrcode
from PIL import Image
from qrcode.constants import ERROR_CORRECT_M

from bridge.schema import Loadout


def encode_loadout(loadout: Loadout, box_size: int = 10, border: int = 4) -> Image.Image:
    """Return a PIL image of a QR code carrying the wire payload.

    `ERROR_CORRECT_M` recovers roughly 15% of the code — enough that a small
    smudge on the phone camera lens still decodes on the first try. Bumping to
    `_H` (30%) shrinks the effective payload budget and is not worth it for a
    ~200 byte JSON blob.
    """
    payload = loadout.to_wire()
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(payload)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white").convert("RGB")
