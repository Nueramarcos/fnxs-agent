"""Record human gameplay demonstrations for behavior cloning."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np

from fnxs.env.fortnite_env import load_env_from_config

try:
    import keyboard
except ImportError:
    keyboard = None


def main():
    parser = argparse.ArgumentParser(description="Record gameplay demos")
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", default="demos/session.jsonl")
    parser.add_argument("--assets-dir", default=None)
    args = parser.parse_args()

    if keyboard is None:
        raise ImportError("keyboard package required for demo recording: pip install keyboard")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)

    env = load_env_from_config(args.config, assets_dir=args.assets_dir)
    obs, _ = env.reset()
    print("Recording... Press LEFT/RIGHT arrow for yaw. ESC to stop.")

    yaw_action = 1  # center
    with out.open("w", encoding="utf-8") as f:
        step = 0
        while not keyboard.is_pressed("esc"):
            if keyboard.is_pressed("left"):
                yaw_action = 2
            elif keyboard.is_pressed("right"):
                yaw_action = 0
            else:
                yaw_action = 1

            next_obs, reward, terminated, truncated, info = env.step(yaw_action)
            record = {
                "step": step,
                "action": yaw_action,
                "reward": float(reward),
                "obs_shape": list(obs.shape),
                "timestamp": time.time(),
            }
            f.write(json.dumps(record) + "\n")
            obs = next_obs
            step += 1

            if terminated or truncated:
                obs, _ = env.reset()

    env.close()
    print(f"Saved {step} steps to {out}")


if __name__ == "__main__":
    main()