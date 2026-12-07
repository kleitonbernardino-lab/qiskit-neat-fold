# -*- coding: utf-8 -*-
"""qiskit-neat-fold: Topological angle folding, heuristic preflight, and options policy checks."""

from .fold_rzz import FoldRzzAnglePass, fold_angle_half_pi, fold_angle_half_pi_with_phase
from .preflight import (
    HERON_R2_CALIBRATION_PRESETS,
    NeatCliffordPreflight,
    PreflightResult,
    estimate_circuit_attenuation,
    get_active_qubit_indices,
    prune_idle_qubit_delays,
)
from .conflict_detector import MitigationConflictDetector, MitigationConflictError, InspectionReport

__version__ = "0.2.0"
__all__ = [
    "FoldRzzAnglePass",
    "fold_angle_half_pi",
    "fold_angle_half_pi_with_phase",
    "HERON_R2_CALIBRATION_PRESETS",
    "NeatCliffordPreflight",
    "PreflightResult",
    "estimate_circuit_attenuation",
    "get_active_qubit_indices",
    "prune_idle_qubit_delays",
    "MitigationConflictDetector",
    "MitigationConflictError",
    "InspectionReport",
]
