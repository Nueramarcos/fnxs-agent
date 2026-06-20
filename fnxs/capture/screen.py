"""High-performance screen capture via dxcam."""

from __future__ import annotations

import numpy as np

try:
    import dxcam
except ImportError:
    dxcam = None


class ScreenCapture:
    def __init__(self, monitor_index: int = 0, region: tuple[int, int, int, int] | None = None):
        if dxcam is None:
            raise ImportError("dxcam is required. Install with: pip install dxcam")
        self._cam = dxcam.create(output_idx=monitor_index, region=region)

    def grab(self) -> np.ndarray | None:
        return self._cam.grab()

    def grab_or_zeros(self, height: int, width: int, channels: int = 3) -> np.ndarray:
        frame = self.grab()
        if frame is None:
            return np.zeros((height, width, channels), dtype=np.uint8)
        return frame