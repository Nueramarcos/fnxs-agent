from fnxs.rewards.base import RewardDetector, RewardResult
from fnxs.rewards.ocr import OCRRewardDetector
from fnxs.rewards.color import ColorRewardDetector
from fnxs.rewards.composite import CompositeRewardDetector

__all__ = [
    "RewardDetector",
    "RewardResult",
    "OCRRewardDetector",
    "ColorRewardDetector",
    "CompositeRewardDetector",
]