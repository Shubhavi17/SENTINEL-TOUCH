# Hardware

> Status: **prototype partially assembled, untested.** No physical sensor data exist yet. Sensor models and sampling rates are to be documented before any hardware claim is made.

| Module | Role | Status |
|---|---|---|
| Capacitive touch electrodes (textile) | core: contact duration and strength | planned / partially assembled |
| IMU (3-axis accelerometer + gyroscope) | core: peak motion magnitude | planned / partially assembled |
| ESP32-class microcontroller | acquisition, quality gate, rules, wireless uplink | partially assembled, untested |
| EDA/GSR, HRV (pulse), GPS | optional context, enabled only if quality checks pass | proposed, unverified |
| IoT gateway + cloud notification | alert delivery, retries, acknowledgement | proposed |

## Bench-validation checklist (before any child-involved study)
- [ ] Document sensor models, electrode placement, baseline calibration and onset/offset rule
- [ ] Log timestamps, missingness, saturation and staleness; verify the UNKNOWN state
- [ ] Select thresholds on measured data (current ones are illustrative)
- [ ] Measure detection latency and delivery latency separately
- [ ] Consenting-adult tests with harmless predefined scenarios
