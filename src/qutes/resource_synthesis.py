"""On-demand Clifford+T synthesis for terminal, uncontrolled basis rotations."""
from math import isfinite, pi
import sys


DEFAULT_EPSILON = 1e-6


class SynthesisLimit(Exception):
    pass


def gate_sequence(angle, epsilon):
    from pygridsynth import gridsynth_gates
    # The library uses arbitrary precision for decimal inputs and seed zero.
    return gridsynth_gates(repr(angle), str(epsilon), seed=0)


def synthesize(rotations, epsilon):
    if not isfinite(epsilon) or not 0 < epsilon < 1:
        raise ValueError("synthesis epsilon must be finite and strictly between zero and one")
    report = {"method": "Ross–Selinger, pygridsynth 1.2.0", "seed": 0,
              "circuit_epsilon": epsilon, "basis": "Clifford+T", "status": "available"}
    if None in rotations:
        return {**report, "status": "unavailable", "reason": "T-count requires concrete rotation angles",
                "t_count": None}
    exact = 0
    arbitrary = {}
    for angle, count in rotations.items():
        turns = angle / (pi / 4)
        if abs(turns) <= 2**50 and angle == round(turns) * (pi / 4):
            exact += (round(turns) % 2) * count
        else:
            arbitrary[angle] = count
    occurrences = sum(arbitrary.values())
    per_rotation = epsilon / occurrences if occurrences else None
    report.update(approximate_rotations=occurrences, rotation_epsilon=per_rotation)
    work = 0

    def budget(frame, event, arg):
        nonlocal work
        if event == "call" and frame.f_globals.get("__name__", "").startswith("pygridsynth"):
            work += 1
            if work > 500_000:
                raise SynthesisLimit("synthesis work limit reached")

    previous = sys.getprofile()
    try:
        if len(arbitrary) > 64 or (occurrences and per_rotation < 1e-16):
            raise SynthesisLimit("rotation count or precision exceeds the synthesis budget")
        count = exact
        if arbitrary:
            sys.setprofile(budget)
        for angle, multiplicity in sorted(arbitrary.items()):
            sequence = gate_sequence(angle, per_rotation)
            # pygridsynth's normal form uses positive T and exact Cliffords.
            count += sequence.count("T") * multiplicity
        report["t_count"] = count
    except (SynthesisLimit, ImportError) as error:
        report.update(status="unavailable", reason=str(error), t_count=None)
    finally:
        if arbitrary:
            sys.setprofile(previous)
    return report
