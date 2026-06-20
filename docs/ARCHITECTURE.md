# Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Fortnite (UEFN Map)                         │
│  Verse scripts flash HUD colors / trigger SCORE text on events  │
└───────────────────────────┬─────────────────────────────────────┘
                            │ pixels
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  CAPTURE LAYER (dxcam)                                          │
│  1920×1080 @ 60Hz → downscale → grayscale/RGB tensor            │
└───────────────────────────┬─────────────────────────────────────┘
                            │ observation (H, W, C) × frame_stack
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  REWARD LAYER (composite)                                       │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                       │
│  │ OCR      │  │ HSV      │  │ YOLO     │  → scalar reward      │
│  │ detector │  │ detector │  │ detector │                       │
│  └──────────┘  └──────────┘  └──────────┘                       │
└───────────────────────────┬─────────────────────────────────────┘
                            │ reward, terminated, truncated
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  GYMNASIUM ENV (FortniteEnv)                                    │
│  action_space: Discrete or MultiDiscrete                        │
│  episode management, cooldowns, auto-requeue                    │
└───────────────────────────┬─────────────────────────────────────┘
                            │
              ┌─────────────┴─────────────┐
              ▼                           ▼
┌──────────────────────┐      ┌──────────────────────┐
│  TRAIN (PPO / DQN)   │      │  RUN (inference)     │
│  Stable-Baselines3   │      │  deterministic policy│
│  + TensorBoard       │      │                      │
└──────────────────────┘      └──────────────────────┘
              ▲
              │ warm-start
┌──────────────────────┐
│  BEHAVIOR CLONING    │
│  record_demo → BC    │
└──────────────────────┘
                            │ actions
                            ▼
┌─────────────────────────────────────────────────────────────────┐
│  INPUT LAYER                                                    │
│  vgamepad (camera) + pyautogui/keyboard (movement, build)       │
└─────────────────────────────────────────────────────────────────┘
```

## Module Responsibilities

### `fnxs/capture/`
- `ScreenCapture`: dxcam wrapper with configurable monitor, region, FPS cap.
- `Preprocessor`: resize, grayscale toggle, normalization.

### `fnxs/input/`
- `GamepadController`: virtual Xbox 360 pad for smooth camera movement.
- `KeyboardController`: movement keys, build binds, with hold/release tracking.

### `fnxs/rewards/`
- `OCRReward`: EasyOCR text matching (ScrimBrain-compatible).
- `ColorReward`: HSV threshold detection for UEFN flash rewards (BuildBot-style).
- `CompositeReward`: weighted sum with cooldown deduplication.

### `fnxs/env/`
- `FortniteEnv`: config-driven Gymnasium environment.
- Loads skill YAML → wires capture, rewards, actions, episode limits.

### `fnxs/agent/`
- `train.py`: PPO (default) or DQN training with checkpointing.
- `run.py`: inference loop.
- `record_demo.py`: log (obs, action) pairs for behavior cloning.

## Observation Pipeline

```
Raw frame (1920×1080×3)
    → crop center region (optional, for aim skills)
    → resize to (W/8, H/8) = (240, 135)  [ScrimBrain default]
    → stack 4 frames (temporal context for velocity)
    → feed to CNN policy (SB3 CnnPolicy)
```

## Action Space Design (Phased)

### Phase 1 — Race (ScrimBrain replica)
```
Discrete(3): 0=look_right, 1=look_center, 2=look_left
Implicit: W held always
```

### Phase 2 — Navigation
```
MultiDiscrete([3, 2, 2]): [yaw, jump, crouch]
```

### Phase 3 — Combat
```
MultiDiscrete([5, 3, 2, 2]): [yaw, pitch, shoot, ads]
```

### Phase 4 — Full Mechanics
```
MultiDiscrete([5, 3, 2, 2, 4, 2]): + [build_piece, edit_confirm]
```

## Reward Design Principles

1. **Sparse event rewards** for clear milestones (SCORE text, elimination flash).
2. **Dense shaping rewards** only in early curriculum stages (distance to target via color beacon).
3. **Cooldown gates** prevent reward farming from persistent HUD elements.
4. **UEFN Verse scripts** are the preferred reward signal source — deterministic, no OCR latency.

## Hardware Requirements

| Component | Minimum | Recommended |
|---|---|---|
| GPU | GTX 1060 6GB | RTX 3060+ (CUDA 12) |
| RAM | 16 GB | 32 GB |
| Monitor | 1920×1080 60Hz | Same (locked for CV consistency) |
| Storage | 10 GB | 50 GB (checkpoints + demos) |

## Training Loop

```python
for curriculum_stage in CURRICULUM:
    env = FortniteEnv(config=stage.config)
    if stage.bc_checkpoint:
        model = warm_start_from_bc(stage.bc_checkpoint)
    else:
        model = PPO("CnnPolicy", env)
    model.learn(total_timesteps=stage.timesteps)
    model.save(f"checkpoints/{stage.name}")
    evaluate(model, env, n_episodes=50)
    if metrics.pass_threshold:
        advance_to_next_stage()
```