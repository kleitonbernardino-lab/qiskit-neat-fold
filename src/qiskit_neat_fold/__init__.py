# -*- coding: utf-8 -*-
"""qiskit-neat-fold: Topological angle folding, heuristic preflight, and options policy checks."""

from .fold_rzz import FoldRzzAnglePass, fold_angle_half_pi, fold_angle_half_pi_with_phase
from .preflight import (
    HERON_R2_CALIBRATION_PRESETS,
    NeatCliffordPreflight,
    PreflightResult,
    estimate_circuit_attenuation,
)
from .conflict_detector import MitigationConflictDetector, MitigationConflictError, InspectionReport

__version__ = "0.1.1"
__all__ = [
    "FoldRzzAnglePass",
    "fold_angle_half_pi",
    "fold_angle_half_pi_with_phase",
    "HERON_R2_CALIBRATION_PRESETS",
    "NeatCliffordPreflight",
    "PreflightResult",
    "estimate_circuit_attenuation",
    "MitigationConflictDetector",
    "MitigationConflictError",
    "InspectionReport",
]
