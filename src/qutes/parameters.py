"""Backend-neutral straight-line expressions for late-bound real values.

References point to earlier steps, so loops and repeated subexpressions do not
expand the serialized program into a tree. Qiskit is imported only for builds.
"""
from dataclasses import dataclass, replace
import operator

from qutes.diagnostics import DiagnosticError, Position, Span
from qutes.numeric import finite


@dataclass(frozen=True)
class ParameterRef:
    index: int
    negative: bool = False

    def __neg__(self):
        return replace(self, negative=not self.negative)

    def resolve(self, values):
        value = values[self.index]
        return -value if self.negative else value


_OPERATIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul,
               "/": operator.truediv, "neg": operator.neg}


@dataclass(frozen=True)
class ExpressionStep:
    operator: str
    operands: tuple
    span: Span

    @classmethod
    def from_data(cls, data):
        span = data["span"]
        operands = tuple(ParameterRef(**arg) if isinstance(arg, dict) else arg
                         for arg in data["operands"])
        return cls(data["operator"], operands, Span(span["path"], Position(**span["start"]),
                                                   Position(**span["end"])))


def gate_steps(operations, steps):
    """Find just the expressions needed to emit gate angles, in linear time."""
    required = {op.angle.index for op in operations if isinstance(getattr(op, "angle", None), ParameterRef)}
    for index in reversed(range(len(steps))):
        if index in required:
            required.update(arg.index for arg in steps[index].operands if isinstance(arg, ParameterRef))
    return required


def evaluate(steps, lookup, *, numeric, required=None):
    values = []
    for index, step in enumerate(steps):
        if required is not None and index not in required:
            values.append(None)
            continue
        if step.operator == "name":
            value = lookup(step.operands[0])
        else:
            args = (arg.resolve(values) if isinstance(arg, ParameterRef) else arg
                    for arg in step.operands)
            try:
                value = _OPERATIONS[step.operator](*args)
                if numeric:
                    finite(value)
            except (ArithmeticError, ValueError) as error:
                raise DiagnosticError("Q4001", f"invalid parameter expression: {error}", step.span) from None
        values.append(value)
    return values


def symbolic_values(steps, operations):
    if not steps:
        return ()
    from qiskit.circuit import Parameter
    return evaluate(steps, Parameter, numeric=False, required=gate_steps(operations, steps))
