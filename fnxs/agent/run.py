"""Run a trained policy in Fortnite."""

from __future__ import annotations

import argparse
import atexit
import os

from stable_baselines3 import DQN, PPO
from stable_baselines3.common.env_util import make_vec_env
from stable_baselines3.common.vec_env import VecFrameStack

from fnxs.env.config import load_skill_config
from fnxs.env.fortnite_env import FortniteEnv


def main():
    parser = argparse.ArgumentParser(description="Run FNCS-Agent inference")
    parser.add_argument("--config", required=True, help="Path to skill YAML config")
    parser.add_argument("--checkpoint", required=True, help="Path to model .zip checkpoint")
    parser.add_argument("--deterministic", action="store_true", default=True)
    parser.add_argument("--assets-dir", default=None)
    args = parser.parse_args()

    os.environ.setdefault("CUDA_VISIBLE_DEVICES", "0")
    skill = load_skill_config(args.config)

    def _init():
        return FortniteEnv(skill, assets_dir=args.assets_dir)

    env = VecFrameStack(make_vec_env(_init, n_envs=1), n_stack=skill.frame_stack)
    atexit.register(env.close)

    if skill.algorithm == "ppo":
        model = PPO.load(args.checkpoint)
    else:
        model = DQN.load(args.checkpoint)

    obs = env.reset()
    print(f"Running {skill.name} — press Ctrl+C to stop")
    while True:
        action, _ = model.predict(obs, deterministic=args.deterministic)
        obs, reward, dones, info = env.step(action)
        if reward > 0:
            print(f"Reward: {reward}")


if __name__ == "__main__":
    main()