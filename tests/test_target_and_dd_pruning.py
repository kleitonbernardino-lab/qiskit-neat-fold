# -*- coding: utf-8 -*-
"""Tests for v0.2.0 BackendV2 Target ingestion, active-qubit DD delay pruning, and version parity."""

from qiskit import QuantumCircuit
from qiskit.circuit.library import CZGate, Measure, SXGate
from qiskit.transpiler import InstructionProperties, Target

from qiskit_neat_fold import (
    NeatCliffordPreflight,
    __version__,
    get_active_qubit_indices,
    prune_idle_qubit_delays,
)


def _build_sample_target() -> Target:
    target = Target(num_qubits=3, description="mock_heron_target")
    target.add_instruction(
        SXGate(),
        {
            (0,): InstructionProperties(duration=32e-9, error=0.0002),
            (1,): InstructionProperties(duration=32e-9, error=0.0004),
            (2,): InstructionProperties(duration=32e-9, error=0.0009),
        },
    )
    target.add_instruction(
        CZGate(),
        {
            (0, 1): InstructionProperties(duration=68e-9, error=0.0020),
            (1, 2): InstructionProperties(duration=68e-9, error=0.0060),
        },
    )
    target.add_instruction(
        Measure(),
        {
            (0,): InstructionProperties(duration=1.2e-6, error=0.010),
            (1,): InstructionProperties(duration=1.2e-6, error=0.020),
            (2,): InstructionProperties(duration=1.2e-6, error=0.030),
        },
    )
    return target


def test_version_0_2_0_and_target_ingestion_median_and_mean():
    assert __version__ == "0.2.0"
    target = _build_sample_target()

    med = NeatCliffordPreflight.from_backend_target(
        target,
        aggregation_method="median",
        backend_name="ibm_kingston_sim",
        timestamp_utc="2026-12-07T00:00:00Z",
    )
    assert abs(med.avg_1q_error - 0.0004) < 1e-12
    assert abs(med.avg_2q_error - 0.0040) < 1e-12
    assert abs(med.avg_readout_error - 0.020) < 1e-12
    assert "backend_target:ibm_kingston_sim@2026-12-07T00:00:00Z(median;n1q=3,n2q=2,nro=3)" == med.calibration_source

    avg = NeatCliffordPreflight.from_backend_target(target, aggregation_method="mean")
    assert abs(avg.avg_1q_error - 0.0005) < 1e-12
    assert abs(avg.avg_2q_error - 0.0040) < 1e-12
    assert abs(avg.avg_readout_error - 0.020) < 1e-12


def test_active_qubit_delay_pruning_preserves_active_and_drops_idle():
    qc = QuantumCircuit(4, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.delay(160, 0, unit="dt")
    qc.delay(160, 2, unit="dt")
    qc.delay(320, 3, unit="dt")
    qc.measure([0, 1], [0, 1])

    assert get_active_qubit_indices(qc) == {0, 1}
    pruned, removed = prune_idle_qubit_delays(qc)
    assert removed == 2
    remaining_delays = [
        pruned.find_bit(inst.qubits[0]).index
        for inst in pruned.data
        if inst.operation.name == "delay"
    ]
    assert remaining_delays == [0]
