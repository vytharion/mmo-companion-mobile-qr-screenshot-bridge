"""Round-trip tests for the wire schema and QR encoder."""

from __future__ import annotations

import json

import pytest

from bridge.qr import encode_loadout
from bridge.schema import WIRE_VERSION, Loadout, Slot, from_wire


def sample_loadout() -> Loadout:
    return Loadout(
        char_id=1234,
        level=87,
        slots=[
            Slot(slot_id=0, item_id=101, tier=5),
            Slot(slot_id=1, item_id=202, tier=4),
            Slot(slot_id=2, item_id=303, tier=3),
        ],
    )


def test_round_trip_preserves_all_fields() -> None:
    original = sample_loadout()
    wire = original.to_wire()
    decoded = from_wire(wire)
    assert decoded == original
    assert decoded.v == WIRE_VERSION


def test_unknown_version_is_rejected_up_front() -> None:
    payload = json.dumps({"v": 999, "char_id": 1, "level": 1, "slots": []})
    with pytest.raises(ValueError, match="unsupported wire version"):
        from_wire(payload)


def test_malformed_json_reports_the_parse_error() -> None:
    with pytest.raises(ValueError, match="not JSON"):
        from_wire("{not-json,")


def test_qr_image_encodes_the_wire_payload() -> None:
    img = encode_loadout(sample_loadout(), box_size=6, border=2)
    # QR code at box_size=6, border=2 for a ~150 byte payload is ~29 modules
    # wide plus border. Just assert it produced a real image.
    assert img.mode == "RGB"
    assert img.size[0] > 100
    assert img.size[0] == img.size[1]
