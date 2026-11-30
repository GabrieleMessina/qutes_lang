import builtins
import json
import math
import os
from pathlib import Path
import subprocess
import sys

import pytest

from qutes import compiler
from qutes.cli import main
from qutes.codegen import python_source
from qutes.compiler import compile_source
from qutes.diagnostics import DiagnosticError
from qutes.lowering import Program


INTERFERENCE = """
param float theta;
qubit q = false;
hadamard(q);
phase(q, theta);
hadamard(q);
return measure(q);
"""


def generated(compilation):
    namespace = {}
    exec(python_source(compilation), namespace)
    return namespace


def test_param_is_contextual_and_readonly():
    assert compile_source("float param = 3.0; return param;").run()["outcomes"][0]["value"] == 3
    assert compile_source("float param(float x){return x;} return param(2.0);").run()["outcomes"][0]["value"] == 2
    with pytest.raises(DiagnosticError, match="read-only"):
        compile_source("param float theta; theta = 3.0;")


@pytest.mark.parametrize("source", [
    "param int t;", "param float[] t;", "param float t; input float t;",
    "void f(){param float t;}", "param float t; if(t>0){return true;} return false;",
    "param float t; while(t<2){}", "param float t; qubit[] q=new qubit[t];",
    "param float t; qubit q=superposition([false,true], probabilities:[t, 1.0-t]);",
    "param float t; float[] a=[0.0]; a[0]=t;", "param float t; return t % 2;",
])
def test_invalid_parameter_use_has_source_location(source):
    with pytest.raises(DiagnosticError) as caught:
        compile_source(source, path="invalid.qut")
    assert caught.value.span.path == "invalid.qut"
    assert caught.value.span.start.line == 1


def test_returned_float_sweep_needs_no_backend(monkeypatch):
    original = builtins.__import__

    def guarded(name, *args, **kwargs):
        if name.startswith("qiskit"):
            pytest.fail("classical output imported the backend")
        return original(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", guarded)
    template = compile_source("""
        param float t; input int depth;
        float scale(float x) { return -x / 2; }
        float a = t;
        for(int i=0; i<depth; i++){ a += scale(t); }
        return a + 1.0;
    """, inputs={"depth": 1})
    for run in (template.run_sweep, generated(template)["run_sweep"]):
        rows = run([{"t": 4}, {"t": -2}, {"t": 4}], shots=3)
        assert [row["result"]["outcomes"] for row in rows] == [
            [{"value": value, "count": 3, "probability": 1.0}] for value in (3.0, 0.0, 3.0)]
        assert rows[0]["result"]["execution"]["backend"] == "classical-output"


@pytest.mark.parametrize("bad", [{}, {"theta": 0, "extra": 0}, {"theta": True},
                                 {"theta": math.nan}, {"theta": math.inf}, {"theta": "1"}, [1]])
def test_invalid_point_precedes_any_execution(monkeypatch, bad):
    template = compile_source(INTERFERENCE)
    monkeypatch.setattr(Program, "to_qiskit", lambda *args: pytest.fail("invalid sweep built a circuit"))
    with pytest.raises(DiagnosticError, match="sweep point 1"):
        template.run_sweep([{"theta": 0}, bad])
    assert template.run_sweep([]) == []


def test_unbound_resource_report_counts_controlled_rotation_footprint():
    from qutes.resource_report import resource_report
    source = "param float t; qubit c=false; qubit q=false; if(c){phase(q,t);} return measure(q);"
    report = resource_report(compile_source(source), t_count=True)
    concrete = resource_report(compile_source(source.replace("param float", "input float"), inputs={"t": 0.7}))
    assert report["basis_gates"] == concrete["basis_gates"]
    assert report["totals"] == concrete["totals"]
    assert report["synthesis"]["status"] == "unavailable"
    assert "concrete rotation angles" in report["synthesis"]["reason"]


def test_concrete_only_tools_report_unbound_parameters():
    from qutes.source_debug import DebugShot
    from qutes.standalone import standalone_source
    with pytest.raises(DiagnosticError, match="concrete inputs"):
        DebugShot(INTERFERENCE, "interference.qut")
    with pytest.raises(ValueError, match="qutes build"):
        standalone_source(compile_source(INTERFERENCE))


def test_parameter_expression_failures_keep_span():
    template = compile_source("param float t;\nreturn 3.0 / t;", path="ratio.qut")
    with pytest.raises(DiagnosticError, match="sweep point 1") as caught:
        template.run_sweep([{"t": 2}, {"t": 0}])
    assert caught.value.span.path == "ratio.qut" and caught.value.span.start.line == 2
    with pytest.raises(DiagnosticError, match="finite"):
        compile_source("param float t; return t * t;").bind({"t": 1e200})


@pytest.mark.backend
def test_native_transpilation_and_concrete_equivalence():
    from qiskit import transpile
    from qiskit.quantum_info import Operator

    source = """
        param float theta; param float phi;
        float angle(float t, float p){ return -(+t * 2.0 - p) / 2.0; }
        qubit control=false; qubit q=false;
        hadamard(control); hadamard(q);
        if(control){phase(q,angle(theta,phi));}
        phase(q,theta);
        return measure(q);
    """
    template = compile_source(source)
    for build in (template.build, generated(template)["build"]):
        circuit, _ = build()
        assert {p.name for p in circuit.parameters} == {"theta", "phi"}
        transpiled = transpile(circuit.remove_final_measurements(inplace=False),
                               basis_gates=["u", "cx"], optimization_level=0)
        for values in ({"theta": 0.2, "phi": 0.9}, {"theta": -0.7, "phi": 1.4}):
            actual = transpiled.assign_parameters({p: values[p.name] for p in transpiled.parameters})
            concrete, _ = compile_source(source.replace("param float", "input float"), inputs=values).build()
            assert Operator(actual).equiv(Operator(concrete.remove_final_measurements(inplace=False)))


@pytest.mark.backend
def test_inverse_cleanup_and_result_only_parameters():
    from qiskit.quantum_info import Operator
    import numpy as np

    template = compile_source("""
        param float theta; param float offset;
        {qubit scratch=false; hadamard(scratch); phase(scratch, theta);}
        return offset + theta;
    """)
    for build, bind in [(template.build, template.bind),
                        (generated(template)["build"], generated(template)["bind"])]:
        symbolic, layout = build()
        assert {p.name for p in symbolic.parameters} == {"theta"}
        with pytest.raises(ValueError, match="bind"):
            layout.decode(0)
        point = {"theta": 0.71, "offset": 2}
        first = bind(point)
        point["theta"] = 0
        second = bind(point)
        bound, layout = first.build()
        assert layout.decode(0) == pytest.approx(2.71)
        assert second.build()[1].decode(0) == 2
        assert bound.num_parameters == 0 and symbolic.num_parameters == 1
        assert Operator(bound).equiv(Operator(np.eye(2 ** bound.num_qubits)))


@pytest.mark.backend
def test_sweep_transpiles_once_and_keeps_duplicates(monkeypatch):
    import qiskit
    from qiskit_aer.noise import NoiseModel, ReadoutError
    from unittest.mock import patch
    from contextlib import ExitStack

    with ExitStack() as spies:
        stages = [spies.enter_context(patch.object(compiler, name, wraps=getattr(compiler, name)))
                  for name in ("parse", "analyze", "construct", "lower", "physical_program")]
        transpiler = spies.enter_context(patch.object(qiskit, "transpile", wraps=qiskit.transpile))
        builds = []
        original = Program.to_qiskit

        def build(program):
            builds.append(program)
            return original(program)

        monkeypatch.setattr(Program, "to_qiskit", build)
        template = compile_source(INTERFERENCE)
        points = [{"theta": x} for x in (math.pi, 0, math.pi)]
        noise = NoiseModel()
        noise.add_all_qubit_readout_error(ReadoutError([[0, 1], [1, 0]]))
        for index, model in enumerate((None, noise), start=1):
            rows = template.run_sweep(iter(points), shots=16, seed=4, noise_model=model)
            assert [row["bindings"] for row in rows] == points
            expected = [True, False, True] if model is None else [False, True, False]
            assert [row["result"]["outcomes"] for row in rows] == [
                [{"value": value, "count": 16, "probability": 1.0}] for value in expected]
            assert transpiler.call_count == len(builds) == index
        assert all(stage.call_count == 1 for stage in stages)


@pytest.mark.backend
def test_cli_and_fresh_generated_module(tmp_path, capsys):
    source = tmp_path / "phase.qut"
    source.write_text(INTERFERENCE)
    module = tmp_path / "phase_circuit.py"
    assert main(["build", str(source), "-o", str(module)]) == 0
    capsys.readouterr()
    point = tmp_path / "point.json"
    point.write_text('{"theta": 0}')
    assert main(["run", str(source), "--bindings", str(point), "--shots", "4", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["outcomes"][0]["value"] is False
    script = """
import qutes.compiler
def reject(*args, **kwargs):
    raise AssertionError("generated artifact recompiled its embedded source")
qutes.compiler.compile_source = reject
import phase_circuit as module
assert [p.name for p in module.build()[0].parameters] == ['theta']
assert module.bind({'theta': 0}).build()[0].num_parameters == 0
assert module.run_sweep([{'theta': 0}], shots=4)[0]['result']['outcomes'][0]['value'] is False
"""
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1] / "src")}
    subprocess.run([sys.executable, "-c", script], cwd=tmp_path, env=env, check=True)


@pytest.mark.backend
def test_generated_module_can_respecialize_construction_inputs():
    source = "input int n; param float t; qubit[] q=new qubit[n]; phase(q[0], t); return measure(q);"
    module = generated(compile_source(source, inputs={"n": 1}))
    assert module["build"]({"n": 2})[0].num_qubits == 2
    assert module["build"]()[0].num_qubits == 1
    assert module["bind"]({"t": 0}, inputs={"n": 2}).run(shots=1)["outcomes"][0]["value"] == [False, False]
