# -*- coding: utf-8 -*-
"""Structural depth, 2Q gate-count reduction, and symbolic global_phase tests for FoldRzzAnglePass."""

import math
import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.converters import circuit_to_dag, dag_to_circuit
from qiskit.quantum_info import Operator
from qiskit_neat_fold import FoldRzzAnglePass


def _count_two_qubit_gates(qc: QuantumCircuit) -> int:
    return sum(1 for inst in qc.data if len(inst.qubits) == 2 and inst.operation.name not in {"barrier"})


def test_singular_multiples_of_pi_eliminate_two_qubit_gates():
    qc = QuantumCircuit(3)
    qc.h([0, 1, 2])
    qc.rzz(math.pi, 0, 1)
    qc.rzz(-2.0 * math.pi, 1, 2)
    qc.rzz(3.0 * math.pi, 0, 2)

    assert _count_two_qubit_gates(qc) == 3
    folded = dag_to_circuit(FoldRzzAnglePass().run(circuit_to_dag(qc)))
    assert _count_two_qubit_gates(folded) == 0
    assert np.allclose(Operator(qc).data, Operator(folded).data, atol=1e-12)


def test_folding_never_increases_two_qubit_gate_count_and_bounds_angles():
    angles = [2.67035, -1.25664, 4.91, -5.82, math.pi / 2.0, -3.0 * math.pi / 4.0]
    qc = QuantumCircuit(4)
    for idx, theta in enumerate(angles):
        qc.rzz(theta, idx % 4, (idx + 1) % 4)

    orig_2q = _count_two_qubit_gates(qc)
    folded = dag_to_circuit(FoldRzzAnglePass().run(circuit_to_dag(qc)))
    folded_2q = _count_two_qubit_gates(folded)

    assert folded_2q <= orig_2q
    for inst in folded.data:
        if inst.operation.name == "rzz":
            val = float(inst.operation.params[0])
            assert 0.0 < val <= (math.pi / 2.0) + 1e-12
    assert np.allclose(Operator(qc).data, Operator(folded).data, atol=1e-12)


def test_symbolic_global_phase_parameter_preserved():
    gp = Parameter("gp")
    qc = QuantumCircuit(2, global_phase=gp)
    qc.rzz(math.pi, 0, 1)

    folded = dag_to_circuit(FoldRzzAnglePass().run(circuit_to_dag(qc)))
    assert gp in folded.parameters

    bound_orig = qc.assign_parameters({gp: 0.73})
    bound_folded = folded.assign_parameters({gp: 0.73})
    assert np.allclose(Operator(bound_orig).data, Operator(bound_folded).data, atol=1e-12)
