# Circuit parameters

A top-level `param float theta;` declares a read-only scalar real value with a
source name. The declaration follows the same declaration-order and name rules
as a global. Elsewhere `param` is available as an ordinary identifier.

Construction specializes `input` values and expands control flow. Circuit
parameters survive construction, lowering, inverse scheduling, and physical
wire allocation. They can flow through float locals, function arguments and
returns, unary signs, and binary addition, subtraction, multiplication and
division. A symbolic float may supply a phase angle in radians or the script's
scalar float result. Conditions, loop bounds, allocation sizes, array elements,
preparation weights and complex conversions require the existing concrete types
and stages. Unsupported uses have source-located diagnostics.

Each emitted circuit uses a single native Qiskit parameter for every name used
in its gates, exposed through `circuit.parameters`. The Qutes result layout records
names used only for a classical return. The schema-6
artifact embeds the native parameterized gate schedule and the expression steps
needed for binding. Classical-input respecialization recompiles the embedded
source. Both build paths accept numeric parameter bindings after compilation.
Concrete programs continue to emit schema 5.

A Qutes binding maps every declared parameter to one finite real value, using
the same numeric conversion as float inputs. Binding also checks intermediate
arithmetic for division by zero and nonfinite values. `bind(values).build()`
returns a bound circuit and a result layout with its float result resolved.
For direct Qiskit use, call `assign_parameters` on the circuit or its transpiled
form and pass only the parameters it contains.

`run_sweep(points, shots=1024, seed=None, noise_model=None)` accepts an iterable
of complete bindings. It validates all points before simulation. Each measured
sweep builds and transpiles once for its Aer simulator. Each output record has
the normalized bindings and the usual Qutes result with outcomes, execution
details and build metadata. Duplicate points are independent experiments in input
order. An empty sweep returns an empty list. Programs without measurements can
return bound values without loading Qiskit. The optional noise model is a Qiskit
Aer NoiseModel and uses the same per-point shot count as the ideal simulator.

The resource report counts the gate structure of unbound circuits. Clifford+T
synthesis requires concrete angles. For a parameterized program, use the Python
API or `qutes build` to obtain the circuit. Playground standalone export and
source-level stepping currently require concrete programs.
