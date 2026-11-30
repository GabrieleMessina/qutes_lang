import math
from dataclasses import replace
from pathlib import Path

import numpy as np
import pytest
from qiskit import QuantumCircuit
from qiskit.circuit.library import HGate, RYGate, PhaseGate, SwapGate, XGate
from qiskit.quantum_info import Operator

from qutes.backend_ops import Application
from qutes.compiler import compile_source
from qutes.config import CompilerConfig
from qutes.resource_basis import basis
from qutes.resource_report import resource_report
from qutes.resource_synthesis import gate_sequence


EXAMPLES = Path(__file__).resolve().parents[1] / "examples/language"
CONFIG = CompilerConfig.load(EXAMPLES / "qutes.toml")


def report(source, *, config=CONFIG, **options):
    return resource_report(compile_source(source, config=config), **options)


def test_reuse_and_measurement_dependencies():
    source = (EXAMPLES / "39_wire_reuse.qut").read_text()
    enabled, disabled = (report(source, config=replace(CONFIG, wire_reuse=r)) for r in (True, False))
    assert enabled["totals"]["logical_qubits"] == disabled["totals"]["circuit_wires"] == 39
    assert enabled["totals"]["circuit_wires"] == enabled["peak"]["qubits"] == 6
    assert enabled["peak"] == disabled["peak"]
    assert enabled["temporaries"] and enabled["totals"]["cleanup_gates"] > 0
    gates = report("qubit a=false;qubit b=false;hadamard(a);hadamard(b);")["totals"]
    assert gates["depth"] == 1
    assert report("qubit a=false;qubit b=false;hadamard(a);bool m=measure(a);if(m){not(b);}")["totals"]["depth"] == 3


def test_search_ownership_and_accuracy():
    source = (EXAMPLES / "32_search_numbers.qut").read_text()
    regular = report(source)
    tight = report(source, config=replace(CONFIG, search_failure_probability=0.0001))
    assert tight["totals"]["oracle_calls"] > regular["totals"]["oracle_calls"]
    for r in (regular, tight):
        search, = r["searches"]
        assert {"preparation","collection access","predicate","amplification"} <= search["phases"].keys()
        assert sum(search["predicate_gates_per_call"]) == search["phases"]["predicate"]
        assert len(search["predicate_gates_per_call"]) == search["oracle_calls"]
        assert sum(v["own_gates"] for v in r["regions"]) == r["totals"]["gates"]
        assert sum(v["gates"] for v in r["regions"] if v["parent"] is None) == r["totals"]["gates"]
        assert 0 < search["cleanup_gates"] <= r["totals"]["cleanup_gates"]


def circuit(app, width):
    qc = QuantumCircuit(width)
    for name, bits, angle in basis(app):
        if name == "rz":
            qc.rz(angle,*bits)
        else:
            getattr(qc,name)(*bits)
    return qc


@pytest.mark.parametrize("kind,gate", [("x",XGate()),("h",HGate()),("ry",RYGate(0.41)),
                                      ("phase",PhaseGate(0.41)),("swap",SwapGate())])
@pytest.mark.parametrize("controls", [(),((0,True),),((0,False),(1,True))])
def test_basis_preserves_relative_phases(kind, gate, controls):
    count = len(controls)
    targets = tuple(range(count, count + gate.num_qubits))
    width = count + gate.num_qubits
    reference = QuantumCircuit(width)
    state = sum(int(value) << bit for bit,value in controls)
    reference.append(gate.control(count,ctrl_state=state) if count else gate, range(width))
    result = circuit(Application(kind,targets,controls=controls,angle=0.41),width)
    assert Operator(result).equiv(Operator(reference))


@pytest.mark.parametrize("inverse", [False,True])
def test_controlled_modular_add(inverse):
    matrix = Operator(circuit(Application("add",(3,4),(1,2),((0,True),),inverse),5)).data
    actual = np.argmax(abs(matrix),axis=0)
    expected = [i if not i & 1 else (i & 7) | ((((i>>3) + (-1 if inverse else 1)*((i>>1)&3))%4)<<3) for i in range(32)]
    np.testing.assert_array_equal(actual,expected)
    np.testing.assert_allclose(matrix[actual,range(32)] / matrix[0,0],1,atol=1e-10)


def test_synthesis_tolerance_and_exact_cases():
    assert report("qubit a=false;hadamard(a);",t_count=True)["synthesis"]["t_count"] == 0
    assert report("qubit a=false;phase(a,pi/4.0);",t_count=True)["synthesis"]["t_count"] == 1
    source = "qubit a=false;qubit b=false;if(a){phase(b,0.41);}"
    estimate = report(source,t_count=True)["synthesis"]
    assert estimate["t_count"] > 0
    qc = QuantumCircuit(2)
    # Decode the library's products independently as Qiskit gates (rightmost acts first).
    count = 0
    for name,bits,angle in basis(Application("phase",(1,),controls=((0,True),),angle=0.41)):
        if name == "cx":
            qc.cx(*bits)
            continue
        for symbol in reversed(gate_sequence(angle,estimate["rotation_epsilon"])):
            if symbol == "W":
                qc.global_phase += math.pi/4
            else:
                getattr(qc,symbol.lower())(*bits)
                count += symbol == "T"
    assert count == estimate["t_count"]
    reference = QuantumCircuit(2)
    reference.cp(0.41,0,1)
    actual, expected = Operator(qc).data, Operator(reference).data
    phase = np.angle(np.vdot(expected,actual))
    assert np.linalg.norm(actual*np.exp(-1j*phase)-expected,2) <= estimate["circuit_epsilon"]
    unavailable = report(source,t_count=True,epsilon=1e-20)
    assert unavailable["synthesis"]["status"] == "unavailable" and unavailable["totals"]["gates"] > 0
