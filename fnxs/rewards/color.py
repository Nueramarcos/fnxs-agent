"""HSV color-flash reward detection (BuildBot-style)."""

from __future__ import annotations

import numpy as np

from fnxs.rewards.base import DetectionState, RewardDetector, RewardResult

try:
    import cv2
except ImportError:
    cv2 = None


class ColorRewardDetector(RewardDetector):
    def __init__(
        self,
        crop: tuple[int, int, int, int],
        hsv_lower: tuple[int, int, int],
        hsv_upper: tuple[int, int, int],
        min_pixel_ratio: float = 0.02,
        reward_value: float = 1.0,
        cooldown: bool = True,
    ):
        if cv2 is None:
            raise ImportError("opencv-python is required. Install with: pip install opencv-python")
        self.crop = crop
        self.hsv_lower = np.array(hsv_lower, dtype=np.uint8)
        self.hsv_upper = np.array(hsv_upper, dtype=np.uint8)
        self.min_pixel_ratio = min_pixel_ratio
        self.reward_value = reward_value
        self.cooldown = cooldown
        self._cooldown_active = False

    def detect(self, frame: np.ndarray) -> RewardResult:
        y1, y2, x1, x2 = self.crop
        region = frame[y1:y2, x1:x2]
        hsv = cv2.cvtColor(region, cv2.COLOR_RGB2HSV)
        mask = cv2.inRange(hsv, self.hsv_lower, self.hsv_upper)
        ratio = np.count_nonzero(mask) / mask.size

        if ratio >= self.min_pixel_ratio:
            if self.cooldown and self._cooldown_active:
                return RewardResult(0.0, DetectionState.TARGET, debug=f"ratio={ratio:.3f} cooldown")
            if self.cooldown:
                self._cooldown_active = True
            return RewardResult(self.reward_value, DetectionState.TARGET, debug=f"ratio={ratio:.3f}")

        if self.cooldown and self._cooldown_active and ratio < self.min_pixel_ratio * 0.5:
            self._cooldown_active = False

        return RewardResult(0.0, DetectionState.NOTHING, debug=f"ratio={ratio:.3f}")

    def reset(self) -> None:
        self._cooldown_active = False