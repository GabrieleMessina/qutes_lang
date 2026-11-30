"""Bind source-declared parameters and execute one compiled schedule at many points."""
from collections.abc import Mapping
from dataclasses import dataclass, replace
from types import MappingProxyType
from typing import Callable

from qutes import ir
from qutes.diagnostics import DiagnosticError
from qutes.numeric import convert
from qutes.parameters import ExpressionStep, evaluate
from qutes.runtime import ResultLayout, assign, checked_build, execute_points, fail


@dataclass(frozen=True)
class Experiment:
    circuit_factory: Callable
    layout: ResultLayout
    steps: tuple[ExpressionStep, ...]

    def build(self):
        return checked_build(self.circuit_factory, self.layout)

    def bind(self, values):
        names = self.layout.metadata.get("parameters", ())
        if not isinstance(values, Mapping) or set(values) != set(names):
            fail(self.layout, "Q2001", f"parameter bindings must be a mapping with exactly these names: {list(names)}")
        bindings = {}
        for name in names:
            try:
                bindings[name] = convert(values[name], "float")
            except ValueError as error:
                fail(self.layout, "Q2001", f"invalid binding for {name!r}: {error}")
        evaluated = evaluate(self.steps, bindings.__getitem__, numeric=True)
        layout = self.layout
        result = layout.result
        if result.op == "parameter_value":
            result = replace(result, op="literal", value=result.value.resolve(evaluated))
        if names:
            layout = ResultLayout(result, {**layout.metadata, "bindings": bindings.copy(),
                                           "result_layout": ir.to_dict(result)})
        return BoundExperiment(self, MappingProxyType(bindings), layout)

    def run_sweep(self, points, *, shots=1024, seed=None, noise_model=None):
        bound = []
        for index, values in enumerate(points):
            try:
                point = self.bind(values)
            except DiagnosticError as error:
                raise DiagnosticError(error.code, f"sweep point {index}: {error.message}", error.span) from None
            bound.append((point.bindings, point.layout))
        results = execute_points(self.circuit_factory, self.layout, bound, shots=shots,
                                 seed=seed, noise_model=noise_model)
        return [{"bindings": dict(bindings), "result": result}
                for (bindings, _), result in zip(bound, results, strict=True)]


@dataclass(frozen=True)
class BoundExperiment:
    template: Experiment
    bindings: Mapping
    layout: ResultLayout

    def build(self):
        return checked_build(lambda: assign(self.template.circuit_factory(), self.bindings), self.layout)

    def run(self, *, shots=1024, seed=None, noise_model=None):
        return execute_points(self.template.circuit_factory, self.template.layout,
                              [(self.bindings, self.layout)], shots=shots, seed=seed,
                              noise_model=noise_model)[0]
