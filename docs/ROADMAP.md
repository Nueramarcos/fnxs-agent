# FNCS-Agent Roadmap

Goal: build an open-source research platform that can learn Fortnite mechanics through
curriculum RL, eventually matching individual FNCS-level micro-skills in isolated UEFN drills.

> Full autonomous FNCS competitor in live BR lobbies is not a realistic near-term target.
> The roadmap focuses on **measurable skill milestones** in controlled training maps.

---

## Milestone 0 — Replicate ScrimBrain (Week 1-2)

**Map:** ScrimBrain Race Example (`7340-6949-212`)

- [x] Modular env with OCR reward detector
- [x] DQN + 4-frame stack training CLI
- [x] Gamepad camera control
- [ ] Match ScrimBrain checkpoint performance (reach targets consistently)
- [ ] TensorBoard reward curve comparable to video demo

**Success metric:** Agent completes race course in < 5000 steps, > 80% of episodes.

---

## Milestone 1 — Robust Perception (Week 3-4)

- [ ] HSV color flash reward detector (faster than OCR)
- [ ] `calibrate_rewards.py` interactive tuning tool
- [ ] Auto-requeue when server kicks (image template matching)
- [ ] Locked graphics settings validator

**Success metric:** Reward detection latency < 16ms (1 frame at 60Hz).

---

## Milestone 2 — Aim & Tracking (Week 5-8)

**Map:** Custom UEFN aim trainer (or existing Raider464-style maps)

- [ ] Expand action space: yaw + pitch control
- [ ] Reward: crosshair proximity to target (HSV bullseye detection)
- [ ] Behavior cloning warm-start from recorded human demos
- [ ] PPO instead of DQN for continuous-ish aim corrections

**Success metric:** > 40% tracking accuracy on moving target at 50m equivalent.

---

## Milestone 3 — Piece Control (Week 9-12)

**Map:** Steal My Wall! (`2191-1425-4724`)

- [ ] Add build/edit keybinds to action space
- [ ] Reward: successful piece take (UEFN Verse event flash)
- [ ] `hold_wall.py` macro integration for solo practice
- [ ] Train steal timing policy

**Success metric:** > 60% success rate on static wall steal scenario.

---

## Milestone 4 — Edit Mechanics (Week 13-16)

- [ ] Edit confirm action in action space
- [ ] Reward: edit completion flash
- [ ] Curriculum: simple wall edit → cone edit → triple edit rhythm

**Success metric:** Complete simple edit course in < 30 seconds.

---

## Milestone 5 — 1v1 Micro (Week 17-24)

**Map:** Custom UEFN 1v1 box fight arena

- [ ] Combined policy: aim + build + edit
- [ ] Opponent: scripted bot or second agent (self-play)
- [ ] Reward: damage dealt, tags, piece control advantage

**Success metric:** Win rate > 50% against scripted intermediate bot.

---

## Milestone 6 — FNCS Skill Composite (Month 6+)

- [ ] Multi-skill policy composition (options framework or hierarchical RL)
- [ ] Evaluate on Raider's Interactive Mechanics Map benchmarks
- [ ] Latency optimization: inference < 8ms on RTX 3060
- [ ] Publish benchmark results + demo videos

**Success metric:** Match human Platinum-level performance on 3+ isolated skill drills.

---

## Techniques Summary

| Technique | When to use | Library |
|---|---|---|
| Screen capture | Always (no API access) | `dxcam` |
| Virtual gamepad | Camera look | `vgamepad` |
| OCR rewards | HUD text events (SCORE, ELIMINATED) | `easyocr` |
| HSV rewards | UEFN color flashes | `opencv-python` |
| YOLO detection | Player/enemy bounding boxes (Phase 5+) | `ultralytics` |
| DQN | Simple discrete actions, proof of concept | `stable-baselines3` |
| PPO | Complex action spaces, stable training | `stable-baselines3` |
| Behavior cloning | Warm-start from human demos | `imitation` or custom |
| Frame stacking | Temporal velocity context | `VecFrameStack` |
| Curriculum learning | Progressive skill difficulty | Custom stage config |
| Self-play | 1v1 improvement | Two env instances |
| TensorBoard | Training monitoring | `tensorboard` |

---

## UEFN Map Registry

| Name | Code | Skill | Source |
|---|---|---|---|
| ScrimBrain Race Example | `7340-6949-212` | Navigation / race | ScrimBrain |
| Steal My Wall! | `2191-1425-4724` | Piece control | ScrimBrain |
| TBD Aim Trainer | — | Aim tracking | Custom build needed |
| TBD Edit Course | — | Edit speed | Custom build needed |
| TBD 1v1 Arena | — | Box fighting | Custom build needed |

Custom UEFN maps with Verse reward scripts are the highest-leverage investment after Milestone 1.