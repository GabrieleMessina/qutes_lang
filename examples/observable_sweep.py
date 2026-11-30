"""Estimate Pauli Z and Y for one phase sweep, with and without readout error."""
from math import cos, pi, sin
from pathlib import Path

from qiskit_aer.noise import NoiseModel, ReadoutError

from qutes.compiler import compile_source


def expectation(result):
    # Measurement false denotes the +1 eigenvalue, true denotes -1.
    return sum((-1 if row["value"] else 1) * row["probability"] for row in result["outcomes"])


def main():
    path = Path(__file__).with_suffix(".qut")
    source = path.read_text(encoding="utf-8")
    points = [{"theta": k * pi / 4} for k in range(5)]
    error = 0.1
    noise = NoiseModel()
    noise.add_all_qubit_readout_error(ReadoutError([[1 - error, error], [error, 1 - error]]))

    print("Pauli  theta    ideal  expected    noisy  expected noisy")
    for observable in ("Z", "Y"):
        template = compile_source(source, path=str(path), inputs={"measureY": observable == "Y"})
        ideal = template.run_sweep(points, shots=4096, seed=7)
        noisy = template.run_sweep(points, shots=4096, seed=7, noise_model=noise)
        for a, b in zip(ideal, noisy, strict=True):
            theta = a["bindings"]["theta"]
            theory = cos(theta) if observable == "Z" else -sin(theta)
            print(f"{observable:>5} {theta:6.3f} {expectation(a['result']):8.3f} {theory:8.3f}"
                  f" {expectation(b['result']):8.3f} {(1 - 2 * error) * theory:15.3f}")


if __name__ == "__main__":
    main()
