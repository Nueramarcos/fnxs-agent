"""Virtual Xbox 360 gamepad for smooth camera control."""

from __future__ import annotations

_vg = None


def _get_vgamepad():
    global _vg
    if _vg is None:
        try:
            import vgamepad as vg
            _vg = vg
        except ImportError as e:
            raise ImportError("vgamepad is required. Install with: pip install vgamepad") from e
        except Exception as e:
            raise RuntimeError(
                "ViGEmBus driver not found. Run scripts/install-vigem.ps1 as Administrator, then reboot."
            ) from e
    return _vg


class GamepadController:
    """Maps discrete yaw indices to right-stick values."""

    YAW_MAP = {
        0: 1.0,   # look right
        1: 0.0,   # center
        2: -1.0,  # look left
    }

    PITCH_MAP = {
        0: 0.0,   # center
        1: 0.5,   # look up
        2: -0.5,  # look down
    }

    def __init__(self):
        vg = _get_vgamepad()
        self._pad = vg.VX360Gamepad()

    def set_look(self, yaw_idx: int = 1, pitch_idx: int = 0) -> None:
        x = self.YAW_MAP.get(yaw_idx, 0.0)
        y = self.PITCH_MAP.get(pitch_idx, 0.0)
        self._pad.right_joystick_float(x_value_float=x, y_value_float=y)
        self._pad.update()

    def reset(self) -> None:
        self._pad.reset()
        self._pad.update()