"""Sentinel-Touch: decision-level fusion of touch and motion evidence (synthetic evaluation)."""
from .rules import TAU_D, TAU_S, TAU_M, d_touch, d_motion, d_and, d_or, apply_rules
from .metrics import confusion, metrics
from .generator import generate
from .fusion import fuse

__all__ = ["TAU_D", "TAU_S", "TAU_M", "d_touch", "d_motion", "d_and", "d_or", "apply_rules",
           "confusion", "metrics", "generate", "fuse"]
