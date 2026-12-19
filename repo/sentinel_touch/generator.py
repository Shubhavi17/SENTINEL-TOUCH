"""Reproducible synthetic event generator (Table III of the paper).

Labels come from the SCENARIO identity, never from the detector thresholds.
Scenario counts for seed 20261025 / N = 2400 match the paper exactly
(729, 484, 353, 340, 290, 204 -> 494 positive, 1906 negative).
"""
import numpy as np

SEED, N = 20261025, 2400
SCENARIOS = ["ordinary_motion", "brief_contact", "prolonged_contact", "abrupt_motion", "combined_event", "noisy_combined"]
PROBS = np.array([0.30, 0.20, 0.15, 0.15, 0.12, 0.08])
MU_D = np.array([0.18, 0.70, 3.70, 0.30, 3.80, 2.90]); SD_D = np.array([0.12, 0.35, 1.10, 0.22, 1.10, 1.50])
MU_S = np.array([0.08, 0.65, 0.75, 0.18, 0.78, 0.60]); SD_S = np.array([0.07, 0.20, 0.15, 0.15, 0.16, 0.25])
MU_M = np.array([0.95, 1.05, 1.05, 2.65, 2.75, 2.20]); SD_M = np.array([0.22, 0.32, 0.32, 0.62, 0.60, 0.85])
POSITIVE = (4, 5)  # combined_event, noisy_combined


def generate(seed=SEED, n=N, touch_noise=0.24, motion_noise=0.16):
    rng = np.random.default_rng(seed)
    idx = rng.choice(6, size=n, p=PROBS)
    d = rng.normal(MU_D[idx], SD_D[idx])
    s = np.clip(rng.normal(MU_S[idx], SD_S[idx]), 0, 1)
    m = rng.normal(MU_M[idx], SD_M[idx])
    d = np.maximum(d + rng.normal(0, touch_noise, n), 0)
    m = np.maximum(m + rng.normal(0, motion_noise, n), 0)
    y = np.isin(idx, POSITIVE).astype(int)
    return {"scenario": idx, "d": d, "s": s, "m": m, "y": y}
