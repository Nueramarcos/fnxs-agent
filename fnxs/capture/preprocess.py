"""Frame preprocessing for neural network observations."""

from __future__ import annotations

import numpy as np
from PIL import Image


class FramePreprocessor:
    def __init__(
        self,
        source_width: int = 1920,
        source_height: int = 1080,
        resize_factor: int = 8,
        grayscale: bool = False,
    ):
        self.source_width = source_width
        self.source_height = source_height
        self.resize_factor = resize_factor
        self.grayscale = grayscale
        self.out_width = source_width // resize_factor
        self.out_height = source_height // resize_factor

    @property
    def shape(self) -> tuple[int, int, int]:
        channels = 1 if self.grayscale else 3
        return (self.out_height, self.out_width, channels)

    def process(self, frame: np.ndarray) -> np.ndarray:
        img = Image.fromarray(frame)
        img = img.resize((self.out_width, self.out_height), Image.Resampling.LANCZOS)
        if self.grayscale:
            img = img.convert("L")
            arr = np.array(img, dtype=np.uint8)
            return arr[:, :, np.newaxis]
        return np.array(img, dtype=np.uint8)