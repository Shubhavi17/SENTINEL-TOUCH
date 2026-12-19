# Architecture notes

Four layers: **sensing** (touch, IMU; optional EDA/GSR, HRV, GPS) → **processing** (quality checks and timestamping, feature extraction, windowed statistics) → **decision** (Boolean AND/OR fusion *evaluated*; quality-aware weighted fusion *proposed only*; event de-duplication) → **communication** (IoT gateway and cloud → caregiver alert review).

| Diagram | File |
|---|---|
| Architecture | ![](figures/arch.png) |
| Sensor processing and decision-fusion workflow | ![](figures/flow.png) |
| Use case | ![](figures/usecase.png) |
| Class | ![](figures/class.png) |
| Sequence | ![](figures/seq.png) |
| ER (conceptual) | ![](figures/er.png) |
| DFD level 0 | ![](figures/dfd0.png) |
| DFD level 1 | ![](figures/dfd1.png) |

Quality-aware score (proposed): `S(W) = sum_j v_j w_j z_j / sum_j v_j w_j`; output `ALERT` if `S >= tau` and gates pass, `NO-ALERT` if valid evidence `< tau`, `UNKNOWN` if no modality passes quality checks.
