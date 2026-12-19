# Sentinel-Touch

**A multisensor IoT wearable architecture for child-safety alert support** (smart-textile touch + motion sensing, transparent decision-level fusion, caregiver notification).

[![CI](https://github.com/poojasen05/SENTINEL-TOUCH/actions/workflows/ci.yml/badge.svg)](https://github.com/poojasen05/SENTINEL-TOUCH/actions/workflows/ci.yml)
![python](https://img.shields.io/badge/python-3.9%2B-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![status](https://img.shields.io/badge/status-synthetic%20evaluation%20only-orange)

> **Read this first.** Every number in this repository comes from a **synthetic** benchmark. No physical sensor data were collected, the hardware prototype is partially assembled and untested, and **no real-world detection capability or child-safety efficacy is claimed.** The system produces *alert candidates for human review*; it never determines that abuse has occurred.

Project Work Phase 1 (Review 2) · Department of Computer Science and Engineering · Saveetha Engineering College, Chennai

## Why

A single sensor is ambiguous: an accelerometer registers play as readily as danger, capacitive touch shows contact but not its meaning, and electrodermal activity responds to exertion as well as distress. Fusing uncertain signals does not remove the ambiguity, it changes the *kind* of errors. This project designs a modular wearable-to-caregiver architecture and makes the **false-alert vs. missed-event trade-off** of simple fusion rules explicit and reproducible.

## System workflow

```mermaid
flowchart LR
    A[Capacitive touch<br/>textile electrodes] --> Q
    B[IMU<br/>accel + gyro] --> Q
    O[Optional: EDA/GSR, HRV, GPS] -.-> Q
    Q[Quality gate<br/>timestamp, missing, saturation, staleness] -->|invalid| U([UNKNOWN])
    Q --> F[Feature extraction<br/>duration, strength, peak motion]
    F --> DT[Touch detector<br/>d >= 2.0 s and s >= 0.45]
    F --> DM[Motion detector<br/>m >= 1.9 g]
    DT --> X{AND / OR<br/>fusion}
    DM --> X
    X --> D[Event de-duplication]
    D --> G[IoT gateway + cloud]
    G --> C([Caregiver reviews alert candidate])
    C -.->|acknowledge| G
```

![architecture](docs/figures/arch.png)

More diagrams (ER, DFD level 0/1, use case, class, sequence) are in [`docs/figures`](docs/figures) and [`docs/architecture.md`](docs/architecture.md).

## Decision rules

| Rule | Fires when | Behaviour |
|---|---|---|
| Touch-only | `d >= 2.0 s` and `s >= 0.45` | flags prolonged, firm contact; misses brief/light touch |
| Motion-only | `m >= 1.9 g` | flags impacts; also fires on vigorous play |
| **AND fusion** | both detectors fire | conservative: few false alerts, more missed events |
| **OR fusion** | either detector fires | permissive: high recall, many false alerts |

Thresholds are illustrative, not optimized, not calibrated on hardware. A *quality-aware weighted fusion* (`ALERT / NO-ALERT / UNKNOWN`) is proposed in [`sentinel_touch/fusion.py`](sentinel_touch/fusion.py) but **not evaluated**.

## Quick start

```bash
git clone https://github.com/poojasen05/SENTINEL-TOUCH.git
cd SENTINEL-TOUCH
pip install -r requirements.txt
python -m pytest -q            # unit tests: decision logic, reproducibility, fusion
python run_simulation.py       # evaluates the four rules + noise test -> results/*.csv
python scripts/make_figures.py # regenerates docs/figures
```

## Results

### Reported in the paper / report (N = 2,400, seed 20261025, original script)

| Method | TP | TN | FP | FN | Precision % | Recall % | F1 % | FPR % |
|---|---|---|---|---|---|---|---|---|
| Touch-only | 363 | 1571 | 335 | 131 | 52.01 | 73.48 | 60.91 | 17.58 |
| Motion-only | 381 | 1588 | 318 | 113 | 54.51 | 77.13 | 63.87 | 16.68 |
| **AND fusion** | 295 | 1901 | 5 | 199 | **98.33** | 59.72 | **74.31** | 0.26 |
| **OR fusion** | 449 | 1258 | 648 | 45 | 40.93 | **90.89** | 56.44 | 34.00 |

Machine-readable copies: [`data/paper_reported/`](data/paper_reported).

![prf](docs/figures/prf.png)

### Output of `python run_simulation.py` in this repository

| Method | TP | TN | FP | FN | Precision % | Recall % | F1 % | FPR % |
|---|---|---|---|---|---|---|---|---|
| Touch-only | 375 | 1590 | 316 | 119 | 54.27 | 75.91 | 63.29 | 16.58 |
| Motion-only | 391 | 1600 | 306 | 103 | 56.10 | 79.15 | 65.66 | 16.05 |
| AND fusion | 308 | 1903 | 3 | 186 | 99.04 | 62.35 | 76.52 | 0.16 |
| OR fusion | 458 | 1287 | 619 | 36 | 42.53 | 92.71 | 58.31 | 32.48 |

> **Why the two tables differ.** `generator.py` follows the paper's specification (Table III distributions, noise σ = 0.24 s / 0.16 g, scenario labels). It reproduces the paper's scenario counts exactly (729 / 484 / 353 / 340 / 290 / 204 → 494 positive, 1,906 negative), but the random-draw order of the original `run_simulation.py` is not reproduced, so the metrics differ slightly. The qualitative result is identical: AND fusion → highest precision, OR fusion → highest recall. **If you have the original script, replace `run_simulation.py`/`generator.py` with it so the repo reproduces Table IV exactly.**

### Structural-bias disclosure
Two negative scenarios (*prolonged contact only*, *abrupt motion only*) are designed to trigger exactly one modality, so AND fusion is structurally shielded from them (they cause 642 of OR fusion's 648 false positives in the paper). The 98 % precision is therefore **not** real-world accuracy.

## Repository layout

```
sentinel_touch/        rules.py  metrics.py  generator.py  fusion.py   (library)
run_simulation.py      synthetic evaluation + noise stress test
tests/                 pytest: test cases from the report + reproducibility checks
scripts/make_figures.py  every diagram / chart in docs/figures
data/paper_reported/   Tables III, IV, V exactly as reported in the paper
results/               CSVs written by run_simulation.py
hardware/              planned components and prototype status
docs/                  paper PDF, project report (.docx), Review-2 slides, figures, architecture notes
.github/workflows/     CI: tests + simulation on every push
```

## Hardware status
Capacitive textile touch electrodes, an IMU (3-axis accelerometer + gyroscope) and an ESP32-class microcontroller are planned; the prototype is **partially assembled and untested**. See [`hardware/README.md`](hardware/README.md).

## Privacy and ethics
Alerts are candidates for human review. Pseudonymous session IDs, data minimization, no location storage without explicit consent, encrypted transit and a documented retention policy are design requirements. Any study with children requires institutional ethics approval, guardian permission and assent; bench validation with consenting adults comes first.

## Roadmap
- [ ] Controlled hardware tests with documented sensors, calibration and sampling rates
- [ ] Implement and evaluate quality-aware weighted fusion (data-driven weights/threshold)
- [ ] Measure detection latency, delivery latency and battery life
- [ ] Bench validation with consenting adults, then ethics-approved studies

## Team
**Pooja S**, **Shubhavi M** · Guide: **Ms. Sreelakshmi S, M.Tech** · Department of Computer Science and Engineering, Saveetha Engineering College, Chennai.

## License
MIT, see [`LICENSE`](LICENSE).
