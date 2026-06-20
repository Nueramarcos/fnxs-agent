"""FNCS-Agent command-line interface."""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="fnxs",
        description="FNCS-Agent: Screen-capture RL for Fortnite skill training",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    train_p = sub.add_parser("train", help="Train a policy on a skill config")
    train_p.add_argument("--config", required=True)
    train_p.add_argument("--checkpoint-dir", default="checkpoints")
    train_p.add_argument("--resume-step", type=int, default=0)
    train_p.add_argument("--loops", type=int, default=1000)
    train_p.add_argument("--steps-per-loop", type=int, default=50_000)
    train_p.add_argument("--assets-dir", default=None)

    run_p = sub.add_parser("run", help="Run inference with a trained checkpoint")
    run_p.add_argument("--config", required=True)
    run_p.add_argument("--checkpoint", required=True)
    run_p.add_argument("--assets-dir", default=None)

    rec_p = sub.add_parser("record", help="Record human demos for behavior cloning")
    rec_p.add_argument("--config", required=True)
    rec_p.add_argument("--output", default="demos/session.jsonl")
    rec_p.add_argument("--assets-dir", default=None)

    cal_p = sub.add_parser("calibrate", help="Interactive reward region calibration")
    cal_p.add_argument("--config", required=True)

    info_p = sub.add_parser("info", help="Show skill config details")
    info_p.add_argument("--config", required=True)

    args = parser.parse_args(argv)

    if args.command == "train":
        from fnxs.agent.train import train
        train(
            config_path=args.config,
            checkpoint_dir=args.checkpoint_dir,
            resume_step=args.resume_step,
            total_loops=args.loops,
            steps_per_loop=args.steps_per_loop,
            assets_dir=args.assets_dir,
        )
    elif args.command == "run":
        from fnxs.agent import run as run_module
        sys.argv = [
            "run",
            "--config", args.config,
            "--checkpoint", args.checkpoint,
        ] + (["--assets-dir", args.assets_dir] if args.assets_dir else [])
        run_module.main()
    elif args.command == "record":
        from fnxs.agent import record_demo
        sys.argv = [
            "record",
            "--config", args.config,
            "--output", args.output,
        ] + (["--assets-dir", args.assets_dir] if args.assets_dir else [])
        record_demo.main()
    elif args.command == "calibrate":
        import sys
        from fnxs.env.config import load_skill_config
        from fnxs.capture.screen import ScreenCapture
        from fnxs.rewards.color import ColorRewardDetector
        from fnxs.rewards.ocr import OCRRewardDetector
        import time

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
            print(f"Calibration not supported for: {skill.reward.type}")
            return 1

        print(f"Calibrating '{skill.name}' — Ctrl+C to stop")
        try:
            while True:
                frame = capture.grab()
                if frame is not None:
                    result = detector.detect(frame)
                    tag = "HIT" if result.reward > 0 else "miss"
                    print(f"[{tag}] reward={result.reward:.2f} {result.debug}")
                time.sleep(0.5)
        except KeyboardInterrupt:
            print("Done.")
    elif args.command == "info":
        from fnxs.env.config import load_skill_config
        cfg = load_skill_config(args.config)
        print(f"Skill:      {cfg.name}")
        print(f"Map:        {cfg.map_code}")
        print(f"Algorithm:  {cfg.algorithm.upper()}")
        print(f"Frame stack:{cfg.frame_stack}")
        print(f"Obs shape:  {cfg.capture.height // cfg.capture.resize_factor}x"
              f"{cfg.capture.width // cfg.capture.resize_factor}")
        print(f"Reward:     {cfg.reward.type}")
        print(f"Max steps:  {cfg.episode.max_steps}")
        if cfg.description:
            print(f"Description:{cfg.description}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())