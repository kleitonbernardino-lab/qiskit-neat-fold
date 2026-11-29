# Level-3 Hardware Execution Receipt (IBM Quantum Heron r2)
**Project:** `qiskit-neat-fold` | **Date:** 2026-11-28

## 1. Hardware & Execution Provenance
- **QPU Backend:** `ibm_kingston` (IBM Quantum Heron r2, 156-qubit Heavy-Hex topology)
- **Execution Channel / Primitive:** `ibm_quantum_platform` (`open-instance`) | `SamplerV2`
- **Job ID:** `dc5k0umq4uuc73aadv3g`
- **Shots / Readout Mode:** `1,024` raw shots (no readout error mitigation applied)

## 2. Boundary Case Evaluated
- **Target Boundary:** Singular rotation $\theta = \pi$ evaluated in the Hadamard superposition basis ($H^{\otimes 2}$ preparation and measurement).
- **Compiled Target Circuit Profile:** 0 two-qubit entangling gates, circuit depth = 2 (`{'x': 2, 'measure': 2, 'barrier': 1}`).

## 3. Observed Bitstring Distribution ($N = 1,024$ shots)
- **`11` (target computational state):** **982 counts (95.90%)**
- **`01` (single-bit residual error):** 26 counts (2.54%)
- **`10` (single-bit residual error):** 16 counts (1.56%)
- **`00` (identity / no-rotation reference):** 0 counts (0.00%)

## 4. Evidentiary Scope (Evidence Hierarchy: Level 0 Algebraic, Level 1 Numerical, Level 2 Noise Proxy, Level 3 Hardware)
- **Level-3 Empirical Observation:** Confirms computational-basis target projection of **95.90%** (`982/1,024` shots) without two-qubit entangling operations on the compiled circuit for this specific backend, calibration window, and input instance.