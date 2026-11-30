# Testing your Qutes programs

Run `qutes test suite.toml` from a source installation containing this feature, or run `python tools/qutes.py test suite.toml` in the checkout. Add `--json` for automation. Exit status 0 means every assertion passed. Each report includes the expected value, observed evidence and status. Compiler diagnostics retain their source locations.

Save the following as `bell.toml` next to a `bell.qut` that returns the two measured bits of a Bell pair.

```toml
[[case]]
name = "Bell pair"
source = "bell.qut"

[[case.assert]]
distribution = [
  { value = [false, false], probability = 0.5 },
  { value = [true, true], probability = 0.5 },
]

[[case.assert]]
correlation = { left = 0, right = 1, relation = "equal" }

[[case.assert]]
max_resources = { physical_qubits = 2, measurement_bits = 2 }
```

Use one or more `[[case]]` tables. Each contains a name, a source path and one or more `[[case.assert]]` tables. Give any assertion a readable `label`. Supply construction inputs with a case-level `inputs = {start = 2}`. Both program paths resolve relative to the suite. Each source uses its adjacent `qutes.toml`.

| Assertion | Meaning |
| --- | --- |
| `result = [true, false]` | The full decoded return value has ideal probability one. Values use Qutes JSON output conventions. |
| `distribution = [...]` | Check distinct outcomes with probabilities summing to one. Omitted outcomes have expected probability zero. |
| `correlation = {left = 0, right = 1, relation = "different"}` | Two zero-based returned array positions have the specified relation. Use `equal` or `different`. |
| `equivalent_to = "other.qut"` | Compare the complete joint return distributions of the two sources for this case’s inputs. Add cases to cover additional inputs. Relative phase can require a different measurement basis to become observable. |
| `zero_after_cleanup = "scratch"` | Inspect the outgoing wires of every matching cleanup event. Report the worst nonzero probability in any reachable branch before the next wire owner uses them. |
| `basis = {register = "high", value = true}` | Inspect a live, top-level, single-qubit binding in the computational basis at program end. |
| `max_resources = {gate_applications = 8, scheduled_operations = 10}` | Set inclusive limits on these metrics, `physical_qubits` or `measurement_bits`. These are compiler estimates before routing and device decomposition. |

The grader calculates ideal probabilities by following measurement branches and feedforward. It compares complete distributions by total variation distance with a tolerance of `1e-9`. Output and correlation checks concern values a device can sample. Exact probabilities and internal state inspection come from the simulator. The runner submits no hardware jobs.

Exact simulation is bounded to 12 physical wires (or a smaller configured limit), 256 branches, 262,144 live branch amplitudes per frontier, and 8 million work units. A limit produces **not evaluated** and a nonzero exit. Independent compiler resource assertions still run. A browser can impose tighter limits. Each suite admits up to 128 cases with 64 assertions each.

## Use the grader from Python

```python
from pathlib import Path
from qutes.suite import suite_file

report = suite_file(Path("bell.toml"))
print(report["passed"])
```

For an editor, call `qutes.suite.run_suite(document, read_source, config_for)`. The first argument is TOML text. The source callback receives each manifest-relative path and returns the current source text. The optional configuration callback returns a `CompilerConfig` or `None`. An editor can pass its input object as `default_inputs`; explicit case inputs take precedence. The report contains `passed`, `cases`, and per-assertion `status`, `expected`, `actual` and `capability`. Invalid inputs and limits include an English error message.

## Grade a tutorial edit

From the repository root, run `qutes test resources/lessons/tutorial/registers.toml` or `qutes test resources/lessons/tutorial/qiskit.toml`. The supplied programs are the exercise starters. Copy the tutorial folder to edit them independently. In the workbook, **Check exercise** grades the current edit using the same manifest. The Bell exercise expects two opposite pairs with equal ideal probability. A 35/29 split in 64 shots has no effect on the grade.
