# Evidence Manifest — Unitary Foundation Microgrant

![Empirical Proof — 90-Circuit QEC Pilot & 156-Qubit IBM Heron r2 QPU](../../docs/visuals/qec_preflight_heron_r2_proof.gif)

## Scope & Scientific Alignment
- **Project:** `qiskit-neat-fold` (`v0.1.1`, MIT License) | Pitch Video (`109 s`): [`docs/video/qiskit_neat_fold_pitch_2min.mp4`](../../docs/video/qiskit_neat_fold_pitch_2min.mp4)
- **Core Capabilities:**
  - Exact analytical folding of bound $R_{ZZ}(\theta)$ angles to $(0, \pi/2]$ via IEEE-754 `math.remainder` with exact scalar `dag.global_phase` tracking (supporting symbolic `ParameterExpression` circuits and `.control()` composition without spurious `GlobalPhaseGate` nodes).
  - Pre-dispatch static Clifford group membership check and first-order heuristic attenuation/RU cost proxy (`NeatCliffordPreflight`).
  - Local policy validation for error-mitigation option dictionaries (`MitigationConflictDetector` / `InspectionReport` separating hard conflicts from non-blocking advisories).
- **Verification:** `28/28` automated `pytest` unit tests passing (`-W error`, zero warnings) verifying unitary equivalence across singular points ($\pm\pi, \pm 3\pi, \pm 2\pi$ and $\pi \pm 10^{-9}$ neighborhoods), strict numeric/boolean/HTTP input validation, and API/library single-source consistency.

## Level-3 Hardware Execution Records (`PROVA_FISICA_QPU_HERON_R2.md`)
- **Singular Boundary Folding Proof (`ibm_kingston`, Heron r2, 156 qubits | `SamplerV2` Job `dc5k0umq4uuc73aadv3g`, `1,024` raw shots, no readout mitigation):**
  - Compiled target circuit at $\theta = \pi$ with 0 two-qubit gates (depth = 2) yielded **982/1,024 (95.90%)** in target `|11\rangle` and **0/1,024 (0.00%)** in `|00\rangle`.
- **Two-Round Stabilizer Syndrome A/B Hardware Proof (`ibm_kingston` | `SamplerV2` Job `dc5o8c6q4uuc73aajg9g`, `0.037436 RU`, `1,024` raw shots/PUB):**
  - **PUB 0 (Valid 2-round $Z$-stabilizer circuit with 4 physical `CZ` gates + mid-circuit `reset`, pre-flight `PASS` in `6.63 ms`):** **1,005/1,024 (98.14%)** quiet syndrome `00` (`1.46%` $D_1$ defect rate).
  - **PUB 1 (Corrupted syndrome circuit caught in `2.34 ms` at `0.0 RU`):** Collapsed to **472/1,024 (46.09%)** `00` and **52.93%** $D_1$ defect rate on physical hardware.
