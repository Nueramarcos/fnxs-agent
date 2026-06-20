"""Interactive tool to tune reward detection regions and thresholds."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import numpy as np

from fnxs.capture.screen import ScreenCapture
from fnxs.env.config import load_skill_config
from fnxs.rewards.color import ColorRewardDetector
from fnxs.rewards.ocr import OCRRewardDetector


def main():
    parser = argparse.ArgumentParser(description="Calibrate reward detectors")
    parser.add_argument("--config", required=True)
    parser.add_argument("--interval", type=float, default=0.5)
    args = parser.parse_args()

    skill = load_skill_config(args.config)
    capture = ScreenCapture(monitor_index=skill.capture.monitor_index)

    if skill.reward.type == "ocr":
        detector = OCRRewardDetector(
            crop=tuple(skill.reward.crop),
            target_text=skill.reward.target_text,
            match_threshold=skill.reward.match_threshold,
        )
    elif skill.reward.type == "color":
        detector = ColorRewardDetector(
            crop=tuple(skill.reward.crop),
            hsv_lower=tuple(skill.reward.hsv_lower),
            hsv_upper=tuple(skill.reward.hsv_upper),
            min_pixel_ratio=skill.reward.min_pixel_ratio,
        )
    else:
        print(f"Calibration not supported for reward type: {skill.reward.type}")
        return

    print(f"Calibrating '{skill.name}' — Ctrl+C to stop")
    print(f"Crop region (y1,y2,x1,x2): {skill.reward.crop}")
    print(f"Detector type: {skill.reward.type}")

    try:
        while True:
            frame = capture.grab()
            if frame is None:
                print("No frame captured")
                time.sleep(args.interval)
                continue
            result = detector.detect(frame)
            status = "HIT" if result.reward > 0 else "miss"
            print(f"[{status}] reward={result.reward:.2f} state={result.state.value} debug={result.debug}")
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\nCalibration stopped.")


if __name__ == "__main__":
    main()