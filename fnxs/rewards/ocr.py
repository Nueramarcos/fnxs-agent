"""OCR-based reward detection (ScrimBrain-compatible)."""

from __future__ import annotations

from difflib import SequenceMatcher

import numpy as np

from fnxs.rewards.base import DetectionState, RewardDetector, RewardResult

try:
    import easyocr
except ImportError:
    easyocr = None


class OCRRewardDetector(RewardDetector):
    def __init__(
        self,
        crop: tuple[int, int, int, int],
        target_text: str = "SCORE",
        match_threshold: float = 0.7,
        reward_value: float = 1.0,
        cooldown: bool = True,
    ):
        """
        crop: (y1, y2, x1, x2) slice indices on full frame.
        """
        if easyocr is None:
            raise ImportError("easyocr is required. Install with: pip install easyocr")
        self.crop = crop
        self.target_text = target_text.upper()
        self.match_threshold = match_threshold
        self.reward_value = reward_value
        self.cooldown = cooldown
        self._reader = easyocr.Reader(["en"], gpu=True)
        self._cooldown_active = False

    def detect(self, frame: np.ndarray) -> RewardResult:
        y1, y2, x1, x2 = self.crop
        region = frame[y1:y2, x1:x2]
        texts = self._reader.readtext(region, detail=0)

        if not texts:
            if self.cooldown and self._cooldown_active:
                self._cooldown_active = False
            return RewardResult(0.0, DetectionState.NOTHING)

        for text in texts:
            ratio = SequenceMatcher(None, text.upper(), self.target_text).ratio()
            if ratio > self.match_threshold:
                if self.cooldown and self._cooldown_active:
                    return RewardResult(0.0, DetectionState.TARGET, debug="cooldown")
                if self.cooldown:
                    self._cooldown_active = True
                return RewardResult(self.reward_value, DetectionState.TARGET, debug=text)

        return RewardResult(0.0, DetectionState.OTHER, debug=str(texts))

    def reset(self) -> None:
        self._cooldown_active = False