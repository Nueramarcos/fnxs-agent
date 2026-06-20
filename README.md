# FNCS-Agent

Open-source research platform for training Fortnite skills with **reinforcement learning + computer vision** — inspired by [ScrimBrain](https://github.com/wkwan/ScrimBrain) and the video [Training AI to Play Fortnite](https://www.youtube.com/watch?v=iFAe7x2Nos8).

Train an AI agent using only screen capture and simulated input. No game API. No memory reading. Custom UEFN training maps only.

## What This Is

| ✅ In scope | ❌ Out of scope |
|---|---|
| RL training in UEFN creative maps | Using bots in ranked/FNCS matches |
| Skill drills: aim, edits, piece control | Cheating or ToS violations |
| Open research with documented roadmap | Claiming near-term full BR dominance |

## Quick Start

### 1. Setup (Windows)

```powershell
cd fnxs-agent
.\scripts\setup.ps1
conda activate fnxs-agent
```

### 2. Fortnite Settings

Lock these before training (see `config/default.yaml` for full list):

- **1920×1080** fullscreen on your main monitor
- **60 FPS** cap, VSync ON
- **Performance** rendering mode
- **HUD Scale 125%**, minimal HUD clutter

### 3. Load Training Map

| Skill | Map Code | Config |
|---|---|---|
| Race (Milestone 0) | `7340-6949-212` | `config/skills/race.yaml` |
| Piece Control (Milestone 3) | `2191-1425-4724` | `config/skills/piece_control.yaml` |

### 4. Train

```powershell
# Start training from scratch
fnxs train --config config/skills/race.yaml

# Or run ScrimBrain's pretrained checkpoint
fnxs run --config config/skills/race.yaml --checkpoint path\to\checkpoint.zip
```

### 5. Monitor

```powershell
tensorboard --logdir checkpoints/tensorboard
```

## CLI Commands

```
fnxs train   --config <skill.yaml>   Train a policy
fnxs run     --config <skill.yaml> --checkpoint <model.zip>   Run inference
fnxs record  --config <skill.yaml>   Record human demos
fnxs calibrate --config <skill.yaml> Tune reward detection
fnxs info    --config <skill.yaml>   Show skill details
```

## Architecture

```
UEFN Map → dxcam capture → reward detection (OCR/HSV) → Gymnasium env → PPO/DQN → vgamepad + keyboard
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full system design.

## Roadmap to FNCS-Level Skills

| Milestone | Skill | Timeline |
|---|---|---|
| 0 | Replicate ScrimBrain race agent | Week 1-2 |
| 1 | Fast HSV rewards + calibration | Week 3-4 |
| 2 | Aim tracking + behavior cloning | Week 5-8 |
| 3 | Piece control (Steal My Wall) | Week 9-12 |
| 4 | Edit mechanics | Week 13-16 |
| 5 | 1v1 box fight micro | Week 17-24 |
| 6 | Multi-skill composite benchmarks | Month 6+ |

Full details: [docs/ROADMAP.md](docs/ROADMAP.md)

## GitHub Research

| Repo | Relation |
|---|---|
| [wkwan/ScrimBrain](https://github.com/wkwan/ScrimBrain) | **Source video repo** — DQN race agent |
| [johanfortus/BuildBot](https://github.com/johanfortus/BuildBot) | Academic PPO + BC + HSV rewards |

Full landscape: [docs/RESEARCH.md](docs/RESEARCH.md)

**The research gap we are filling:** [docs/RESEARCH_GAP.md](docs/RESEARCH_GAP.md)

## Project Structure

```
fnxs-agent/
├── fnxs/                  # Core Python package
│   ├── capture/           # dxcam screen capture
│   ├── input/             # vgamepad + keyboard
│   ├── rewards/           # OCR, HSV, composite detectors
│   ├── env/               # Gymnasium environment
│   ├── agent/             # train, run, record_demo
│   └── cli.py             # fnxs command-line tool
├── config/skills/         # Per-skill YAML configs
├── docs/                  # Research, architecture, roadmap
├── scripts/               # setup.ps1, calibrate_rewards.py
└── tests/
```

## License

MIT — research and education use. Respect Epic Games Terms of Service.