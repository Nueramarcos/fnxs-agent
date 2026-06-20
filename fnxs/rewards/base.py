"""Reward detector interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

import numpy as np


class DetectionState(Enum):
    TARGET = "target"
    OTHER = "other"
    NOTHING = "nothing"


@dataclass
class RewardResult:
    reward: float
    state: DetectionState
    debug: str = ""


class RewardDetector(ABC):
    @abstractmethod
    def detect(self, frame: np.ndarray) -> RewardResult:
        ...

    def reset(self) -> None:
        pass