"""Bounded ideal-state checks on the executable circuit, including every measurement branch."""
from dataclasses import dataclass
import math

from qutes.backend_ops import applications
from qutes.debug_state import apply, measurement_weights
from qutes.gates import Measurement


@dataclass
class Branch:
    probability: float
    memory: int
    state: list


class ExactLimit(ValueError):
    """The bounded simulator could not complete this check."""


def evolve(program, *, observe=None, max_work=8_000_000):
    if program.parameter_steps:
        raise ExactLimit("Exact simulation requires concrete circuit parameters.")
    width = program.qubit_count
    if width > min(12, program.config.max_simulation_qubits):
        raise ExactLimit(f"circuit needs {width} wires; exact limit is {min(12, program.config.max_simulation_qubits)}")
    size = 1 << width
    branches = [Branch(1., 0, [1+0j] + [0j] * (size - 1))]
    work = 0

    def charge(units):
        nonlocal work
        work += units
        if work > max_work:
            raise ExactLimit(f"exact simulation exceeded the work limit of {max_work} units")

    for index, op in enumerate(program.operations):
        if observe:
            observe(index, branches, charge)
        if isinstance(op, Measurement):
            for wire, dest in zip(op.qubits, op.classical_bits, strict=True):
                charge(size * len(branches))
                split = []
                for branch in branches:
                    for outcome, weight in enumerate(measurement_weights(branch.state, wire)):
                        if weight == 0:
                            continue
                        if len(split) >= 256:
                            raise ExactLimit("exact simulation exceeded 256 measurement branches")
                        if (len(split) + 1) * size > 262144:
                            raise ExactLimit("exact simulation exceeded 262144 statevector entries")
                        scale = math.sqrt(weight)
                        state = [a/scale if ((i >> wire) & 1) == outcome else 0j
                                 for i, a in enumerate(branch.state)]
                        memory = (branch.memory & ~(1 << dest)) | (outcome << dest)
                        split.append(Branch(branch.probability * weight, memory, state))
                branches = split
        else:
            for gate in applications(op):
                charge(size * len(branches) * len(gate.qubits))
                for b in branches:
                    if (all(bool(b.memory & (1 << bit)) == expected for bit, expected in op.classical_controls)
                            and all(cond.evaluate(b.memory) == value for cond, value in op.conditions)):
                        apply(b.state, gate)
    if observe:
        observe(len(program.operations), branches, charge)
    return branches


def binding(program, name):
    at = len(program.operations)
    rows = [m for m in program.source_mappings if m.name == name and not m.context
            and not m.classical and m.operation_start <= at <= m.operation_end]
    if not rows:
        raise ValueError(f"no live top-level binding named {name!r} at operation {at}")
    row = rows[-1]
    lookup = program.wire_allocation.lookup()
    return tuple(lookup.at(bit, at) for bit in row.bits)
