# Historical Context & Scope Revision Manifest — Deltakit Issue #437

> **Scope Revision Notice (2026-12-03):** Following maintainer feedback on [`Deltakit/deltakit#437`](https://github.com/Deltakit/deltakit/issues/437#issuecomment-7379405909), Clifford classification (implemented in `deltakit-compile`), noiseless `DETECTOR`/`OBSERVABLE` & standard DEM linting (covered by [`MathysRennela/emlint`](https://github.com/MathysRennela/emlint)), and NISQ error-mitigation checks (TREX/M3/ZNE/PEC) were **dropped** from `#437`.
>
> The evidence records below are preserved strictly as **historical engineering context** demonstrating Python/QEC software delivery (`qiskit-neat-fold v0.2.0`, `31/31` CI-verified tests) and hardware experimentation; they **do not** constitute validation of the narrowed `deltakit-circuit` / `deltakit-stim` leakage & `NoiseLayer` static analysis scope.

## 1. Current Narrowed Technical Focus (`deltakit-circuit` / `deltakit-stim` / `deltakit-compile`)
Based on direct inspection of `Deltakit/deltakit-circuit` (`_noise_layer.py`, `_leakage_noise.py`, `_measurement_gates.py`), `Deltakit/deltakit-stim` (`README.md`, `doc/deltakit_stim_gates.md`), `Deltakit/deltakit-compile` (`dialects/deltakit_stim.py`, `passes/add_heralds.py`), and `MathysRennela/emlint` (`emlint/circuits/checks.py`), the genuine gap outside `emlint`'s noiseless upstream-Stim boundary is:
1. **First-class `RL` (leakage reset) representation:** `RL` exists in `deltakit-stim` but is not yet exposed as a first-class gate/op in `deltakit-circuit` or `deltakit-compile`'s `deltakit-stim` dialect.
2. **Conservative static leakage-flow & `NoiseLayer` diagnostics (opt-in, pure Python `>=3.11`, Apache-2.0, zero external dependencies):**
   - Two-pass fixed-point leakage propagation across `GateLayer`, `NoiseLayer`, and repeated `Circuit(iterations=N)` loops, defaulting to `WARNING`/`INFO` (avoiding false positives on intentional unreset data-qubit leakage).
   - `HERALD_LEAKAGE_EVENT` and declared decoder-target consistency checks.
   - Conservative `WARNING`-level diagnostics for duplicate same-class noise channels on identical qubit tuples in `NoiseLayer._uncorrelated_noise_channels`, while explicitly permitting legitimate multi-channel composition (e.g., `Leakage` + `Depolarise1` or `Leakage` + `Relax`).

## 2. Historical Engineering Baseline (`qiskit-neat-fold v0.2.0` — Companion Qiskit Project)
- **Repository & Live API:** `https://github.com/kleitonbernardino-lab/qiskit-neat-fold` (`31/31` pytest unit & WSGI tests passing with `-W error` in GitHub Actions CI) | `https://qiskit-neat-fold.vercel.app` | Pre-Signed Receipt: `https://qiskit-neat-fold.vercel.app/api/receipt`.
- **Related Quantum Upstream Contributions:** Merged PRs in `NVIDIA/cudaq-pulse` ([`#438`](https://github.com/NVIDIA/cudaq-pulse/pull/438), [`#439`](https://github.com/NVIDIA/cudaq-pulse/pull/439), [`#445`](https://github.com/NVIDIA/cudaq-pulse/pull/445)) covering physical parameter validation and documentation.

## 3. Historical Pre-Revision Empirical Records (Not Validating Leakage Rules)
- **Local 90-Circuit Pre-Revision Pilot (Author Self-Reported, Local Only):** Prior to dropping noiseless determinism/DEM checks, a local pilot across `90` `deltakit 0.10.2` memory circuits (`18` valid baseline, `72` injected across 4 fault classes) observed `0/18` false positives (Wilson 95% CI **`[0.00%, 17.59%]`**; two-sided Clopper-Pearson upper bound `18.53%`) and `72/72` detections (Wilson 95% CI **`[94.93%, 100.00%]`**). Because 3 of those 4 classes belong to the dropped noiseless/DEM scope and the local pilot script is not bundled in this Qiskit repository, those numbers are **not** cited as independent validation of the narrowed leakage scope.
- **IBM Heron r2 Hardware A/B Receipt (`PROVA_FISICA_QPU_HERON_R2.md`, `ibm_kingston`, Job `dc5o8c6q4uuc73aajg9g`, `0.037436 RU`, `1,024` raw shots/PUB):**
  - **PUB 0 (Valid 2-round $Z$-stabilizer circuit):** `1,005/1,024` (`98.14%`, Wilson 95% CI `[97.12%, 98.81%]`) quiet syndrome `00`.
  - **PUB 1 (Missing mid-circuit reset + basis-mismatched ancilla):** `472/1,024` (`46.09%`, Wilson 95% CI `[43.06%, 49.16%]`) `00` and `52.93%` $D_1$ defect rate.
  - **Scope Clarification:** This hardware A/B test demonstrates syndrome collapse from a noiseless detector-determinism bug; it does **not** exercise non-computational `Leakage`/`Relax`/`RL` channels.
