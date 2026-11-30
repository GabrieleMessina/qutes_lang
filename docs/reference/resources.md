# Circuit resources

Open [Search costs](https://qutes-lang.org/play#search) and choose **Compile and Analyze**. In the Resources tab, click a line number to locate the instruction. Pin the report, change the search failure bound from `0.01` to `0.0001`, and compile again. The two reports use the same source and inputs. The Circuit tab lets you inspect the analyzed circuit even above the browser's simulation limit.

In a directory containing your program and its configuration, run:

```sh
qutes explain main.qut --resources
qutes explain main.qut --resources --no-wire-reuse --json
qutes explain main.qut --t-count --synthesis-epsilon 0.000001 --json
```

Add `--inputs inputs.json` for programs with bound inputs. The JSON output adds `resource_report` to the ordinary explain metadata. Its version, source and input fingerprints, configuration and basis identify the comparison. The playground prints the corresponding commands for both configurations.

## Reading the report

- **Circuit wires** is the width of the emitted circuit after applying the chosen reuse setting. **Logical qubit allocations** counts every logical bit allocated during compilation. The first **peak live qubits** marks the earliest schedule boundary with the greatest overlap of logical lifetimes. The names show which values were still needed there.
- **Temporary allocations** groups logical bits in released storage and retained search scratch by allocation site. A large cumulative allocation can reuse a small set of circuit wires.
- **Source breakdown** gives gates owned directly by an instruction and totals including its children. Function calls have a call-site line. Uncomputation is a subset of these gates. For search, the phase breakdown includes coherent collection lookup, the predicate, initial index preparation, and amplification. The predicate list counts every forward and inverse invocation individually.
- **Basis gates** uses the versioned, ancilla-free, all-to-all H, X, Rz and CX decomposition. Arithmetic and multi-controlled operations expand into this basis. Two-qubit gates count CX. Depth counts parallel layers over shared circuit wires and classical measurement dependencies. Measurement occupies one layer on each measured wire. Each compiled guarded operation is counted once regardless of its outcome. The circuit total includes every operation even when the diagram shows a limited prefix.
- **T-count** sums T and T† for this decomposition. Exact quarter turns use Clifford+T directly. Other Rz gates use seeded Ross–Selinger synthesis at equal shares of the circuit-wide operator-norm tolerance. This tolerance controls rotation approximation. The search failure bound controls the amplification circuit. The report records synthesis settings and gives a reason if the work budget is exhausted.

A fault-tolerant hardware estimate would also require physical error rates, an error-correcting code and a hardware layout.
