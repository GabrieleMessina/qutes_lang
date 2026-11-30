Qutes 2.0.2 compiles Qutes programs to Qiskit circuits. The portable CLI includes Python, the Qiskit Aer simulator and circuit-image export.

Open **Search costs** in the [playground](https://qutes-lang.org/play#search) and select **Compile and Analyze**. Inspect circuit width, live values, lookup and predicate costs, uncomputation and basis depth. Pin a baseline to compare reuse and accuracy settings. The same report is available with `qutes explain main.qut --resources --json`. Add `--t-count` for deterministic Clifford+T synthesis.

## Download the portable CLI

| Platform | Download | Tested on |
|---|---|---|
| Windows | [x64 ZIP](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-windows-x64.zip) | Windows Server 2022 |
| macOS | [Apple Silicon ZIP](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-macos-arm64.zip) · [Intel ZIP](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-macos-x64.zip) | macOS 15 |
| Linux | [x64 tar.gz](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-linux-x64.tar.gz) · [ARM64 tar.gz](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-linux-arm64.tar.gz) | Ubuntu 22.04 |

Extract the whole archive and open a terminal in the folder containing the executable. Keep the `_internal` folder beside it.

**Windows PowerShell**

```powershell
.\qutes.exe run examples\bell.qut --shots 64
```

**macOS and Linux**

```sh
./qutes run examples/bell.qut --shots 64
```

The Windows executable is unsigned. The macOS builds have no Developer ID signature or Apple notarization. [SHA-256 checksums for 2.0.2](https://github.com/GabrieleMessina/qutes_lang/releases/download/2.0.2/qutes-2.0.2-SHA256SUMS.txt)
