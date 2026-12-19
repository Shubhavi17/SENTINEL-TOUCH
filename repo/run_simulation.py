"""Run the synthetic evaluation: four decision rules + AND-fusion noise stress test.

    python run_simulation.py                # writes CSVs to results/
    python run_simulation.py --seed 1 --n 5000
"""
import argparse, csv, os
import numpy as np
from sentinel_touch import apply_rules, generate, metrics
from sentinel_touch.generator import SEED, N, SCENARIOS

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, default=SEED); ap.add_argument("--n", type=int, default=N); ap.add_argument("--out", default="results")
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)

data = generate(a.seed, a.n)
d, s, m, y = data["d"], data["s"], data["m"], data["y"]
print(f"N = {a.n}, seed = {a.seed}, positives = {int(y.sum())}, negatives = {int((1 - y).sum())}")

with open(f"{a.out}/dataset.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["scenario", "touch_duration_s", "touch_strength", "peak_motion_g", "label"])
    for i in range(a.n): w.writerow([SCENARIOS[data["scenario"][i]], f"{d[i]:.4f}", f"{s[i]:.4f}", f"{m[i]:.4f}", y[i]])

rows = []
print(f"{'Method':<12}{'TP':>5}{'TN':>6}{'FP':>5}{'FN':>5}{'Prec%':>8}{'Rec%':>8}{'F1%':>8}{'FPR%':>8}")
for name, pred in apply_rules(d, s, m).items():
    r = metrics(y, pred); rows.append([name, r["TP"], r["TN"], r["FP"], r["FN"], *(round(100 * r[k], 2) for k in ("precision", "recall", "f1", "fpr"))])
    print(f"{name:<12}{r['TP']:>5}{r['TN']:>6}{r['FP']:>5}{r['FN']:>5}{rows[-1][5]:>8}{rows[-1][6]:>8}{rows[-1][7]:>8}{rows[-1][8]:>8}")
with open(f"{a.out}/performance.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["method", "TP", "TN", "FP", "FN", "precision_pct", "recall_pct", "f1_pct", "fpr_pct"]); w.writerows(rows)

noise_rows = []
for sd in (0.0, 0.2, 0.4, 0.6, 0.8):
    rng = np.random.default_rng(a.seed + 1)
    d2, m2 = np.maximum(d + rng.normal(0, sd, a.n), 0), np.maximum(m + rng.normal(0, sd, a.n), 0)
    r = metrics(y, apply_rules(d2, s, m2)["AND fusion"])
    noise_rows.append([sd, r["TP"], r["TN"], r["FP"], r["FN"], *(round(100 * r[k], 2) for k in ("precision", "recall", "f1", "fpr"))])
with open(f"{a.out}/noise_sensitivity.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["noise_sd", "TP", "TN", "FP", "FN", "precision_pct", "recall_pct", "f1_pct", "fpr_pct"]); w.writerows(noise_rows)
print("\nAND fusion under added noise (SD, F1%):", [(r[0], r[7]) for r in noise_rows])
print(f"CSV files written to {a.out}/")
