# The Research Gap — and How FNCS-Agent Fills It

## What Exists Today

| Project | What it proves | Where it stops |
|---|---|---|
| [ScrimBrain](https://github.com/wkwan/ScrimBrain) | Screen-capture DQN can learn a race course | 3 actions, 1 skill, OCR rewards, no public curriculum |
| [BuildBot](https://github.com/johanfortus/BuildBot) | PPO + BC + HSV flashes work in UEFN | Academic scope, limited docs, no inference tooling |
| [OpenAI VPT](https://github.com/openai/video-pre-training) | Foundation models from 70k hours of Minecraft video | Different game, massive data requirement, not real-time |
| [MineStudio](https://craftjarvis.github.io/MineStudio/) | End-to-end Minecraft agent benchmark suite | Minecraft only, not FPS mechanics |
| Epic's in-game bots | NPC opponents in BR | Closed source, not trainable, not FNCS-level |

**Nobody has published an open, iterative, multi-skill Fortnite agent that progresses from basic navigation to competitive micro-mechanics.**

That is the gap. FNCS-Agent exists to become it.

---

## Why It's Hard (The Real Barriers)

1. **Sparse rewards** — FNCS skills (piece takes, edit resets, aim flicks) have delayed, noisy feedback. Pure RL from pixels alone fails without shaping.
2. **Huge action space** — Build + edit + aim + movement = combinatorial explosion. ScrimBrain uses 3 actions; FNCS needs 50+.
3. **Sample inefficiency** — Training on a single PC at 60 FPS caps you at ~5M frames/week. Pro players have 10,000+ hours of embodied skill.
4. **No game API** — Screen capture only. Every reward must be reverse-engineered from pixels or UEFN Verse scripts.
5. **Latency budget** — Inference must be < 8ms. OCR takes 50-200ms. Architecture must evolve past OCR.
6. **Distribution shift** — Graphics settings, skins, map updates break CV pipelines constantly.

---

## Our Innovation Stack

FNCS-Agent combines every viable technique from 2024–2026 research into one iterative pipeline:

### Tier 1 — Foundation (Milestone 0-1, now)

| Technique | Source | Why |
|---|---|---|
| Screen capture RL | ScrimBrain, SerpentAI | No API needed — works on any game |
| PPO / DQN | Stable-Baselines3 | Proven baselines for discrete visuomotor control |
| Frame stacking | Mnih et al. (DQN Atari) | Temporal velocity context from pixels |
| Virtual gamepad input | ScrimBrain | Smooth camera vs. mouse teleport |
| HSV reward flashes | BuildBot | 16ms detection vs. 200ms OCR |
| YAML skill configs | FNCS-Agent (new) | Reproducible per-drill experiments |

### Tier 2 — Sample Efficiency (Milestone 2-3)

| Technique | Source | Why |
|---|---|---|
| **Teacher → Student → RL** | [Bootstrap RL+IL (arXiv:2403.12203)](https://arxiv.org/abs/2403.12203) | RL with privileged info trains teacher; IL distills to vision student; RL fine-tunes. Proven on agile drone racing. |
| **Behavior cloning warm-start** | VPT, BuildBot | Human demos collapse exploration space — agent starts competent, not random |
| **Video Pre-Training (VPT)** | [OpenAI VPT](https://openai.com/index/vpt/) | Pre-train inverse dynamics model on unlabeled Fortnite Twitch VODs, then RL fine-tune on specific skills |
| **DAgger** | Ross et al. | Iterative BC — collect demos on agent's own state distribution to fix covariate shift |
| **Curriculum learning** | Custom stage configs | Race → aim → piece control → edits → 1v1, each unlocking the next |

### Tier 3 — Perception Upgrade (Milestone 3-4)

| Technique | Source | Why |
|---|---|---|
| **YOLOv8 player detection** | Ultralytics | Bounding boxes for aim rewards — "is crosshair on target?" |
| **SAM / segment anything** | Meta | Isolate opponent hitboxes from cluttered backgrounds |
| **Optical flow** | RAFT, OpenCV | Detect movement direction without full object detection |
| **UEFN Verse reward API** | BuildBot pattern | Deterministic color flashes — gold standard for reward signal |
| **Multi-resolution observations** | FNCS-Agent (new) | Full frame for rewards, cropped center for aim, minimap for positioning |

### Tier 4 — Advanced RL (Milestone 4-5)

| Technique | Source | Why |
|---|---|---|
| **DreamerV3 world model** | [Hafner et al.](https://arxiv.org/abs/2502.19902) | Learn game dynamics in latent space — plan ahead for piece takes and rotations |
| **Hierarchical RL (options)** | Sutton / Bacon | High-level "box fight" option selects low-level "wall take" / "edit" sub-policies |
| **Self-play** | OpenAI Five, AlphaStar | Two agents in 1v1 UEFN arena — emergent strategies without human demos |
| **Population-Based Training** | DeepMind | Hyperparameter evolution across parallel training runs |
| **RND curiosity** | Burda et al. | Intrinsic motivation when sparse rewards stall exploration |

### Tier 5 — Frontier (Milestone 6+, research edge)

| Technique | Source | Why |
|---|---|---|
| **ProPS (Prompted Policy Search)** | [NeurIPS 2025](https://props-llm.github.io/) | LLM reasons about reward trends + FNCS domain knowledge to propose policy updates |
| **GRPO fine-tuning** | DeepSeek-R1 pattern | Fine-tune lightweight models on policy search from Fortnite task data |
| **VLM observation encoder** | GPT-4V / Gemini | Replace CNN with pretrained vision-language features — "I see an opponent peeking left" |
| **Optimus-2 (GOAP)** | [CVPR 2025](https://openaccess.thecvf.com/content/CVPR2025/papers/Li_Optimus-2_Multimodal_Minecraft_Agent_with_Goal-Observation-Action_Conditioned_Policy_CVPR_2025_paper.pdf) | Goal-conditioned policies: "take wall" → observation → action, modular and interpretable |
| **MineWorld (world model)** | Minecraft world model | Predict next frame → plan edits/builds before executing |

---

## The FNCS-Agent Training Pipeline (Full Vision)

```
Phase A: DATA
  ├── Record your gameplay demos (fnxs record)
  ├── Scrape FNCS VOD frames (Twitch/YouTube, unlabeled)
  └── UEFN Verse scripts emit reward flashes

Phase B: PRE-TRAIN
  ├── VPT-style inverse dynamics on unlabeled video
  ├── Behavior cloning on human demos
  └── Teacher policy with privileged rewards (debug overlays)

Phase C: RL FINE-TUNE
  ├── PPO with curriculum stages (race → aim → piece → edit → 1v1)
  ├── DreamerV3 world model for planning-heavy skills
  └── Self-play in 1v1 arena

Phase D: EVALUATE
  ├── Per-skill benchmarks (time, accuracy, consistency)
  ├── Compare against ScrimBrain baseline
  └── Publish results + checkpoints to GitHub
```

---

## Measurable "Gap Closed" Criteria

| Milestone | Gap status | Evidence |
|---|---|---|
| 0: Race agent matches ScrimBrain | Partially closed | Checkpoint + reward curve on GitHub |
| 1: Sub-16ms reward detection | Perception gap narrowed | HSV benchmark logs |
| 2: Aim tracking > 40% | First novel contribution | No prior open-source result |
| 3: Piece control > 60% | First novel contribution | Steal My Wall benchmark |
| 4: Edit course completion | First novel contribution | Custom UEFN map + video |
| 5: 1v1 vs scripted bot > 50% | Major gap closed | No open-source equivalent exists |
| 6: Multi-skill composite | **Gap fully closed** | First open FNCS-skill research platform |

---

## What Makes Us Different From Just Forking ScrimBrain

1. **Open curriculum** — not one demo, a progression path with benchmarks
2. **Modular reward stack** — swap OCR → HSV → YOLO per skill without rewriting env
3. **BC → RL pipeline** — demos-first, not random exploration
4. **Documented iteration** — every experiment logged, every failure published
5. **Community maps** — UEFN map registry anyone can contribute to
6. **Frontier techniques** — world models, VLMs, LLM-guided search integrated as they mature

**The goal is not to cheat in FNCS. The goal is to be the first open research project that proves FNCS-level micro-skills can be learned from pixels alone — and publish everything.**