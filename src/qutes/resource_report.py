"""Source-attributed circuit accounting shared by the CLI and playground."""
from collections import Counter, defaultdict
from hashlib import sha256
from heapq import heappop, heappush

from qutes.backend_ops import applications
from qutes.diagnostics import DiagnosticError
from qutes.gates import Measurement
from qutes.resource_basis import VERSION, basis
from qutes.resource_synthesis import DEFAULT_EPSILON, synthesize
from qutes.serialization import json_text


def location(span):
    if span:
        return {"line": span.start.line, "column": span.start.column,
                "start": span.start.offset, "end": span.end.offset}
    return None


def allocation_report(program):
    changes = Counter()
    intervals = program.wire_allocation.intervals
    for lifetime in intervals:
        changes[lifetime.start] += 1
        changes[lifetime.end] -= 1
    active = peak = 0
    point = None
    for boundary, delta in sorted(changes.items()):
        active += delta
        if active > peak:
            peak, point = active, boundary
    live = {i.logical for i in intervals if i.start <= point < i.end} if peak else set()
    values, temporaries = [], Counter()
    for item in program.allocations:
        live_bits = sorted(live.intersection(item.bits))
        if live_bits:
            values.append({"name": item.name, "logical_bits": live_bits, "source": location(item.span)})
        width = len(item.bits) if item.released else len(item.scratch_bits)
        if width:
            temporaries[item.span] += width
    where = None
    if point is not None and point < len(program.operations):
        where = location(program.operations[point].span)
    if where is None and values:
        where = values[0]["source"]
    return ({"qubits": peak, "operation_boundary": point, "source": where, "values": values},
            [{"source": location(span), "qubits": count} for span, count in temporaries.most_common()])


def row(kind, label, span, parent):
    return {"kind": kind, "label": label, "source": location(span), "parent": parent,
            "own_gates": 0, "gates": 0, "two_qubit_gates": 0, "cleanup_gates": 0}


def sweep(regions):
    starts = defaultdict(list)
    depths = {}
    for region in regions:
        depths[region.id] = 1 + depths.get(region.parent, 0)
        if region.operation_end > region.operation_start:
            starts[region.operation_start].append((-depths[region.id], -region.id, region.operation_end))
    pending = []

    def owner(index):
        for entry in starts.get(index, ()):
            heappush(pending, entry)
        while pending and pending[0][2] <= index:
            heappop(pending)
        return -pending[0][1] if pending else None
    return owner


def resource_report(compilation, *, t_count=False, epsilon=DEFAULT_EPSILON):
    program = compilation.program
    meta = compilation.metadata
    resources = meta["resources"]
    peak, temporaries = allocation_report(program)
    regions = program.regions
    rows = [row(r.kind, r.label, r.span, r.parent) for r in regions]
    instructions = {}
    region_at = sweep(regions)
    cleanup_delta = Counter()
    for annotation in meta["cleanup_annotations"]:
        cleanup_delta[annotation["operation_start"]] += 1
        cleanup_delta[annotation["operation_end"]] -= 1
    search_rows = {}
    for info in program.searches:
        search_rows[info["storage_id"]] = {
            "source": location(program.allocations[info["storage_id"]].span),
            "oracle_calls": info["oracle_calls"], "phases": Counter(),
            "predicate_gates_per_call": [0] * info["oracle_calls"],
            "replayed_predicate_gates": 0, "cleanup_gates": 0}
    search_ends = {info["storage_id"]: info["operation_end"] for info in program.searches}
    wire_ready = [0] * program.qubit_count
    snapshot_ready = [0] * program.classical_bit_count
    gate_counts, rotations = Counter(), Counter()
    source_lines = compilation.source.splitlines()
    gate_total = cleanup_total = cleanup_active = 0
    for index, op in enumerate(program.operations):
        cleanup_active += cleanup_delta[index]
        parent = region_at(index)
        span = op.span or (regions[parent].span if parent is not None else None)
        key = parent, span
        if key not in instructions:
            instructions[key] = len(rows)
            label = source_lines[span.start.line - 1].strip()[:120] if span else "Generated instruction"
            rows.append(row("instruction", label, span, parent))
        entry = rows[instructions[key]]
        if isinstance(op, Measurement):
            for bit, dest in zip(op.qubits, op.classical_bits, strict=True):
                level = wire_ready[bit] + 1
                wire_ready[bit] = snapshot_ready[dest] = level
            continue
        read = {bit for bit, _ in op.classical_controls}
        for predicate, _ in op.conditions:
            read.update(predicate.bits)
        guard_level = max((snapshot_ready[bit] for bit in read), default=0)
        subtotal = 0
        for app in applications(op):
            if len(app.controls) > 18:
                raise DiagnosticError("Q4001", "resource basis expansion exceeds the analysis limit", span)
            for name, bits, angle in basis(app):
                subtotal += 1
                gate_total += 1
                if gate_total > 1_000_000:
                    raise DiagnosticError("Q4001", "resource basis expansion exceeds one million gates", span)
                level = 1 + max(guard_level, *(wire_ready[bit] for bit in bits))
                for bit in bits:
                    wire_ready[bit] = level
                gate_counts[name] += 1
                if name == "cx":
                    entry["two_qubit_gates"] += 1
                if name == "rz" and t_count:
                    rotations[angle] += 1
        entry["own_gates"] += subtotal
        entry["gates"] += subtotal
        cleanup = cleanup_active > 0 or op.search_uncompute
        if cleanup:
            entry["cleanup_gates"] += subtotal
            cleanup_total += subtotal
        if op.search_phase:
            search = search_rows[op.search_id]
            search["phases"][op.search_phase] += subtotal
            if cleanup:
                search["cleanup_gates"] += subtotal
            if op.oracle_call >= 0:
                if index < search_ends[op.search_id]:
                    search["predicate_gates_per_call"][op.oracle_call] += subtotal
                else:
                    search["replayed_predicate_gates"] += subtotal
    for entry in reversed(rows):
        if entry["parent"] is not None:
            parent = rows[entry["parent"]]
            for key in ("gates", "two_qubit_gates", "cleanup_gates"):
                parent[key] += entry[key]
    functions = {}
    for entry in rows:
        if entry["kind"] == "function":
            summary = functions.setdefault(entry["label"], {"calls": 0, "gates": 0, "two_qubit_gates": 0,
                                                           "cleanup_gates": 0, "call_sites": []})
            summary["calls"] += 1
            summary["call_sites"].append(entry["source"])
            for key in ("gates", "two_qubit_gates", "cleanup_gates"):
                summary[key] += entry[key]
    totals = {"circuit_wires": program.qubit_count, "logical_qubits": resources["logical_allocated_qubits"],
              "peak_live_qubits": peak["qubits"], "scheduled_operations": len(program.operations),
              "measurements": resources["measurement_bits"], "cleanup_events": len(meta["cleanup_annotations"]),
              "gates": gate_total, "two_qubit_gates": gate_counts["cx"], "depth": max(wire_ready, default=0),
              "cleanup_gates": cleanup_total, "oracle_calls": resources["search_oracle_calls"]}
    report = {"schema": 1, "compiler_version": meta["compiler_version"], "basis": VERSION,
              "source_sha256": meta["source_sha256"], "inputs_sha256": sha256(json_text(compilation.inputs).encode()).hexdigest(),
              "config": program.config.to_dict(), "totals": totals, "basis_gates": dict(gate_counts),
              "peak": peak, "temporaries": temporaries, "regions": rows, "functions": functions,
              "searches": list(search_rows.values())}
    if t_count:
        report["synthesis"] = synthesize(rotations, epsilon)
    return report


def format_report(report):
    lines = [f"Resources · {report['basis']}"]
    for key, value in report["totals"].items():
        lines.append(f"{key.replace('_', ' ').capitalize()}: {value}")
    peak = report["peak"]
    if peak["source"]:
        names = ", ".join(v["name"] for v in peak["values"])
        lines.append(f"First peak on line {peak['source']['line']}: {names}")
    for item in report["temporaries"]:
        lines.append(f"Temporary qubits on line {item['source']['line']}: {item['qubits']}")
    for name, info in report["functions"].items():
        lines.append(f"Function {name}: {info['calls']} calls, {info['gates']} basis gates including children")
    for item in report["regions"]:
        if item["gates"]:
            line = item["source"]["line"] if item["source"] else "?"
            lines.append(f"  {item['kind']} {item['label']} (line {line}): {item['gates']} gates, "
                         f"{item['two_qubit_gates']} CX, {item['cleanup_gates']} cleanup gates")
    for item in report["searches"]:
        lines.append(f"Search: {dict(item['phases'])}; predicate gates per call: {item['predicate_gates_per_call']}")
    if "synthesis" in report:
        s = report["synthesis"]
        lines.append(f"T-count: {s['t_count'] if s['status'] == 'available' else s['reason']} "
                     f"({s['method']}, seed {s['seed']}, circuit tolerance {s['circuit_epsilon']})")
    return "\n".join(lines)
