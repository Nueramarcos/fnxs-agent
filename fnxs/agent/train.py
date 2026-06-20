"""Train a policy on a skill configuration."""

from __future__ import annotations

import argparse
import atexit
import os
from pathlib import Path

from stable_baselines3 import DQN, PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.vec_env import VecFrameStack

from fnxs.env.config import load_skill_config
from fnxs.env.fortnite_env import FortniteEnv


class VecFrameStackWithProgress(VecFrameStack):
    """Frame stack wrapper that tracks global timestep for checkpoint naming."""

    def __init__(self, venv, n_stack: int, checkpoint_dir: Path, starting_step: int = 0):
        super().__init__(venv, n_stack)
        self.cur_step = starting_step
        self.checkpoint_dir = checkpoint_dir
        self.n_stack = n_stack

    def step_wait(self):
        obs, rewards, dones, infos = super().step_wait()
        if rewards[0] > 0:
            img_dir = self.checkpoint_dir / "reward_frames"
            img_dir.mkdir(parents=True, exist_ok=True)
            try:
                from PIL import Image
                for i in range(self.n_stack):
                    frame = obs[0, :, :, i * 3 : (i + 1) * 3]
                    Image.fromarray(frame).save(img_dir / f"step_{self.cur_step}_f{i}.png")
            except Exception:
                pass
        self.cur_step += 1
        return obs, rewards, dones, infos


def make_env(config_path: str, assets_dir: str | None):
    def _init():
        return FortniteEnv(load_skill_config(config_path), assets_dir=assets_dir)
    return _init


def train(
    config_path: str,
    checkpoint_dir: str = "checkpoints",
    resume_step: int = 0,
    total_loops: int = 1000,
    steps_per_loop: int = 50_000,
    assets_dir: str | None = None,
) -> None:
    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "0")
    skill = load_skill_config(config_path)
    ckpt_path = Path(checkpoint_dir)
    ckpt_path.mkdir(parents=True, exist_ok=True)

    env = VecFrameStackWithProgress(
        make_vec_env(make_env(config_path, assets_dir), n_envs=1),
        n_stack=skill.frame_stack,
        checkpoint_dir=ckpt_path,
        starting_step=resume_step,
    )
    atexit.register(env.close)

    model_file = ckpt_path / f"{resume_step}.zip"
    if model_file.exists():
        print(f"Resuming from {model_file}")
        if skill.algorithm == "ppo":
            model = PPO.load(str(model_file))
        else:
            model = DQN.load(str(model_file))
        model.set_env(env)
    else:
        print(f"Training new {skill.algorithm.upper()} model for skill: {skill.name}")
        if skill.algorithm == "ppo":
            model = PPO("CnnPolicy", env, verbose=1, tensorboard_log=str(ckpt_path / "tensorboard"))
        else:
            model = DQN(
                "CnnPolicy",
                env,
                buffer_size=20_000,
                verbose=1,
                tensorboard_log=str(ckpt_path / "tensorboard"),
            )

    step = resume_step
    for i in range(total_loops):
        model.learn(total_timesteps=steps_per_loop, reset_num_timesteps=False)
        step += steps_per_loop
        save_path = ckpt_path / str(step)
        model.save(str(save_path))
        print(f"Saved checkpoint: {save_path}.zip")


def main():
    parser = argparse.ArgumentParser(description="Train FNCS-Agent on a skill config")
    parser.add_argument("--config", required=True, help="Path to skill YAML config")
    parser.add_argument("--checkpoint-dir", default="checkpoints")
    parser.add_argument("--resume-step", type=int, default=0)
    parser.add_argument("--loops", type=int, default=1000)
    parser.add_argument("--steps-per-loop", type=int, default=50_000)
    parser.add_argument("--assets-dir", default=None)
    args = parser.parse_args()
    train(
        config_path=args.config,
        checkpoint_dir=args.checkpoint_dir,
        resume_step=args.resume_step,
        total_loops=args.loops,
        steps_per_loop=args.steps_per_loop,
        assets_dir=args.assets_dir,
    )


if __name__ == "__main__":
    main()