"""Wire schema for loadouts exchanged between desktop and phone.

The payload is intentionally small — a QR code sized for a phone camera at arm's
length holds roughly 500 bytes of alphanumeric data reliably. Everything is a
fixed-length primitive so a future protocol version can be rejected up front
instead of guessed at.
"""

from __future__ import annotations

import json
from typing import Any

from pydantic import BaseModel, Field, ValidationError

WIRE_VERSION = 1
MAX_SLOTS = 12


class Slot(BaseModel):
    """One equipped item."""

    slot_id: int = Field(ge=0, le=63)
    item_id: int = Field(ge=0, le=99999)
    tier: int = Field(ge=0, le=15)


class Loadout(BaseModel):
    """Full player loadout as it will be scanned by the phone app."""

    v: int = Field(default=WIRE_VERSION, description="Wire schema version.")
    char_id: int = Field(ge=0, le=999999)
    level: int = Field(ge=1, le=999)
    slots: list[Slot] = Field(default_factory=list, max_length=MAX_SLOTS)

    def to_wire(self) -> str:
        """Serialize to the compact JSON used inside the QR."""
        return self.model_dump_json(exclude_none=True)


def from_wire(payload: str) -> Loadout:
    """Parse a scanned QR payload, raising on unknown wire versions.

    The phone side of the bridge trusts nothing that did not come out of this
    function. A future desktop-side schema bump lands here first, and any
    outdated phone reads the mismatch on `v` and shows an update prompt instead
    of a corrupted loadout.
    """
    try:
        raw: dict[str, Any] = json.loads(payload)
    except json.JSONDecodeError as exc:
        raise ValueError(f"payload is not JSON: {exc}") from exc

    version = raw.get("v")
    if version != WIRE_VERSION:
        raise ValueError(
            f"unsupported wire version {version!r}; expected {WIRE_VERSION}"
        )

    try:
        return Loadout.model_validate(raw)
    except ValidationError as exc:
        raise ValueError(f"payload failed schema validation: {exc}") from exc
