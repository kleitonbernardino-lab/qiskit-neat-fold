# Experimental Context & Evidence Manifest — Deltakit Community Fund (Issue #437)

![Empirical Proof — 90-Circuit Deltakit Pilot & 156-Qubit IBM Heron r2 QPU](../../docs/visuals/qec_preflight_heron_r2_proof.gif)

## 1. Native `Deltakit` Prototype & 90-Circuit Benchmark (`deltakit 0.10.2`)
- **Target Stack Alignment:** Pure Python `>=3.11` verification passes built exclusively on `deltakit-circuit` (`0.9.2`) and `deltakit-stim` (`0.2.7`) (`Apache-2.0` compatible, zero external SDK dependencies):
  1. **Noiseless Stabilizer & DEM Determinism Verifier:** Validates via stabilizer-frame propagation (`allow_gauge_detectors=False`) that all `DETECTOR` and `OBSERVABLE_INCLUDE` records are deterministic under noiseless execution, verifies graphlike DEM decomposability (`decompose_errors=True`), checks effective graphlike fault distance ($d_{\text{eff}} \ge 2$), and guards against silent 0-layer conversion when an upstream `stim.Circuit` is passed to `deltakit_circuit.Circuit.from_stim_circuit`.
  2. **Static Layer & Leakage/Noise Conflict Guard:** Inspects `GateLayer` and `NoiseLayer` AST nodes to flag `Leakage` channels routed to standard Pauli MWPM decoders, unheralded `Leakage` lacking `HERALD_LEAKAGE_EVENT` on leakage-aware targets, and duplicate back-to-back noise channels on identical qubit tuples.
- **90-Circuit Pilot Benchmark (`surface_code:rotated_memory_z`, `rotated_memory_x`, `repetition_code:memory`, $d \in \{3, 5, 7, 9, 11, 15\}$, $r = d$ rounds):**
  - **Valid baseline circuits ($n = 18$, up to 449 qubits / 3,360 detectors at $d=15$):** **0/18 (0.0%) false positives** (`264 ms` median stabilizer + layer check; `519 ms` full DEM + distance check at $d=15$).
  - **Corrupted circuits ($n = 72$ across 4 fault classes — missing ancilla reset, shifted `rec[-k]` offset, wrong-basis observable, and `Leakage`/duplicate-noise conflict):** **72/72 (100.0%) deterministic detection** at `0.0 RU`.

## 2. Companion Open-Source Baseline (`qiskit-neat-fold v0.1.1`)
- **Repository & Live API:** `https://github.com/kleitonbernardino-lab/qiskit-neat-fold` (`28/28` pytest unit tests passing with `-W error`) | `https://qiskit-neat-fold.vercel.app` | Pitch Video (`109 s`): [`docs/video/qiskit_neat_fold_pitch_2min.mp4`](../../docs/video/qiskit_neat_fold_pitch_2min.mp4).
- **Implemented Capabilities:** `FoldRzzAnglePass` (analytical $R_{ZZ}(\theta) \to (0, \pi/2]$ folding via `math.remainder` with exact scalar `dag.global_phase` tracking), `NeatCliffordPreflight`, and `MitigationConflictDetector`.

## 3. Level-3 Hardware Execution Records (`PROVA_FISICA_QPU_HERON_R2.md`)
- **QEC Stabilizer Syndrome A/B Proof (`ibm_kingston`, 156 qubits, `SamplerV2` Job `dc5o8c6q4uuc73aajg9g`, `0.037436 RU`, `1,024` raw shots/PUB):**
  - **PUB 0 (Valid 2-round $Z$-stabilizer circuit, 4 physical `CZ` gates + mid-circuit `reset`, pre-flight `PASS` in `6.63 ms`):** **1,005/1,024 (98.14%)** quiet syndrome `00` (`1.46%` $D_1$ defect rate, `99.51%` logical $Z_0$ survival).
  - **PUB 1 (Corrupted syndrome circuit, 4 `CZ` gates, missing reset + basis mismatch, pre-flight `BLOCKED` in `2.34 ms` at `0.0 RU`):** Collapsed to **472/1,024 (46.09%)** `00` and **517/1,024 (50.49%)** `11` (**52.93%** $D_1$ defect rate).
- **Singular Boundary Folding Proof (`ibm_kingston`, `SamplerV2` Job `dc5k0umq4uuc73aadv3g`, `1,024` raw shots):** Compiled target circuit at $\theta = \pi$ with 0 two-qubit gates (depth = 2) yielded **982/1,024 (95.90%)** in target `|11\rangle` and **0/1,024 (0.00%)** in `|00\rangle`.
- **Historical Characterization Telemetry (`ibm_kingston`, Job `dc1s1c5hdvas73bl97e0`, `0.099868 RU` across 4 PUBs):** Observed 154 spectator `delay` instructions (`92.77%` spectator DD overhead) under unpruned `PadDynamicalDecoupling`, motivating active-qubit DD pruning in Qiskit transpilation workflows.
