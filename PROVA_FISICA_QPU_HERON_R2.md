# Level-3 Hardware Execution Receipts (IBM Quantum Heron r2)
**Project:** `qiskit-neat-fold` (`v0.1.1`) | **Date:** 2026-11-28

![Empirical Proof — 90-Circuit Deltakit Pilot & 156-Qubit IBM Heron r2 QPU](docs/visuals/qec_preflight_heron_r2_proof.gif)

---

## Receipt A — Singular Angle Folding Boundary (`RZZ(pi)` -> Local Clifford)
- **QPU Backend:** `ibm_kingston` (IBM Quantum Heron r2, 156-qubit Heavy-Hex topology)
- **Execution Channel / Primitive:** `ibm_quantum_platform` (`open-instance`) | `SamplerV2`
- **Job ID:** `dc5k0umq4uuc73aadv3g`
- **Shots / Readout Mode:** `1,024` raw shots (no readout error mitigation applied)
- **Boundary Case Evaluated:** Singular rotation $\theta = \pi$ evaluated in the Hadamard superposition basis ($H^{\otimes 2}$ preparation and measurement).
- **Compiled Target Circuit Profile:** 0 two-qubit entangling gates, circuit depth = 2 (`{'x': 2, 'measure': 2, 'barrier': 1}`).
- **Observed Bitstring Distribution ($N = 1,024$ shots):**
  - **`11` (target computational state):** **982 counts (95.90%)**
  - **`01` (single-bit residual error):** 26 counts (2.54%)
  - **`10` (single-bit residual error):** 16 counts (1.56%)
  - **`00` (identity / no-rotation reference):** 0 counts (0.00%)
- **Level-3 Empirical Scope:** Confirms computational-basis target projection of **95.90%** (`982/1,024` shots) without two-qubit entangling operations on the compiled circuit for this specific backend, calibration window, and input instance.

---

## Receipt B — Two-Round QEC Stabilizer Syndrome A/B Pre-Flight Validation
- **QPU Backend:** `ibm_kingston` (IBM Quantum Heron r2, 156-qubit Heavy-Hex topology)
- **Execution Channel / Primitive:** `ibm_quantum_platform` (`open-instance`) | `SamplerV2`
- **Job ID:** `dc5o8c6q4uuc73aajg9g` (`3 s` QPU charge time, `0.037436 RU` total across 2 batched PUBs)
- **Shots / Readout Mode:** `1,024` raw shots per PUB (no readout error mitigation applied)
- **Experiment Design:** Hardware A/B comparison of two 3-qubit ($2$ data + $1$ syndrome ancilla) two-round $Z_0 Z_2$ stabilizer syndrome-extraction circuits compiled onto physical `CZ` couplers:
  1. **PUB 0 (Valid QEC Syndrome Circuit — Pre-Flight `PASS` in `6.63 ms` at `0.0 RU`):** Includes mid-circuit ancilla `reset` between rounds (`ISA ops`: `{'rz': 8, 'sx': 4, 'cz': 4, 'measure': 4, 'reset': 1}`, depth = `19`).
     - **Quiet syndrome `00` rate:** **1,005 / 1,024 shots (98.14%)** (`syn_counts`: `{'00': 1005, '01': 11, '10': 4, '11': 4}`).
     - **Detector defect trigger rates:** $D_1 = \mathbf{1.46\%}$, $D_2 = \mathbf{1.46\%}$; logical $Z_0$ data survival = **99.51%**.
  2. **PUB 1 (Corrupted Syndrome Circuit — Pre-Flight `BLOCKED: NON_DETERMINISTIC_DETECTOR` in `2.34 ms` at `0.0 RU`):** Missing mid-circuit reset plus basis-mismatched ancilla Hadamard (`ISA ops`: `{'rz': 6, 'cz': 4, 'measure': 4, 'sx': 3}`, depth = `15`).
     - **Quiet syndrome `00` rate:** **472 / 1,024 shots (46.09%)** vs **`11` syndrome flips: 517 / 1,024 shots (50.49%)** (`syn_counts`: `{'00': 472, '11': 517, '01': 25, '10': 10}`).
     - **Detector defect trigger rate:** $D_1 = \mathbf{52.93\%}$ (random coin-flip syndrome corruption, despite data-qubit $Z_0$ readout remaining at `99.61%`).
- **Level-3 Empirical Scope:** Demonstrates on superconducting hardware why static noiseless stabilizer pre-flight verification (`0.0 RU`, `< 7 ms`) is essential prior to QPU dispatch: data-qubit bitstrings alone can appear uncorrupted (`99.61%`) while the syndrome stream feeding the QEC decoder is completely randomized (`52.93%` defect rate).
