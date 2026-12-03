# Evidence Manifest — Unitary Foundation Microgrant

![Empirical Proof — QEC Pre-Flight & 156-Qubit IBM Heron r2 QPU](../../docs/visuals/qec_preflight_heron_r2_proof.gif)

## Scope & Scientific Alignment
- **Project:** `qiskit-neat-fold` (`v0.2.0`, MIT License) | Live Inspector: https://qiskit-neat-fold.vercel.app | Pre-Signed Receipt API: https://qiskit-neat-fold.vercel.app/api/receipt | Pitch Video (`109 s`): [`docs/video/qiskit_neat_fold_pitch_2min.mp4`](../../docs/video/qiskit_neat_fold_pitch_2min.mp4)
- **Month 1 Core (Already Open-Source under MIT):**
  - Exact analytical folding of bound $R_{ZZ}(\theta)$ angles to $(0, \pi/2]$ via IEEE-754 `math.remainder` with exact scalar `dag.global_phase` tracking (supporting symbolic `ParameterExpression` circuits and `.control()` composition without spurious `GlobalPhaseGate` nodes).
  - Pre-dispatch static Clifford group membership check and first-order heuristic attenuation/RU cost proxy (`NeatCliffordPreflight`) with selectable public IBM Heron r2 calibration presets (`HERON_R2_CALIBRATION_PRESETS`: `ibm_kingston`, `ibm_kingston_best_edge`, `ibm_marrakesh` via `from_preset()`) and custom rates (`from_backend_rates()`).
  - Local policy validation for error-mitigation option dictionaries (`MitigationConflictDetector` / `InspectionReport` separating hard conflicts from non-blocking advisories).
  - Pre-signed SHA-256 hardware receipt (`docs/receipts/ibm_kingston_dc5o8c6q4uuc73aajg9g.json`, SHA-256 `51ba0a579b5675ed1ec55ac1f228106d2c51562207f839aa5cde01d609881088`) and deterministic SVG charts served via `/api/receipt` and `/docs/receipts/*.svg`.
- **Months 2–3 Grant Milestones (Funded Roadmap):**
  - Live IBM Quantum calibration CSV ingestion, multi-angle coupling-map-aware folding, extended backend calibration benchmark suite across `ibm_kingston` / `ibm_marrakesh` / `ibm_fez`, and PyPI package publication.
- **Verification:** `31/31` automated `pytest` unit and WSGI integration tests passing (`-W error`, zero warnings) in GitHub Actions CI, covering unitary equivalence across singular points ($\pm\pi, \pm 3\pi, \pm 2\pi$ and $\pi \pm 10^{-9}$ neighborhoods), strict numeric/boolean/preset/HTTP validation, receipt SHA-256 integrity, and API/library single-source consistency.

## Level-3 Hardware Execution Records (`PROVA_FISICA_QPU_HERON_R2.md`)
All hardware numbers below are self-reported single-window runs on `ibm_kingston` (IBM Quantum Heron r2, 156-qubit Heavy-Hex topology, `open-instance`, `SamplerV2`, `1,024` raw shots/PUB, no readout error mitigation) with two-sided Wilson 95% binomial confidence intervals:

- **Receipt A — Singular Boundary Folding (`SamplerV2` Job `dc5k0umq4uuc73aadv3g`, `1,024` raw shots):**
  - Compiled target circuit at $\theta = \pi$ with 0 two-qubit gates (depth = 2) yielded **982/1,024 (95.90%, Wilson 95% CI `[94.50%, 96.95%]`)** in target `|11\rangle` and **0/1,024 (0.00%)** in `|00\rangle`.
- **Receipt B — Two-Round Stabilizer Syndrome A/B Pre-Flight (`SamplerV2` Job `dc5o8c6q4uuc73aajg9g`, `0.037436 RU`, `1,024` raw shots/PUB):**
  - **PUB 0 (Valid 2-round $Z$-stabilizer circuit with 4 physical `CZ` gates + mid-circuit `reset`, pre-flight `PASS` in `6.63 ms` at `0.0 RU`):** **1,005/1,024 (98.14%, Wilson 95% CI `[97.12%, 98.81%]`)** quiet syndrome `00` (`1.46%` $D_1$ defect rate, `99.51%` logical $Z_0$ survival).
  - **PUB 1 (Corrupted syndrome circuit — missing reset + basis-mismatched ancilla, blocked in `2.34 ms` at `0.0 RU`):** Collapsed to **472/1,024 (46.09%, Wilson 95% CI `[43.06%, 49.16%]`)** `00` and **517/1,024 (50.49%, Wilson 95% CI `[47.43%, 53.54%]`)** `11` (**52.93%** $D_1$ defect rate, Wilson 95% CI `[49.87%, 55.97%]`).
- **Scope Boundary:** These hardware runs verify the specific compiled boundary and two-round stabilizer circuits executed in that calibration window; they do not claim universal hardware accuracy across arbitrary circuit families or noise regimes.
