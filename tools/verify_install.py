"""Verify the installed wheel, without checkout import paths or user-site packages."""

import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import sys
import tempfile


def main():
    import qutes
    from qutes.codegen import write_python
    from qutes.compiler import compile_source, dependency_versions
    from qutes.config import CompilerConfig
    from qutes.visualization import render
    import io

    root = Path(__file__).resolve().parents[1]
    installed = Path(qutes.__file__).resolve()
    if installed.is_relative_to(root / "src") or not installed.is_relative_to(Path(sys.prefix).resolve()):
        raise RuntimeError(f"expected isolated installed package, got {installed}")
    output = root / "artifacts" / "installation"
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="smoke-", dir=output) as temporary:
        folder = Path(temporary)
        source = folder / "smoke.qut"
        source.write_text('input int start;  quint n=start; int before=measure(n); n+=1; return [before,measure(n)]; ', encoding="utf-8")
        inputs = folder / "inputs.json"
        inputs.write_text('{"start":2}', encoding="utf-8")
        command = [sys.executable, "-I", "-m", "qutes", "run", str(source), "--inputs", str(inputs),
                   "--quint-bits", "3", "--shots", "8", "--seed", "17", "--json"]
        result = subprocess.run(command, cwd=folder, capture_output=True, text=True, check=True)
        cli = json.loads(result.stdout)
        assert cli["outcomes"] == [{"value": [2, 3], "count": 8, "probability": 1.0}]
        compilation = compile_source(source.read_text(), inputs={"start": 2}, config=CompilerConfig(quint_bits=3))
        manifest = folder / "suite.toml"
        manifest.write_text("[[case]]\nname='installed runner'\nsource='smoke.qut'\n"
                            "inputs={start=2}\n[[case.assert]]\nresult=[2,3]\n", encoding="utf-8")
        tested = subprocess.run([sys.executable, "-I", "-m", "qutes", "test", str(manifest), "--json"],
                                cwd=folder, capture_output=True, text=True, check=True)
        assert json.loads(tested.stdout)["cases"][0]["assertions"][0]["status"] == "passed"
        circuit, _ = compilation.build()
        assert all(register.name == "n" or register.name.startswith("n_") for register in circuit.qregs)
        assert circuit.cregs[0].name == "before"
        text = io.StringIO()
        view = render(compilation, print_circuit=True, stream=text, unfold=1, unfold_only="add")
        assert view["view"] == {"unfold": 1, "unfold_only": ["add"], "wire_view": "physical"}
        assert "n_0" in text.getvalue()
        artifact = folder / "generated.py"
        write_python(compilation, artifact)
        spec = importlib.util.spec_from_file_location("generated_smoke", artifact)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        outcomes = module.run({"start": 3}, shots=8, seed=17)["outcomes"]
        assert outcomes == [{"value": [3, -4], "count": 8, "probability": 1.0}]
        search = compile_source('input bool[] values; qubit good(qubit x){return x;} '
                                'qubit result=search(values,good); return measure(result);',
                                inputs={"values": [False, True]})
        search_artifact = folder / "search_generated.py"
        write_python(search, search_artifact)
        search_spec = importlib.util.spec_from_file_location("search_smoke", search_artifact)
        search_module = importlib.util.module_from_spec(search_spec)
        search_spec.loader.exec_module(search_module)
        search_result = search_module.run({"values": [True, True, False]}, shots=32, seed=17)
        assert sum(item['count'] for item in search_result['outcomes'] if item['value']) >= 28
        assert search_result['build']['artifact_schema'] == 5
        assert search_result['build']['searches'][0]['entries'] == 3
        reuse = compile_source('quint n=1; for(int i=0;i<12;i++){quint t=n+1; n+=1;} return measure(n);',
                               config=CompilerConfig(quint_bits=3))
        assert reuse.metadata['resources']['allocated_qubits'] == 6
        assert reuse.metadata['resources']['logical_allocated_qubits'] == 39
        assert reuse.run(shots=8)['outcomes'][0]['value'] == -3
        logical_view = render(reuse, print_circuit=True, stream=io.StringIO(), wire_view='logical')
        assert logical_view['view']['wire_view'] == 'logical'
        live = compile_source('quint i=superposition([0,1]);bool[] values=[false,true];qubit[] bits=[false,false];qubit[] alias=bits;hadamard(alias[0]);if(bits[0]){not(bits[1]);}qubit selected=values[i];return measure(bits);',
                              config=CompilerConfig(quint_bits=2))
        assert live.metadata['artifact_schema'] == 5
        assert live.metadata['language_version'] == '0.4'
        assert all(item['value'] in ([False,False],[True,True]) for item in live.run(shots=16,seed=17)['outcomes'])
        complex_output = compile_source('input complex value;return value/2.0;',inputs={'value':2+4j})
        assert complex_output.run(shots=2)['outcomes'][0]['value'] == 1+2j
    report = {"python": platform.python_version(), "platform": platform.platform(), "qutes": qutes.__version__,
              "installed_path": str(installed), "dependencies": dependency_versions(),
              "isolated_cli": "passed", "named_registers_and_selective_diagram": "passed", "generated_module_respecialization": "passed",
              "search_generated_module_respecialization": "passed", "physical_wire_reuse_and_logical_view": "passed",
              "v04_references_live_gates_coherent_index_complex_codec": "passed"}
    target = output / ("windows.json" if sys.platform == "win32" else "linux.json")
    target.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
