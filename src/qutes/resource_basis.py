"""Ancilla-free, all-to-all H/X/Rz/CX counting convention, version 1."""
from itertools import combinations
from math import pi


from qutes.parameters import ParameterRef


VERSION = "qutes-h-x-rz-cx/1"


def scaled_angle(angle, divisor):
    # An unbound rotation has a known gate footprint but no numeric synthesis angle.
    return None if isinstance(angle, ParameterRef) else angle / divisor


def phase_on_ones(bits, angle):
    """Expand a conjunction as a signed sum of parities, up to global phase."""
    if angle == 0:
        return
    scale = scaled_angle(angle, 1 << (len(bits) - 1))
    reverse = None if scale is None else -scale
    for size in range(1, len(bits) + 1):
        for subset in combinations(bits, size):
            target = subset[-1]
            for bit in subset[:-1]:
                yield "cx", (bit, target), 0
            yield "rz", (target,), scale if size % 2 else reverse
            for bit in reversed(subset[:-1]):
                yield "cx", (bit, target), 0


def flip(controls, target):
    if not controls:
        yield "x", (target,), 0
    elif len(controls) == 1:
        yield "cx", (controls[0], target), 0
    else:
        yield "h", (target,), 0
        yield from phase_on_ones((*controls, target), pi)
        yield "h", (target,), 0


def ry(target, angle):
    yield "rz", (target,), -pi / 2
    yield "h", (target,), 0
    yield "rz", (target,), None if isinstance(angle, ParameterRef) else angle
    yield "h", (target,), 0
    yield "rz", (target,), pi / 2


def basis(application):
    """Each yielded tuple contains the basis gate, its wires and rotation."""
    controls = tuple(bit for bit, _ in application.controls)
    negated = tuple(bit for bit, value in application.controls if not value)
    for bit in negated:
        yield "x", (bit,), 0
    targets = application.targets
    target = targets[0]
    kind = application.kind
    if kind == "x":
        yield from flip(controls, target)
    elif kind == "phase":
        yield from phase_on_ones((*controls, target), application.angle)
    elif kind == "h" and not controls:
        yield "h", (target,), 0
    elif kind == "h":
        yield from ry(target, -pi / 4)
        yield from phase_on_ones((*controls, target), pi)
        yield from ry(target, pi / 4)
    elif kind == "ry" and not controls:
        yield from ry(target, application.angle)
    elif kind == "ry":
        yield from ry(target, scaled_angle(application.angle, 2))
        yield from flip(controls, target)
        yield from ry(target, scaled_angle(application.angle, -2))
        yield from flip(controls, target)
    elif kind == "swap":
        other = targets[1]
        yield "cx", (other, target), 0
        yield from flip((*controls, target), other)
        yield "cx", (other, target), 0
    elif kind == "add":
        # Conditional modular addition by each binary place of the input.
        order = range(len(targets))
        for index in reversed(order) if application.inverse else order:
            digits = range(index, len(targets))
            for position in digits if application.inverse else reversed(digits):
                yield from flip((*controls, application.inputs[index], *targets[index:position]), targets[position])
    else:
        raise ValueError(f"unsupported resource basis application {kind}")
    for bit in reversed(negated):
        yield "x", (bit,), 0
