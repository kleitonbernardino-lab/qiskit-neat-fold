# Evidence Manifest — Unitary Foundation Microgrant

## Scope & Scientific Alignment
- **Project:** `qiskit-neat-fold` (`v0.1.0`)
- **Core Capabilities:**
  - Exact analytical folding of bound $R_{ZZ}(\theta)$ angles to $(0, \pi/2]$ without spurious `GlobalPhaseGate` nodes.
  - Pre-dispatch static Clifford group membership check and first-order heuristic attenuation/RU cost proxy.
  - Local policy validation for error-mitigation option dictionaries (`InspectionReport` separating hard conflicts from non-blocking advisories).
- **Verification:** Automated test suite verifying unitary equivalence (including singular points $\pm\pi, \pm 3\pi, \pm 2\pi$ and $\pi \pm 10^{-9}$ neighborhoods), strict numeric/boolean input validation, and API/library single-source consistency.
### Level-3 Hardware Execution Record (PROVA_FISICA_QPU_HERON_R2.md)
- **Backend / Job ID:** `ibm_kingston` (Heron r2, 156 qubits) | `SamplerV2` Job `dc5k0umq4uuc73aadv3g` (2026-11-28, 1,024 raw shots, no readout mitigation).
- **Observed Outcome (Singular Boundary $\theta = \pi$):** Compiled target circuit with 0 two-qubit gates (depth = 2) yielded **982/1,024 (95.90%)** in target `|11\rangle` and **0/1,024 (0.00%)** in `|00\rangle` (Level-3 hardware observation for this specific backend and calibration window).