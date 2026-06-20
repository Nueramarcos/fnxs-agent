# Research: Training AI to Play Fortnite

## Source Video

**Title:** Training AI to Play Fortnite (Reinforcement Learning + Computer Vision)  
**URL:** https://www.youtube.com/watch?v=iFAe7x2Nos8  
**Creator:** wkwan (Coach Dody ecosystem)

### What the video demonstrates

1. A **screen-capture-only** RL agent — no game API, no memory reading.
2. **DQN** (Deep Q-Network) with a **4-frame stack** of downscaled 240×135 RGB observations.
3. **Virtual Xbox gamepad** (`vgamepad`) for camera look — avoids mouse teleport jitter.
4. **EasyOCR** reads "SCORE" HUD text in a fixed crop region to deliver sparse +1 rewards.
5. Training happens on a **custom UEFN map** (ScrimBrain Race Example, code `7340-6949-212`).
6. The agent learns a simple policy: hold W forward, look left/center/right to reach targets fast.

### Key limitations (opportunities for FNCS-Agent)

| Limitation | FNCS-Agent upgrade |
|---|---|
| 3 discrete actions (look L/C/R + always W) | Full action space: build, edit, jump, crouch, aim |
| OCR-only rewards (slow, brittle) | HSV flash detection + YOLO object detection + OCR composite |
| DQN (sample-inefficient at scale) | PPO + behavior cloning warm-start |
| Single skill (race to target) | Curriculum: aim → edit → piece control → 1v1 scenarios |
| No vertical look | Pitch control via gamepad Y-axis |
| Fixed 1920×1080, main monitor | Config-driven capture regions + multi-monitor support |
| No demo recording pipeline | BC pre-training from human FNCS VODs / your gameplay |

---

## GitHub Landscape

### Primary — matches the video exactly

| Repo | Stars | Link | Notes |
|---|---|---|---|
| **ScrimBrain** | ~108 | https://github.com/wkwan/ScrimBrain | Official repo from the video. DQN, EasyOCR rewards, UEFN race map. Pretrained checkpoint on Google Drive. |

**Related maps by same creator:**
- Steal My Wall! — `2191-1425-4724` (piece control practice)
- ScrimBrain Race Example — `7340-6949-212`

### Academic / parallel implementations

| Repo | Stars | Link | Notes |
|---|---|---|---|
| **BuildBot** | ~1 | https://github.com/johanfortus/BuildBot | CAP4621 class project. PPO + behavior cloning. HSV reward flashes via UEFN Verse scripts. More modular vision pipeline. |

### Inspiration (other games, same technique)

| Project | Link | Technique |
|---|---|---|
| OpenAI Universe | https://github.com/openai/universe | Screen capture + VNC input (grandparent of this approach) |
| SerpentAI | https://github.com/SerpentAI/SerpentAI | Game-agnostic screen + input framework |
| MineRL | https://github.com/minerllabs/minerl | Minecraft RL with human demonstrations |

### What does NOT exist on GitHub (yet)

- A full open-source **FNCS-tier** Fortnite agent (expected — it's an unsolved research problem)
- Multi-skill curriculum with automated UEFN reward scripting
- Real-time aim tracking with learned mouse control at pro-level latency

**FNCS-Agent fills this gap** as an open, documented, iterative research repo.

---

## Legal & Ethical Boundaries

> **This project is for research and custom UEFN training maps only.**

- Using screen-capture bots in live ranked/FNCS matches violates [Epic Games Terms of Service](https://www.epicgames.com/site/en-US/tos).
- The intended use is: train in isolated creative maps, evaluate offline, use insights to build **human** practice tools.
- Macros like `hold_wall.py` in ScrimBrain are explicitly for **solo practice**, not competitive advantage.