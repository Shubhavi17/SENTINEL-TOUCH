"""The four deterministic decision rules (Eq. 1-4 of the paper).

d = touch duration (s), s = normalized touch strength, m = peak motion (g-equivalent).
The thresholds are ILLUSTRATIVE: not optimized, not calibrated on physical sensors.
"""
import numpy as np

TAU_D, TAU_S, TAU_M = 2.0, 0.45, 1.9


def d_touch(d, s):
    return (np.asarray(d) >= TAU_D) & (np.asarray(s) >= TAU_S)


def d_motion(m):
    return np.asarray(m) >= TAU_M


def d_and(d, s, m):
    return d_touch(d, s) & d_motion(m)


def d_or(d, s, m):
    return d_touch(d, s) | d_motion(m)


def apply_rules(d, s, m):
    """Return all four rule outputs as boolean arrays."""
    touch, motion = d_touch(d, s), d_motion(m)
    return {"touch-only": touch, "motion-only": motion, "AND fusion": touch & motion, "OR fusion": touch | motion}
