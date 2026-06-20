"""Tests for configuration loading."""

from pathlib import Path

from fnxs.env.config import load_skill_config


def test_load_race_config():
    config_path = Path(__file__).parent.parent / "config" / "skills" / "race.yaml"
    cfg = load_skill_config(config_path)
    assert cfg.name == "race"
    assert cfg.map_code == "7340-6949-212"
    assert cfg.algorithm == "dqn"
    assert cfg.frame_stack == 4
    assert cfg.capture.resize_factor == 8
    assert cfg.reward.type == "ocr"
    assert cfg.episode.max_steps == 5000


def test_observation_dimensions():
    config_path = Path(__file__).parent.parent / "config" / "skills" / "race.yaml"
    cfg = load_skill_config(config_path)
    h = cfg.capture.height // cfg.capture.resize_factor
    w = cfg.capture.width // cfg.capture.resize_factor
    assert h == 135
    assert w == 240