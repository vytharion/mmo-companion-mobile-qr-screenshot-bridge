"""Unit test for the ROI value object.

Actual `capture_roi` is exercised in the CLI demo; unit-testing a live
screenshot is flaky in headless CI and does not add signal beyond the mss
library's own suite.
"""

from __future__ import annotations

from bridge.capture import ROI


def test_roi_maps_to_mss_dict() -> None:
    roi = ROI(left=100, top=200, width=300, height=400)
    assert roi.as_mss_dict() == {"left": 100, "top": 200, "width": 300, "height": 400}
