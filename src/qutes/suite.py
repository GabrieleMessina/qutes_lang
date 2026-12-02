"""Run declarative user-program tests against the released compiler's physical circuit."""
from collections import defaultdict
from pathlib import Path
import math
import tomllib

from qutes.compiler import compile_source
from qutes.config import CompilerConfig
from qutes.diagnostics import DiagnosticError
from qutes.exact import ExactLimit, binding, evolve
from qutes.serialization import json_text, load_json

TOLERANCE = 1e-9
METRICS = {"physical_qubits", "scheduled_operations", "gate_applications", "measurement_bits"}
CAPABILITIES = {
    "result": "observable output", "distribution": "observable output",
    "correlation": "observable output", "equivalent_to": "observable output",
    "zero_after_cleanup": "simulator-only inspection", "basis": "simulator-only inspection",
    "max_resources": "compiler estimate before device routing",
}


def probabilities(program, branches):
    weights = defaultdict(float)
    for branch in branches:
        weights[json_text(program.result.decode(branch.memory))] += branch.probability
    return dict(weights)


def as_rows(weights):
    return [{"value": load_json(key), "probability": weights[key]} for key in sorted(weights)]


def compare(expected, actual):
    distance = math.fsum(abs(expected.get(k, 0) - actual.get(k, 0)) for k in expected.keys() | actual.keys()) / 2
    return distance <= TOLERANCE, {"distribution": as_rows(actual), "total_variation_distance": distance}


def expected_distribution(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("distribution needs at least one {value, probability} entry")
    weights = {}
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"value", "probability"}:
            raise ValueError("each distribution entry needs value and probability")
        probability = row["probability"]
        key = json_text(row["value"])
        if key in weights or type(probability) not in (int, float) or not 0 <= probability <= 1:
            raise ValueError("use distinct outcomes and probabilities in [0, 1]")
        weights[key] = probability
    if abs(math.fsum(weights.values()) - 1) > TOLERANCE:
        raise ValueError("distribution probabilities must sum to one")
    return weights


def validate(kind, value):
    if kind == "distribution":
        return expected_distribution(value)
    if kind in {"zero_after_cleanup", "equivalent_to"} and not (isinstance(value, str) and value):
        raise ValueError(f"{kind} needs a nonempty name")
    if kind == "max_resources":
        if not isinstance(value, dict) or not value or not value.keys() <= METRICS:
            raise ValueError("unknown or empty resource selection")
        if any(type(limit) is not int or limit < 0 for limit in value.values()):
            raise ValueError("resource limits must be nonnegative integers")
    if kind == "correlation":
        if not isinstance(value, dict) or set(value) != {"left", "right", "relation"}:
            raise ValueError("correlation needs left, right and relation")
        if value["relation"] not in ("equal", "different") or any(
            type(value[k]) is not int or value[k] < 0 for k in ("left", "right")
        ):
            raise ValueError("use zero-based output positions and relation equal or different")
    if kind == "basis":
        if not isinstance(value, dict) or set(value) != {"register", "value"} or not isinstance(value["register"], str):
            raise ValueError("basis needs a register name and a Boolean value")
        if type(value["value"]) is not bool:
            raise ValueError("basis value must be a Boolean")
    return value


class Evidence:
    """Collect cleanup observations while evolving, then decode the same branches."""

    def __init__(self, compiled, assertions, max_work):
        self.compiled = compiled
        self.cleanup = {}
        self.basis = {}
        self.max_work = max_work
        self.limit = None
        self.outputs = None
        self.requested = assertions

    def simulate(self):
        if self.limit:
            raise ExactLimit(self.limit)
        if self.outputs is not None:
            return
        events = defaultdict(list)
        names = {v for k, v in self.requested if k == "zero_after_cleanup"}
        for event in self.compiled.metadata["cleanup_annotations"]:
            if event["name"] in names:
                mask = sum(1 << bit for bit in event["zero_bits"])
                events[event["operation_end"]].append((event["name"], mask))
        final = len(self.compiled.program.operations)
        for kind, value in self.requested:
            if kind == "basis":
                name = value["register"]
                try:
                    wires = binding(self.compiled.program, name)
                    if len(wires) != 1:
                        raise ValueError("basis requires a one-qubit binding")
                    events[final].append((("basis", name), 1 << wires[0]))
                except ValueError as error:
                    self.basis[name] = str(error)

        def observe(boundary, branches, charge):
            for target, mask in events.get(boundary, ()):
                charge(len(branches) * len(branches[0].state))
                # Check cleanup in every reachable branch, even an unlikely one.
                weights = [math.fsum(abs(a)**2 for i, a in enumerate(b.state) if i & mask) for b in branches]
                if isinstance(target, tuple):
                    self.basis[target[1]] = math.fsum(b.probability * w for b, w in zip(branches, weights))
                else:
                    self.cleanup.setdefault(target, []).append({"boundary": boundary, "max_leakage": max(weights)})

        try:
            branches = evolve(self.compiled.program, observe=observe, max_work=self.max_work)
        except ExactLimit as error:
            self.limit = str(error)
            raise
        self.outputs = probabilities(self.compiled.program, branches)

    def check(self, kind, value, reference):
        if kind == "max_resources":
            actual = {k: self.compiled.metadata["resources"][k] for k in value}
            return all(actual[k] <= limit for k, limit in value.items()), actual
        self.simulate()
        if kind == "result":
            return compare({json_text(value): 1}, self.outputs)
        if kind == "distribution":
            return compare(value, self.outputs)
        if kind == "equivalent_to":
            expected = reference(value)
            passed, actual = compare(expected, self.outputs)
            return passed, {**actual, "reference_distribution": as_rows(expected)}
        if kind == "zero_after_cleanup":
            events = self.cleanup.get(value)
            if not events:
                raise ValueError(f"no cleanup event named {value!r}")
            return all(e["max_leakage"] <= TOLERANCE for e in events), events
        if kind == "basis":
            one = self.basis[value["register"]]
            if isinstance(one, str):
                raise ValueError(one)
            return abs(one - int(value["value"])) <= TOLERANCE, {"probability_of_one": one}
        violation = 0.0
        for key, probability in self.outputs.items():
            fields = load_json(key)
            if not isinstance(fields, list) or max(value["left"], value["right"]) >= len(fields):
                raise ValueError("correlation positions must exist in the returned array")
            equal = json_text(fields[value["left"]]) == json_text(fields[value["right"]])
            if equal != (value["relation"] == "equal"):
                violation += probability
        return violation <= TOLERANCE, {"violation_probability": violation}


def run_case(case, read_source, config_for, max_work, default_inputs):
    name, path = case["name"], case["source"]
    inputs = case.get("inputs", {})
    if not isinstance(inputs, dict):
        raise ValueError("case inputs must be a table")
    inputs = {**default_inputs, **inputs}
    checks = case.get("assert")
    if not isinstance(checks, list) or not 1 <= len(checks) <= 64:
        raise ValueError("case needs 1 to 64 assertions")
    rows, validated = [], []
    for spec in checks:
        keys = set(spec) - {"label"} if isinstance(spec, dict) else set()
        if len(keys) != 1 or not keys <= CAPABILITIES.keys():
            raise ValueError("each assertion needs exactly one known check and an optional label")
        kind, = keys
        label = spec.get("label", kind)
        if not isinstance(label, str):
            raise ValueError("assertion label must be text")
        rows.append({"kind": kind, "label": label, "capability": CAPABILITIES[kind],
                     "expected": spec[kind], "actual": None, "status": "not evaluated"})
        validated.append((kind, validate(kind, spec[kind])))

    def compile_path(source_path):
        return compile_source(read_source(source_path), path=source_path, inputs=inputs, config=config_for(source_path))

    def reference(source_path):
        if source_path not in references:
            program = compile_path(source_path).program
            references[source_path] = probabilities(program, evolve(program, max_work=max_work))
        return references[source_path]

    references = {}
    try:
        evidence = Evidence(compile_path(path), validated, max_work)
    except (DiagnosticError, OSError, ValueError, KeyError) as error:
        return {"name": name, "source": path, "passed": False, "assertions": rows, **error_details(error)}
    for row, (kind, value) in zip(rows, validated):
        try:
            passed, row["actual"] = evidence.check(kind, value, reference)
            row["status"] = "passed" if passed else "failed"
        except (DiagnosticError, OSError, ValueError, KeyError) as error:
            row.update(error_details(error))
    return {"name": name, "source": path, "passed": all(r["status"] == "passed" for r in rows), "assertions": rows}


def error_details(error):
    details = {"error": str(error)}
    if isinstance(error, DiagnosticError):
        details["diagnostics"] = [item.to_dict() for item in error.diagnostics]
    return details


def run_suite(document, read_source, config_for=lambda path: None, *, max_work=8_000_000, default_inputs=None):
    """Grade TOML using caller-provided source and per-source configuration resolvers."""
    results = []
    try:
        if type(max_work) is not int or not 1 <= max_work <= 8_000_000:
            raise ValueError("max_work must be an integer from 1 to 8000000")
        if default_inputs is None:
            default_inputs = {}
        if not isinstance(default_inputs, dict):
            raise ValueError("default inputs must be an object")
        suite = tomllib.loads(document)
        json_text(suite)  # Reject dates and non-finite numbers before producing JSON feedback.
        cases = suite.get("case")
        if set(suite) != {"case"} or not isinstance(cases, list) or not 1 <= len(cases) <= 128:
            raise ValueError("suite requires 1 to 128 [[case]] entries")
        for case in cases:
            if not isinstance(case, dict) or not all(isinstance(case.get(k), str) and case[k] for k in ("name", "source")):
                raise ValueError("each case needs a name and source")
            try:
                if set(case) - {"name", "source", "inputs", "assert"}:
                    raise ValueError("unknown case field")
                results.append(run_case(case, read_source, config_for, max_work, default_inputs))
            except (ValueError, OSError, TypeError, KeyError) as error:
                results.append({"name": case["name"], "source": case["source"], "passed": False, "error": str(error)})
    except (TypeError, ValueError, RecursionError) as error:
        return {"passed": False, "cases": results, "error": str(error)}
    return {"passed": all(case["passed"] for case in results), "cases": results}


def suite_file(path: Path):
    def config_for(name):
        adjacent = (path.parent / name).parent / "qutes.toml"
        return CompilerConfig.load(adjacent) if adjacent.is_file() else None

    return run_suite(path.read_text(encoding="utf-8"),
                     lambda name: (path.parent / name).read_text(encoding="utf-8"), config_for)


def render_report(report):
    lines = [report["error"]] if "error" in report else []
    for case in report["cases"]:
        lines.append(f"{'PASS' if case['passed'] else 'FAIL'} {case['name']} ({case['source']})")
        if "error" in case:
            lines.append("  " + case["error"])
        for row in case.get("assertions", []):
            actual = row.get("error") or json_text(row["actual"])
            lines.append(f"  {row['status'].upper()} {row['label']} ({row['capability']})"
                         f" | expected {json_text(row['expected'])} | actual {actual}")
    return "\n".join(lines)
