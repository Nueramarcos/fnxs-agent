"""Combine multiple reward detectors."""

from __future__ import annotations

import numpy as np

from fnxs.rewards.base import DetectionState, RewardDetector, RewardResult


class CompositeRewardDetector(RewardDetector):
    def __init__(self, detectors: list[tuple[RewardDetector, float]]):
        """detectors: list of (detector, weight) pairs."""
        self.detectors = detectors

    def detect(self, frame: np.ndarray) -> RewardResult:
        total = 0.0
        best_state = DetectionState.NOTHING
        debug_parts: list[str] = []

        for detector, weight in self.detectors:
            result = detector.detect(frame)
            total += result.reward * weight
            if result.state == DetectionState.TARGET:
                best_state = DetectionState.TARGET
            elif result.state == DetectionState.OTHER and best_state == DetectionState.NOTHING:
                best_state = DetectionState.OTHER
            if result.debug:
                debug_parts.append(result.debug)

        return RewardResult(total, best_state, debug=" | ".join(debug_parts))

    def reset(self) -> None:
        for detector, _ in self.detectors:
            detector.reset()