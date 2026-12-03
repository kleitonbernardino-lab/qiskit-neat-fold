# qiskit-neat-fold

Topological `RZZ(theta)` angle folding, zero-RU heuristic attenuation & cost estimation with public IBM Heron r2 calibration presets, pre-signed hardware verification receipts, and runtime options policy validation for Qiskit transpilation workflows.

![Empirical Proof — Deterministic QEC Pre-Flight & IBM Heron r2 Hardware Validation](docs/visuals/qec_preflight_heron_r2_proof.gif)

- **Live API & Interactive Inspector:** https://qiskit-neat-fold.vercel.app
- **Pre-Signed Hardware Receipt API (`GET /api/receipt`):** https://qiskit-neat-fold.vercel.app/api/receipt
- **2-Minute Technical Pitch Video (`109 s`, 1080p):** [`docs/video/qiskit_neat_fold_pitch_2min.mp4`](docs/video/qiskit_neat_fold_pitch_2min.mp4)
- **Level-3 Hardware Execution Receipts (`ibm_kingston`, 156 qubits):** [`PROVA_FISICA_QPU_HERON_R2.md`](PROVA_FISICA_QPU_HERON_R2.md) (Jobs `dc5k0umq4uuc73aadv3g` & `dc5o8c6q4uuc73aajg9g`)

## Overview

`qiskit-neat-fold` (`v0.2.0`) provides three modular, self-contained utilities plus pre-signed hardware benchmark fixtures:

1. **FoldRzzAnglePass (`qiskit_neat_fold.fold_rzz`)**: A Qiskit `TransformationPass` that analytically folds bound `RZZ(theta)` gate angles into the fundamental domain `(0, pi/2]` using IEEE-754 `math.remainder` and local single-qubit Clifford conjugations (`X`, `Z`). Preserves exact two-qubit unitary equivalence including scalar `dag.global_phase` tracking (compatible with symbolic `ParameterExpression` phase and `.control()` composition) without introducing spurious `GlobalPhaseGate` nodes.
2. **NeatCliffordPreflight (`qiskit_neat_fold.preflight`)**: A pre-dispatch static analyzer that checks exact Clifford group membership (`qiskit.quantum_info.Clifford`) and computes a first-order analytical attenuation proxy and Quantum Runtime Unit (RU) cost estimate using selectable public IBM Heron r2 calibration presets (`HERON_R2_CALIBRATION_PRESETS`: `ibm_kingston`, `ibm_kingston_best_edge`, `ibm_marrakesh` via `from_preset()`) or caller-supplied backend rates via `from_backend_rates()`.
3. **MitigationConflictDetector (`qiskit_neat_fold.conflict_detector`)**: A local policy validator for runtime option dictionaries that catches incompatible combinations between native fractional gates (Mode A) and standard Clifford/Pauli-twirled workflows (Mode B), as well as contradictory readout mitigation flags (`TREX` vs `M3`).
4. **Pre-Signed Heron r2 Hardware Receipts (`docs/receipts/`)**: Static SHA-256-indexed JSON receipt (`ibm_kingston_dc5o8c6q4uuc73aajg9g.json`) and deterministic SVG charts served via `/api/receipt` and `/docs/receipts/*.svg`.

## Quickstart

    pip install -e ".[dev]"
    pytest -v -W error
    python examples/demo_preflight_and_fold.py

All `31/31` unit and WSGI integration tests pass under `pytest -v -W error` in GitHub Actions CI.

## Scope & Limitations

- `NeatCliffordPreflight` computes a **first-order heuristic attenuation proxy** from aggregate 1Q, 2Q, and measured-qubit readout error rates; uncompiled 3+ qubit gates use a configurable heuristic multiplier (default `6.0x` 2Q gates, not a universal physical decomposition bound). It is not a full density-matrix simulator or logical syndrome survival predictor.
- `MitigationConflictDetector` enforces **documented local configuration policies** rather than replacing server-side Qiskit Runtime schema validation.
- Hardware receipts document specific single-window executions on `ibm_kingston` (`N = 1,024` shots per PUB) with explicit Wilson 95% binomial confidence intervals in [`proposals/unitary-fund/evidence-manifest.md`](proposals/unitary-fund/evidence-manifest.md) and are scoped strictly to those evaluated circuits.

## License

MIT License.
