import json
from dataclasses import replace
from pathlib import Path

import pytest

from qutes import suite
from qutes.cli import main
from qutes.compiler import compile_source
from qutes.gates import Gate


BELL = "qubit a=superposition();qubit b=false;if(a){not(b);}return [measure(a),measure(b)];"
FAIR = "qubit a=superposition();qubit b=superposition();return [measure(a),measure(b)];"
START = "[[case]]\nname='user program'\nsource='main.qut'\n"
COURSE = Path(__file__).resolve().parents[1] / "resources/lessons/tutorial"


def grade(source, checks, **options):
    sources = {"main.qut": source, **options.pop("references", {})}
    doc = START + "".join("[[case.assert]]\n" + check + "\n" for check in checks)
    case, = suite.run_suite(doc, sources.__getitem__, **options)["cases"]
    return case["assertions"]


def test_full_distributions_and_joint_correlations():
    dist = "distribution=[{value=[false,false],probability=0.5},{value=[true,true],probability=0.5}]"
    checks = [dist, "correlation={left=0,right=1,relation='equal'}", "equivalent_to='other.qut'"]
    rows = grade(BELL, checks, references={"other.qut": "qubit unused=true;" + BELL})
    assert all(row["status"] == "passed" for row in rows)
    rows = grade(FAIR, checks, references={"other.qut": BELL})
    assert all(row["status"] == "failed" for row in rows)
    assert rows[0]["actual"]["total_variation_distance"] == pytest.approx(.5)
    assert rows[1]["actual"]["violation_probability"] == pytest.approx(.5)
    assert len(rows[2]["actual"]["reference_distribution"]) == 2


def test_decode_merges_feedforward_branches_and_checks_types():
    source = "qubit q=superposition();bool m=measure(q);if(m){not(q);}return measure(q);"
    rows = grade(source, ["result=false", "result=true", "result=0"])
    assert [r["status"] for r in rows] == ["passed", "failed", "failed"]
    assert len(rows[0]["actual"]["distribution"]) == 1


def test_resource_check_survives_an_unbound_circuit_parameter():
    source = "param float theta; qubit q=false; phase(q,theta); return measure(q);"
    output, cost = grade(source, ["result=false", "max_resources={physical_qubits=1}"])
    assert output["status"] == "not evaluated"
    assert "concrete circuit parameters" in output["error"]
    assert cost["status"] == "passed"


def test_each_resource_at_and_beyond_its_limit():
    costs = compile_source(BELL).metadata["resources"]
    for name in suite.METRICS:
        limit = costs[name]
        assert limit > 0
        rows = grade(BELL, [f"max_resources={{{name}={limit}}}", f"max_resources={{{name}={limit-1}}}"])
        assert [r["status"] for r in rows] == ["passed", "failed"]
        assert all(r["actual"] == {name: limit} for r in rows)


def test_cleanup_is_checked_on_outgoing_wire(monkeypatch):
    source = "qubit q=true;{qubit scratch=q;}qubit next=true;return measure(next);"
    compiled = compile_source(source)
    event, = [e for e in compiled.metadata["cleanup_annotations"] if e["name"] == "scratch"]
    assert compiled.metadata["wire_handoffs"]
    row, = grade(source, ["zero_after_cleanup='scratch'"])
    assert row["status"] == "passed"
    assert row["actual"] == [{"boundary": event["operation_end"], "max_leakage": 0}]
    # Replace the uncompute with an identity operation at the same boundary.
    ops = list(compiled.program.operations)
    ops[event["operation_end"] - 1] = Gate("phase", event["zero_bits"], angle=0)
    monkeypatch.setattr(suite, "compile_source", lambda *a, **kw: replace(
        compiled, program=replace(compiled.program, operations=tuple(ops))))
    row, = grade(source, ["zero_after_cleanup='scratch'"])
    assert row["status"] == "failed" and row["actual"][0]["max_leakage"] == 1


@pytest.mark.parametrize("n,limit", [(13, "wires"), (9, "branches"), (12, "entries")])
def test_simulator_limits_leave_resource_assertions_available(n, limit):
    source = "".join(f"qubit q{i}=superposition();" for i in range(n))
    source += "return [" + ",".join(f"measure(q{i})" for i in range(n)) + "];"
    rows = grade(source, ["result=false", "max_resources={physical_qubits=20}"])
    assert [r["status"] for r in rows] == ["not evaluated", "passed"]
    assert limit in rows[0]["error"]


def test_work_limit_and_unavailable_reference_are_local_to_the_check():
    rows = grade(BELL, ["result=true", "max_resources={measurement_bits=2}"], max_work=1)
    assert [r["status"] for r in rows] == ["not evaluated", "passed"]
    assert "work limit" in rows[0]["error"]
    rows = grade("return false;", ["equivalent_to='broken.qut'", "result=false"],
                 references={"broken.qut": "return ; invalid!!"})
    assert rows[0]["status"] == "not evaluated" and rows[0]["diagnostics"]
    assert rows[1]["status"] == "passed"


def test_file_resolution_cli_and_structured_diagnostics(tmp_path, monkeypatch, capsys):
    project = tmp_path / "project"
    project.mkdir()
    (project / "main.qut").write_text("input int n; quint x=n; x+=1; return measure(x);")
    (project / "qutes.toml").write_text("[qutes]\nquint_bits=3\n")
    (project / "peer.qut").write_text("input int n; return n-7;")
    manifest = project / "suite.toml"
    manifest.write_text(START + "inputs={n=3}\n[[case.assert]]\nresult=-4\n"
                        "[[case.assert]]\nequivalent_to='peer.qut'\n")
    monkeypatch.chdir(tmp_path)
    assert main(["test", str(manifest), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["passed"]
    assert main(["test", str(manifest)]) == 0
    assert "expected" in capsys.readouterr().out
    (project / "main.qut").write_text("return missing;")
    assert main(["test", str(manifest), "--json"]) == 1
    report = json.loads(capsys.readouterr().out)
    assert report["cases"][0]["diagnostics"][0]["span"]["path"] == "main.qut"


@pytest.mark.parametrize("document", ["[[bad", "", START, START+"[[case.assert]]\nresult=nan",
    START+"[[case.assert]]\nmax_resources={typo=4}", START+"[[case.assert]]\ndistribution=[{value=true,probability=0.3}]"])
def test_malformed_manifest_returns_a_serializable_failure(document):
    report = suite.run_suite(document, lambda _: BELL)
    assert not report["passed"]
    json.dumps(report, allow_nan=False)


@pytest.mark.parametrize("topic", ["registers", "qiskit"])
def test_tutorial_grades_the_edit_not_the_starter(topic):
    manifest = COURSE / (topic + ".toml")
    starter = suite.suite_file(manifest)
    assert not starter["passed"]
    if topic == "registers":
        assert [r["status"] for r in starter["cases"][0]["assertions"]] == ["passed", "failed"]
    def solution(name):
        return (COURSE / name).read_text().replace("exchange = false", "exchange = true").replace(
            "[measure(high), measure(low)]", "[measure(low), measure(high)]").replace("flipRight = false", "flipRight = true")
    assert suite.run_suite(manifest.read_text(), solution)["passed"]

def test_editor_inputs_yield_to_case_inputs_and_work_can_only_be_tightened():
    doc = START + "inputs={b=true}\n[[case.assert]]\nresult=[true,true]\n"
    source = "input bool a; input bool b; return [a,b];"
    assert suite.run_suite(doc, lambda _: source, default_inputs={"a": True, "b": False})["passed"]
    assert "max_work" in suite.run_suite(doc, lambda _: source, max_work=8_000_001)["error"]
