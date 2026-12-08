# Validation evidence

Record commands, results, environment, and what each check does NOT establish.

## V001 — 2026-10-30 — Environment and documentation bootstrap

- `git --version`: 2.50.1.windows.1.
- `& C:\ProgramData\anaconda3\python.exe --version`: Python 3.13.5.
- Import/version inspection succeeded for Qiskit 2.3.0, Aer 0.17.2, NumPy 2.1.3,
  and pytest 8.3.4. This establishes imports only, not circuit compatibility.
- PATH aliases `python`/`py` failed; use the explicit interpreter above.
- No implementation tests exist yet. Documentation bootstrap is not a compiler
  milestone or a quantum correctness result.

## V002 — 2026-10-30 — M1 executable foundation

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **37 passed**, 63 external IBM-runtime deprecation warnings, 5.35 seconds.
Artifacts: `artifacts/checks/run-49cp5tqo/results.xml` and `environment.json` (ignored).

Coverage: exhaustive small-width signed addition/rotation codecs, text/alphabet
boundaries, configuration precedence, full operator comparison for constant
addition, random complex states entangled with reference qubits for register
addition/rotation, correlated copies, scratch cleanup including a deliberately
incorrect inverse omission, non-consuming repeated measurement, retained snapshots,
signed wraparound after measurement, and classical feedforward. State comparisons
use 1e-10 tolerances; supported sampling outcomes use fixed seeds. This is not a
statistical validation of all sampling probabilities.

The 33-case source manifest has structural/configuration checks, NOT compiler
semantic execution. Oracle/probe tests do not prove general cleanup synthesis.
Fresh dependency installation and Linux remain unverified. Initial raw pytest run
failed one temporary-directory fixture; the runner fixes that environment issue.

## V003 — 2026-10-30 — Parser and complete current suite

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **102 passed**, 63 external IBM-runtime deprecation warnings, 5.60 seconds.
Artifacts: `artifacts/checks/run-kaa1s_hp/results.xml` and `environment.json` (ignored).

Includes all V002 checks plus all 33 corpus syntax cases, operator precedence and
associativity, function/array/control-flow shapes, Unicode escapes, comments,
invalid literals, source locations, EOF/truncated source, deep expressions/blocks,
flat deep ASTs, CLI JSON/text output, missing/invalid-UTF8 files, and the checkout
entrypoint. The frontend subset previously passed 82 tests with backend excluded.

Bounds: parser validation does not check names, types, return paths, staging,
effects, or cleanup. The acceptance manifest has 17 intended valid programs, 2
lex/parse failures, and 14 intended semantic failures. Those semantics have not
been executed. No hardware, clean-install, or cross-platform verification yet.

## V004 — 2026-10-30 — Typed frontend

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **173 passed**, 63 external IBM-runtime deprecation warnings, 7.02 seconds.
Artifacts: `artifacts/checks/run-6fjunpjd/results.xml` and `environment.json`.

New evidence covers the 33-case corpus through the frontend (cleanup deliberately
excluded), lexical scope/readonly effects, invalid entry/returns, call recursion,
coherent predicate dependencies, stage changes inside loops, runtime helper
specialization, branch shape merges, integer conversions, short-circuiting,
classical division conventions, deterministic IR, and analysis CLI/config handling.
This does NOT establish source execution, circuit construction, or automatic cleanup.

## V005 — 2026-10-30 — Bounded symbolic construction

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **216 passed**, 63 external IBM-runtime deprecation warnings, 6.39 seconds.
Artifacts: `artifacts/checks/run-ugle3txd/results.xml` and `environment.json`.

New coverage: all 17 positive examples construct, pure classical functions/loops
execute, calls/loops disappear from executable construction bodies, early returns,
readonly borrow aliases, fresh local identities, helper ownership moves, classical
array copying, retained measurement snapshots, input shape/range errors, global
loop/step/memory budgets, dynamic shape joins, indexed helper evaluation once,
quantum foreach materialization once, and construction CLI JSON inputs.

Limits: symbolic construction does not prove physical correctness of storage
reuse, automatic uncomputation, branch cleanup, or measurement boundaries. No
source-generated Qiskit circuit executes yet. Existing manually constructed
backend probes remain the only circuit-level evidence.

## V006 — 2026-10-30 — Cleanup schedules and reversible gate emission

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **267 passed**, 63 existing external warnings, 7.23 seconds.
Artifacts: `artifacts/checks/run-6f8zch2u/results.xml` and `environment.json`.
Targeted command adding `tests/test_cleanup.py tests/test_gates.py`: 51 passed.

New evidence covers automatic cleanup schedules executed as Qiskit circuits,
checked against independent complete complex-state expectations. Includes changed
source versions, multiple inputs, released intermediate reconstruction, reversible
overwrite, preserved reference entanglement, zeroed scratch, forbidden cyclic
cleanup, root escape rejection, rollback, and budget/depth diagnostics. Arithmetic
has exhaustive small-width full operators and entangled controlled-operation tests.

This advances beyond manual probes, but does NOT establish source compilation,
measurement-safe cleanup, whole-program acceptance, hardware execution, clean
installation, or cross-platform compatibility. Those remain separate tasks.

## V007 — 2026-10-30 — Scalar source lowering and explicit measurement cleanup

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **312 passed**, 65 external IBM runtime warnings, 7.63 seconds.
Artifacts: `artifacts/checks/run-ogcuhmp_/results.xml` and `environment.json`.
Targeted source/measurement run with `--capture=sys`: 45 passed in 4.97 seconds.

New evidence: source cases A001-A006/A010-A012 match exact ideal distributions;
all 16 negative examples produce the intended category. Compiler-generated
coherent circuits match full complex-state expectations for changed inputs,
nested arithmetic, and cleaned scratch. Helpers transfer owned results without
hidden root escapes. Expanded loops retain distinct snapshots and clean locals.

Measurement checks enumerate projected branches and compare full conditional
states/probabilities, including entangled references. They cover stable snapshots,
post-measurement updates, reconstruction of older dependencies, measured-root
overwrite/cleanup, indirect-observation rejection, and repeated observations.
Aer executes a source snapshot example and a dynamic checkpoint circuit; density
matrix output confirms the released measured register is zero.

Failed artifacts: run-oxwgjt3f and run-xz6bk5jo (Aer DLL collection failure under
Windows descriptor capture); run-e_oe6q1q (three corrected test-fixture issues).
The runner now uses Python stream capture on Windows. Clean installation and
Linux remain unverified. Dynamic source branches, quantum collections, and the
full CLI still await implementation; this is not full-language release evidence.

## V008 — 2026-10-31 — Coherent source control flow

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **377 passed**, 65 external warnings, 9.16 seconds.
Artifacts: `artifacts/checks/run-j2oaqi3_/results.xml` and `environment.json`.
Targeted initial source/control integration: 101 passed in 6.63 seconds.

New evidence includes all six signed comparisons at widths 1-3 on arbitrary
complex amplitudes entangled with a reference, preserving inputs and zeroing
comparison scratch. Signed constants, literal-left/identical operands, Boolean
operations, and compound predicates have independent expected semantics.

Full-state source tests cover nested branches, conditional overwrite of known and
derived values, branch-local cleanup after predicate inputs change, functions and
loops inside controls, contradictory controls, and rejected unknown-root overwrite.
A008/A009 now match the exact acceptance distributions. A007/A013-A017 remain
pending. No hardware, clean-install, cross-platform, or full release claim.

## V009 — 2026-10-31 — Quantum collections and text

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **405 passed**, 65 external warnings, 9.83 seconds.
Artifacts: `artifacts/checks/run-191pxd3d/results.xml` and `environment.json`.

New evidence: A013-A017 exact source distributions; array copy/updates, correlated
storage, whole-array replacement, conditional assignment, helper ownership, empty
arrays, string-index observation, text snapshots, length-aware equality, coherent
text assignments, string-array element length propagation, per-element branch
joins, default empty strings, Unicode alphabets, self-permutation correlations,
character views, local text cleanup, and early quantum type-width resource errors.

Failed runs: run-ep9o5vq1 (invalid two-bit constant in a new fixture), run-p65z4ney
(new test incorrectly assumed string foreach support). Corrected the tests to the
existing contract; no acceptance requirement was removed. Physical-state tests
verify correlations and cleaned local storage. A007 measured feedforward, full
execution tooling, clean installation, Linux, and release audit remain pending.

## V010 — 2026-10-31 — Same-circuit feedforward and complete corpus execution

Command: `& C:\ProgramData\anaconda3\python.exe tools/check.py -q`.
Result: **529 passed**, 100 existing external-plugin warnings, 16.22 seconds.
Artifacts: `artifacts/checks/run-indfpw84/results.xml` and `environment.json`.
Earlier targeted feedforward run: 118 passed in 10.93 seconds.

All 17 positive source examples now execute through Qiskit transpilation and Aer
with fixed seeds and the expected output support; their ideal probabilities also
have exact projected-branch tests. All 16 negative examples retain their diagnostics.
Backend sampling checks output support/semantics, not a statistical confidence
claim about every probability. Exact comparator tests use independent Python
signed comparisons for widths 1-5 and constants beyond the measured range.

Additional evidence covers immutable snapshots, classical/quantum nesting with
preserved unmeasured coherence, branch-wide overwrite guards, helper predicates,
text length/alphabet/index behavior, conditional collections, short-circuit effect
diagnostics, anonymous measured/unobserved roots, and hidden-root escape rejection.

No CLI/build artifact, clean-install, Linux, hardware, or complete release evidence
is claimed yet. T012 must validate those delivery requirements separately.

## V011 — 2026-10-31 — Delivery, clean installation, and V1 audit

Final full suites:

- Windows: `& .\.venv\Scripts\python.exe tools/check.py -q` — **577 passed**,
  no warnings, 29.83 seconds. Artifacts: `artifacts/checks/run-o9kdw90c`.
- Debian/WSL: `artifacts/linux-venv/bin/python tools/check.py -q` from the mounted
  workspace — **577 passed**, no warnings, 36.90 seconds. Artifacts:
  `artifacts/checks/run-w6545yxc`.

Both use Python 3.13.5, Qiskit 2.3.0, Aer 0.17.2, NumPy 2.1.3, pytest 8.3.4,
and the corrected requirements-dev.lock, including psutil 7.0.0. The environments
were created inside the workspace without system/user-site packages. No global
package changes. Linux platform is Debian glibc 2.41 under WSL2 kernel 6.6.87.2.

Packaging and installed API checks (run with the corresponding environment Python):

```text
python -m pip install --only-binary=:all: -r requirements-dev.lock
python -m pip wheel --no-build-isolation --no-deps . -w dist
python -m pip install --no-index --no-deps --force-reinstall dist/qutes_lang-0.1.0.dev0-py3-none-any.whl
python -I tools/verify_install.py
python -m pip check
```

Windows and Linux installed-wheel smoke checks pass. The checker verifies the
imported module belongs to the isolated installation, invokes the public CLI with
isolated Python imports from a different working directory, and executes generated
Python with new inputs. Evidence: `artifacts/installation/windows.json` and
`linux.json`. Both dependency checks report no broken requirements. The wheel is
pure Python; final code wheel SHA256:
`5152f42594e06341878c2bd51ab93b40a91c10d94d2f961c5a22425d131a2246`.
Documentation-only source-package updates do not change the tested compiler code.
The source distribution also builds a wheel with `pip wheel --no-build-isolation
--no-deps dist/qutes_lang-0.1.0.dev0.tar.gz -w artifacts/sdist-wheel`. An archive
inventory check confirms the guide, examples, acceptance cases, independent backend
probes, smoke checker, and CI are included, with no environment/artifact/Git files.
Both wheels match all 24 current compiler Python source files byte for byte.

A separate Windows `artifacts/core-venv` contains only pip and qutes-lang. Its
isolated `python -m qutes check` and `build` commands succeed without the backend;
`run --json` returns Q5001 with installation guidance. Main parameter type checks
distinguish bool/float from int even when Python compares their values as equal.

New delivery coverage: all 17 accepted source cases execute from generated Python;
seven guide examples execute; mutable snapshots retain their old values; signed
arrays preserve ordering; generated input changes rebuild sizes/loops; deterministic
artifacts include guarded cleanup and embedded source; overwrite protection preserves
user files; missing backends and backend failures have diagnostics; preflight and
post-transpile guards prevent oversized simulation. Large classical integers round-
trip without global Python digit-limit changes, including explicitly raised memory
budgets. The test oracle remains independent of backend gate expansion.

Attempts and corrections:

- Initial integration: 565 passed on the original host (run-4l_y7mpa), with 121
  external plugin warnings. Clean environments eliminate those unrelated warnings.
- A JSON-depth regression initially expected the host recursion limit to reject
  2,000 nested arrays (run-tg7h0zgo). Added a deterministic 512-level input bound;
  targeted checks and final suites pass.
- venv ensurepip failed in the host's unwritable temp folder; task-local TEMP/TMP
  under artifacts/install-temp fixed it. Restricted DNS required normal approved
  network access for package downloads.
- The original psutil 5.9.0 pin required unavailable MSVC on Python 3.13. Changed
  to the wheel-backed 7.0.0 pin, then completed fresh Windows and Linux installs.
- Earlier clean suites (575 Windows / 576 Linux) preceded the final deterministic
  and raised-integer-budget regressions; the 577-test runs supersede them.

The complete requirement audit is docs/release-audit.md. Python 3.12 is configured
in the Windows/Linux CI matrix, but was not run locally. Hosted CI has not run;
there is no remote. No hardware, noisy simulation, public release, independent
human review, or formal proof of arbitrary programs is claimed.

## V012 — 2026-11-01 — Console and image circuit diagrams

- Final Windows workspace: `& .\.venv\Scripts\python.exe tools/check.py -q` with
  `MPLCONFIGDIR` pointing to `artifacts/matplotlib`: **596 passed**, no warnings,
  28.72 seconds. Artifacts: `artifacts/checks/run-7rwonw51`.
- Linux: `artifacts/linux-venv/bin/python tools/check.py -q tests/test_visualization.py
  tests/test_cli.py`, with project-local MPLCONFIGDIR: **28 passed**, no warnings,
  14.28 seconds. Artifacts: `artifacts/checks/run-m6j_f4sr`. This was targeted Linux
  validation; the preceding full Linux suite remains V011.
- Built/reinstalled the wheel in both existing isolated environments. Exercised the
  installed Windows `qutes.exe run ... --print-circuit --save-circuit ...` and SVG
  check command; Linux `python -I -m qutes check ... --print-circuit --save-circuit
  ... --circuit-format svg` passed too. Windows pip check reports no broken requirements.

Coverage includes all four full commands, normal/JSON console streams, ASCII
fallback, measured conditions and cleanup, PNG/SVG validity, empty classical
programs, binding-specific names, repeated writes, unrelated-file preservation,
missing dependencies, output errors, size guards, partial figure cleanup, and
verification that rendering neither simulates nor changes the circuit.

Manually inspected generated feedforward and coherent_if PNGs in
`artifacts/circuit-preview/`; labels, control lines, measurements, and folded rows
are legible. The snapshots SVG was parsed/produced successfully. Qiskit's text/mpl
drawers display the complete compiler circuit before backend-specific decomposition;
no claim of hardware-transpiled gate display is made.

New pins: Matplotlib 3.10.0, pylatexenc 2.10, Pillow 11.1.0, contourpy 1.3.1,
cycler 0.11.0, fonttools 4.55.3, kiwisolver 1.4.8, pyparsing 3.2.0. Installed only
in the project-local Windows/Linux environments. pylatexenc is built as a pure
Python wheel; all other new packages were installed as wheels. See the
[Qiskit circuit drawer reference](https://quantum.cloud.ibm.com/docs/en/api/qiskit/qiskit.visualization.circuit_drawer).

Earlier failures: run-ds5npi83 had one ASCII-wire mapping failure (fixed);
run-s_60ux17 had 595 passes and one expected-output mismatch from the user's
temporary functions.qut experiment. A separate snapshot with the committed fixture
passed 596 tests at artifacts/circuit-validation-3zmfr3d8/artifacts/checks/run-m02hz69v.
The user subsequently reverted the experiment; the final normal workspace run
above passes without altering tests or excluding that example.

## V013 — 2026-11-01 — ANTLR frontend

- `.venv/Scripts/python.exe tools/check.py -q tests/test_parser.py`: 60 passed,
  artifacts/checks/run-t3qszxdr.
- Full Windows `tools/check.py -q`: 599 passed, 1 failed, 30.08s,
  artifacts/checks/run-as9eqx7n. Failure is test_documented_examples_execute for
  user's modified snapshots.qut, expected [5,7], actual correct [5,-6].
- `tools/generate_parser.py --jar artifacts/antlr/antlr-4.13.2-complete.jar
  --java "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe" --check`: passed.
- Four new diagnostic tests cover independent errors, error count bound, lexer
  collection, source excerpts and related opener locations. Existing parser corpus,
  truncation, Unicode/BOM/CRLF and nesting tests pass unchanged.

## V014 — 2026-11-01 — Script/global/effect semantics

- `tools/check.py -q`: 653 passed, 26.90s, Windows isolated Python 3.13.5,
  artifacts/checks/run-zl5icgqo.
- Earlier targeted semantic/backend/delivery suite: 324 passed, 20.53s,
  artifacts/checks/run-kuk3mdsg.
- Final targeted after short-circuit/comment corrections:
  `tools/check.py -q tests/test_scripts.py tests/test_parser.py tests/test_diagnostics.py`:
  117 passed, artifacts/checks/run-ftrkcdgl. Includes 48 script behavior/safety tests
  and independent full-state/reference-branch evidence.
- Intermediate migration runs exposed stale test expectations/fixtures; these were
  updated to the approved script contract, not bypassed by legacy compiler modes.
  Canonical snapshots test now uses new measurement_snapshots.qut, leaving user's
  edited source intact. Both source and tests explicitly express top-level execution.

## V015 — 2026-11-01 — Qutes 0.2 delivery

Full suites (Python 3.13.5, isolated dependencies, no warnings):

- Windows: `$env:MPLCONFIGDIR = Join-Path $PWD 'artifacts/matplotlib';
  & .\.venv\Scripts\python.exe tools/check.py -q`: **666 passed**, 36.25s,
  artifacts/checks/run-0rphx8ss.
- Debian/WSL, from /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt:
  `MPLCONFIGDIR="$PWD/artifacts/matplotlib-linux" artifacts/linux-venv/bin/python
  tools/check.py -q`: **666 passed**, 43.38s, artifacts/checks/run-ggcdntc3.
- After final diagnostic wording only: Windows `tools/check.py -q
  tests/test_scripts.py`: **50 passed**, artifacts/checks/run-9cyfik1r.
- Early-return/alias regressions: checker/construction/scripts **162 passed**,
  artifacts/checks/run-6_vvz2k9 (superseded by full runs).

Distribution and entrypoints:

- Built dist/qutes_lang-0.2.0.dev0-py3-none-any.whl with
  `python -m pip wheel --no-build-isolation --no-deps . -w dist` and installed into
  existing project Windows/Linux/core environments using --force-reinstall.
- `.venv/Scripts/python.exe -I tools/verify_install.py` and
  `artifacts/linux-venv/bin/python -I tools/verify_install.py`: passed. Reports:
  artifacts/installation/windows.json and linux.json. Paths prove isolated imports;
  CLI and generated new-input execution passed. Both pip check commands passed.
- Final wheel source inventory matches every src/qutes/**/*.py byte in checkout.
  `setuptools.build_meta.build_sdist('dist')` produced 0.2 source archive; verified
  grammar/Qutes.g4, grammar/antlr.sha256, tools/generate_parser.py, generated parser,
  and docs/spec/language-v0.2.md. Build log: artifacts/sdist-v02.log.
- Core-only `artifacts/core-venv/Scripts/python.exe -I` with empty PATH:
  no Java/Qiskit discoverable, script compilation/Python generation passed,
  requested simulation returned Q5001. Runtime dependency 4.13.2 installed offline
  from downloaded pinned wheel; no generator/JRE bundled or invoked.
- ANTLR regeneration `tools/generate_parser.py --jar
  artifacts/antlr/antlr-4.13.2-complete.jar --java
  "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe" --check`: passed.
- Installed Windows `qutes.exe check examples/measurement_snapshots.qut
  --print-circuit --save-circuit artifacts/circuit-v02 --circuit-format svg`:
  passed. Both full suites also cover PNG/SVG exports and JSON stream separation.

Coverage includes 18 positive and 16 negative acceptance programs, script globals,
input schemas, helper measurement, repeated snapshots, transitive restrictions,
full complex reference-entangled states and clean scratch, early exits, mutable
stages/shapes, ordinary main/no-op scripts, error recovery and artifact guards.
Initial delivery run-gpbbv0xa had 63 passes/one stale dependency-metadata key
expectation; corrected for the new ANTLR runtime and superseded by the full runs.

Python 3.12 is configured in CI but not run locally. Hosted CI has not run; no remote
or push exists. No hardware validation, formal proof or independent human review.
User experiment snapshots.qut is preserved; canonical tutorial tests run the new
measurement_snapshots.qut. No semantic tests use a legacy main-execution adapter.

## V016 — 2026-11-04 membership checkpoint

Windows project Python 3.13.5. Commands:
- `.venv/Scripts/python.exe tools/check.py -q tests/test_membership.py`: 28 passed,
  15.40s; artifacts/checks/run-hkmyce4j.
- `.venv/Scripts/python.exe tools/check.py -q`: 694 passed, 40.50s;
  artifacts/checks/run-0ezaqi_y.
- `tools/generate_parser.py --jar artifacts/antlr/antlr-4.13.2-complete.jar --java
  "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe"` regenerated sources.
- `git diff --check`: passed. Linux and 0.3 distribution validation pending.

## V017 — 2026-11-04 search checkpoint

Windows project Python 3.13.5, Qiskit 2.3.0.
- `tools/check.py -q tests/test_search.py`: initial 37 passed/6 failed due to
  test fixtures; corrected signed range and reserved identifier. run-8kfd6k_t.
- `tools/check.py -q tests/test_search.py tests/test_cleanup.py tests/test_gates.py`:
  94 passed, 4.64s; run-gfw3934c.
- `tools/check.py -q`: 744 passed, 41.91s; run-rzmb69nz.
- After adding a full complex-state reference-entanglement check,
  `tools/check.py -q tests/test_search.py`: 51 passed, 4.22s; run-op7p_yb5.
Commands used `.venv/Scripts/python.exe`; reports under artifacts/checks.
No hardware, Linux release, installed 0.3 package or human review claimed yet.

## V018 — 2026-11-04 release validation

Final source package/language 0.3, artifact schema 3. Python 3.13.5 on Windows 11
and Debian/WSL; Qiskit 2.3.0, Aer 0.17.2, NumPy 2.1.3, ANTLR runtime 4.13.2.

- `.venv/Scripts/python.exe tools/check.py -q`: **775 passed**, 52.95s;
  artifacts/checks/run-nou9xgzv (zero errors/failures/skips).
- `wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q`:
  **775 passed**, 71.23s; artifacts/checks/run-2nwmk3_m.
- Earlier release runs passed 770 each, then 774 each after added oracle/resource
  cases. Final budget-guard source supersedes them; 89 focused membership/search
  tests also passed (run-g84xvyk4).
- `.venv/Scripts/python.exe -m pip wheel --no-build-isolation --no-deps . -w dist`:
  built qutes_lang-0.3.0.dev0-py3-none-any.whl, SHA256
  d88eb6bca6960a4dff8c1cf2d4485cb226c9664dbb54df6603a04c721e2f908a.
  All 33 src/qutes/**/*.py files match archived wheel bytes exactly.
- Installed final wheel using `python -m pip install --no-deps --force-reinstall
  dist/qutes_lang-0.3.0.dev0-py3-none-any.whl` in project Windows, Linux, and
  core-only environments. No global packages changed. `python -I
  tools/verify_install.py` passes Windows/Linux CLI, generated module and generated
  search changed-input specialization. Reports: artifacts/installation/windows.json
  and linux.json. `python -m pip check` passes both environments.
- Core-only `artifacts/core-venv/Scripts/python.exe -I -` with PATH empty:
  membership/search source compiles, artifact-v3 Python generates, Qiskit is absent,
  execution deliberately reports Q5001. Java is not needed to install/use compiler.
- With workspace TEMP/TMP, `.venv/Scripts/python.exe tools/generate_parser.py --jar
  artifacts/antlr/antlr-4.13.2-complete.jar --java
  "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe" --check`: passed.
- Installed `qutes run examples/search.qut --alphabet AB --shots 64 --seed 17`:
  AB 34, BB 30, 8 qubits. Numeric example: 1 34, 3 30, 21 qubits. These are
  deterministic-seed smoke samples, not statistical proof of the success bound.
- test_search_delivery covers generated/direct phase parity, changed input lengths,
  CLI floating-point config and JSON diagnostics, console diagrams and saved SVG.
  Existing visualization suites cover PNG and resource guards on both platforms.
- test_search and test_membership cover independent full complex/reference-entangled
  states, scratch zero, duplicate indices, no-match branch weights, conditional
  success bounds, literal/quantum wildcards, operand order, alias protection,
  ownership moves, input-version cleanup, non-consuming measurement, impossible
  cleanup, transitive effects, non-power-of-two sizes and work-budget rejection.
- `git diff --check`: passed. Expanded acceptance corpus: 20 positive and 17
  negative programs; frontend, construction, execution and generated-module suites.

Environment failures are recorded in KB-018: default Windows temporary directories
caused pip/parser failures; workspace TEMP/TMP retries succeeded. Failed pip backup
folders were removed only after installed-package verification. WSL needs normal
approval review. No test failures are being suppressed. No hardware, formal proof,
independent human review, Python 3.12 execution, hosted CI or remote publication.

Source distribution: `setuptools.build_meta.build_sdist("dist")` passed;
artifacts/sdist-v03.log. Verified dist/qutes_lang-0.3.0.dev0.tar.gz includes the
authoritative grammar/hash, regeneration tool, active spec, compiler modules,
search tests and examples.


## V019 - 2026-11-05 language operation tour and user defaults

Environment: Windows 11 and Debian/WSL, Python 3.13.5; backend pins unchanged from
V018. Tests import the current checkout. No installed-wheel rebuild in this batch.

- `.venv/Scripts/python.exe tools/check.py -q tests/test_language_examples.py`:
  initial 39 passed, 6.67s (run-iwrb6snr).
- `.venv/Scripts/python.exe tools/check.py -q`: final **814 passed**, 63.61s;
  artifacts/checks/run-dn9pqzbu.
- `wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q`:
  **814 passed**, 85.09s; artifacts/checks/run-372bgprl.
- The 38 tour examples run at 64 shots/seed 17 with explicit adjacent qutes.toml.
  Each stays under 24 qubits including backend decomposition; maximum allocated 21.
  JSON output comparisons preserve type distinctions. Search sampling threshold is
  a smoke check only; mathematical/statevector checks remain in the existing suite.
- `.venv/Scripts/python.exe tools/qutes.py run examples/language/07_inputs.qut --inputs examples/language/07_inputs.json --shots 64 --seed 17`:
  [true,true,true,true,true,true] in all 64 shots.
- `.venv/Scripts/python.exe tools/qutes.py explain examples/language/33_search_strings.qut`:
  13 qubits, 4 oracle calls, 2 retained index qubits, 7 workspace qubits, limit 24.
  Confirms automatic discovery of the adjacent tour config.
- Ad hoc compile audit compared all 38 guide qubit counts to compiler reports and
  resolved every Markdown link in the tour guide: passed. `git diff --check` passed.

Earlier full runs: run-pr215uh3 had 812 passed/2 failed because two tests depended
on former 8-bit/ASCII defaults; those tests now explicitly request their intended
width/alphabet. run-01c8sgfw had 813 passed/1 failed because example 22 was edited
on disk to assign A? but its catalog still expected AB. Preserved the source and
corrected expected outputs/docs. Final runs supersede these failures. KB-019 records
an initial incorrect ad hoc import, corrected before the direct execution check.
No hardware, hosted CI, independent human review or new package-install validation.

## V020 - 2026-11-05 reporting and documentation

Windows Python 3.13.5; unchanged pinned dependencies.
`.venv/Scripts/python.exe tools/check.py -q tests/test_readability_reporting.py tests/test_values.py tests/test_delivery.py tests/test_cli.py`:
92 passed, 17.93s; artifacts/checks/run-7xdbn37f. Covers units, huge symbolic
estimates, CLI warning deduplication/JSON, silent Python API, existing encoding,
delivery and command behavior. `git diff --check` passed. Walkthrough commands
executed through tools/qutes.py against the checkout, plus generated module.
Final complete cross-platform/package checks are reserved for checkpoint T023.

## V021 - 2026-11-05 provenance and named circuits

Windows Python 3.13.5, pinned Qiskit 2.3.0/Aer 0.17.2.
- `.venv/Scripts/python.exe tools/check.py -q tests/test_lowering.py tests/test_construction.py tests/test_cleanup.py tests/test_language_examples.py tests/test_search.py tests/test_delivery.py`:
  257 passed, 19.87s; run-k_x9s2k9.
- `.venv/Scripts/python.exe tools/check.py -q tests/test_provenance.py tests/test_construction.py tests/test_search_delivery.py tests/test_visualization.py`:
  75 passed, 5.80s; run-k5klc840 after final binding-range changes.
- Covers direct/generated circuit equality, decoded snapshots, collisions, aliases,
  returned storage, permutations/foreach views, search partitions, region nesting,
  membership provenance, zero/restored wires and unchanged example-12 resources.
- Earlier 109/2 failed representation assertions and fixes recorded in KB-021.
  Full cross-platform validation is still pending T023; no wire reuse introduced.

## V022 - 2026-11-05 final readability validation

Python 3.13.5 on Windows 11 and Debian/WSL, Qiskit 2.3.0, Aer 0.17.2, NumPy 2.1.3,
ANTLR runtime 4.13.2; language 0.3, artifact 3, package 0.3.0.dev0 unchanged.

- `.venv/Scripts/python.exe tools/check.py -q`: **858 passed**, 58.95s;
  artifacts/checks/run-vojkmdco.
- `wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q`:
  **858 passed**, 82.16s; artifacts/checks/run-3uds1wvr.
- Focused source tests and superseded intermediate runs recorded in KB-022.
  test_diagrams verifies exact complex operators, selected oracle phases, quantum
  collection statevectors/correlations, zero scratch, dynamic execution, depth,
  selector errors, image identity, zero-cost cleanup and lazy-decomposition budgets.
- All 13 `qutes ...` lines in docs/cli-walkthrough.md executed via tools/qutes.py;
  generated `python artifacts/tour.qiskit.py --shots 64 --seed 17` also passed.
  Markdown file targets in changed guides/spec references/archive resolve.
- `.venv/Scripts/qutes.exe check examples/language/15_coherent_if.qut --unfold 1
  --print-circuit --json` passed against installed wheel; JSON stdout stored at
  artifacts/installed-diagram.json. Diagram remains on stderr.
- Ad hoc compile of `for(int i=0;i<500;i++) { qubit temporary=false; }`:
  500 unique register names and exact cleanup annotations, zero execution gates.
- Visual inspection: artifacts/readability-preview/15_coherent_if-74c0905e31a4-64eeb63a.png
  and 24_quantum_functions-b10fd174aae1-125722a6.png; names, source blocks and separate
  cleanup/restored-input labels legible. Existing image tests cover PNG and SVG.
- With workspace TEMP/TMP, `python -m pip wheel --no-build-isolation --no-deps . -w dist`
  built final qutes_lang-0.3.0.dev0-py3-none-any.whl, SHA256
  80d322734ea83532cc1a4c5953830c718a9762a70376c84ef67e45edd5d2bc36.
  Installed via `python -m pip install --no-deps --force-reinstall WHEEL` in each
  project environment. `python -I tools/verify_install.py` passes Windows/Linux
  CLI, named registers, selective diagrams and generated input respecialization.
  Reports: artifacts/installation/windows.json and linux.json. `python -m pip check`
  passes both environments; no dependency changes. No global installation.
- Source distribution rebuilt using setuptools.build_meta.build_sdist, inspected
  for new guides/contracts/archive/tour README/diagram module. Wheel module bytes
  compared with src/qutes/**/*.py. `git diff --check` passes.

No hosted CI, hardware execution, Python 3.12 run, or independent human review.
Wire reuse remains deferred; rendered annotations never enter executable circuits.

## V023 - 2026-11-05 allocation foundation

Windows Python 3.13.5, existing pinned dependencies.
`.venv/Scripts/python.exe tools/check.py -q tests/test_wires.py tests/test_cleanup.py tests/test_search.py tests/test_lowering.py`:
**133 passed**, 5.58s; artifacts/checks/run-s58tv4om. Earlier two Measurement
field-access failures corrected (KB-023). Independent complex state comparison
checks final live logical-to-physical mapping and zero released state, including
reference entanglement and later reconstruction. This is checkpoint-1 evidence,
not full execution/CLI/diagram/distribution validation. Those remain required.

## V024 - 2026-11-06 physical execution checkpoint

Windows Python 3.13.5, unchanged backend pins.
`.venv/Scripts/python.exe tools/check.py -q tests/test_wire_execution.py tests/test_wires.py tests/test_delivery.py tests/test_diagrams.py tests/test_search.py tests/test_scripts.py tests/test_provenance.py tests/test_visualization.py tests/test_artifact_v2.py tests/test_search_delivery.py`:
**240 passed**, 20.59s, artifacts/checks/run-ow5c4uz6. Covers mapped full complex
search/reference states, free scratch, cleanup proof prefixes, input specialization,
generated/direct equality, legacy schema 3, config switches, physical simulation
limits, measured snapshots/feedforward and existing view/image tests. Earlier
failed/intermediate runs recorded in KB-024. `git diff --check` passes.
Full Windows/Linux/release acceptance remains checkpoint 3.

## V025 - 2026-11-06 final wire reuse validation

Windows11 and Debian/WSL, Python3.13.5; Qiskit2.3.0, Aer0.17.2, NumPy2.1.3,
ANTLR4.13.2 unchanged. Language0.3/package0.3.0.dev0/artifact4 with v3 compatibility.

- `.venv/Scripts/python.exe tools/check.py -q`: **907 passed**, 78.79s;
  artifacts/checks/run-917rvzk8.
- `wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q`:
  **907 passed**, 96.02s; artifacts/checks/run-hh5g0qad.
- `.venv/Scripts/python.exe tools/check.py -q tests/test_wire_execution.py tests/test_wire_views.py tests/test_language_examples.py tests/test_wires.py`:
  87 passed, 10.46s; run-uf2n0x1_. Earlier fixture correction in KB-025.
- With workspace-local TEMP/TMP, `.venv/Scripts/python.exe tools/generate_parser.py --jar artifacts/antlr/antlr-4.13.2-complete.jar --java "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe" --check`: pass.
- All 17 commands in docs/cli-walkthrough.md executed with tools/qutes.py (generated
  module with source PYTHONPATH); artifacts/wire-walkthrough.json records each exit0.
  Tour resource-count and active-document link audits pass. PNG inspected as KB-025.
- `.venv/Scripts/python.exe -m pip wheel --no-build-isolation --no-deps . -w dist`
  with workspace TEMP/TMP: qutes_lang-0.3.0.dev0-py3-none-any.whl, SHA256
  dea2099d260ae46c3a23cf5526d459cf4de9c0c960c75a5c46ac53bf39844af4.
  Installed via `python -m pip install --no-deps --force-reinstall WHEEL` in project
  Windows, Debian and Windows core-only environments. No global install.
- `.venv/Scripts/python.exe -I tools/verify_install.py` and Linux equivalent pass;
  artifacts/installation/windows.json and linux.json. Includes CLI, generated input
  changes, named/indexed registers, selective diagrams, 39->6 reuse and logical view.
  Initial verifier naming assumption fixed as KB-025; no compiler change required.
- `python -m pip check` passes Windows/Linux. Core-only Python with PATH empty
  compiles 39->6 and generates artifact4 without Java/Qiskit; build reports Q5001.
- Source archive built with setuptools.build_meta.build_sdist('dist'); wheel source
  bytes and source archive coverage checked at final commit. `git diff --check` passes.

No hosted CI, hardware, Python3.12 execution or independent human review.
All simulation limits remain enforced; reduced physical width is not a promise
of hardware speedup. Logical allocated IDs cannot directly index physical states.

Final source includes the independent allocation reference preflight and linear
workspace membership lookup. Focused command
`.venv/Scripts/python.exe tools/check.py -q tests/test_wire_execution.py tests/test_wires.py tests/test_search.py tests/test_wire_views.py`:
103 passed,7.25s,run-qv2or_fx. KB-025 records superseded907 runs and the wide
compile-only probe. No simulation was attempted for that oversized probe.

## V026 - 2026-11-20, partial 0.4 foundation

Windows/Python3.13.5, existing pinned backend. Parser regenerated with
.venv/Scripts/python.exe tools/generate_parser.py --jar artifacts/antlr/antlr-4.13.2-complete.jar --java "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe"
(TEMP/TMP workspace artifacts/install-temp).
.venv/Scripts/python.exe tools/check.py -q tests/test_v04_types.py tests/test_parser.py tests/test_checker.py tests/test_construction.py tests/test_scripts.py
242 passed,4.64s,run-x5g90cwn. Earlier failed228/3 run-cdm52k2i described KB026.
No full suite/Linux/package claim yet; installed wheel remains0.3.

V026 checkpoint evidence (supersedes foundation-only status):
- .venv/Scripts/python.exe tools/check.py -q:932 passed,54.18s,run-tdlfjb20.
- Focused checker/construction/membership/provenance/collections/feedforward/
  scripts/tour/references suite:412 passed,31.28s,run-ttr0vcz5.
- After transitive-rebind/retention assertions: tests/test_v04_references.py
  tests/test_v04_types.py tests/test_search.py tests/test_readability_reporting.py:
  97 passed,3.96s,run-6bpoiomx.
- After final overflow and reference-budget guards: .venv/Scripts/python.exe
  tools/check.py -q tests/test_v04_types.py tests/test_v04_references.py
  tests/test_language_examples.py tests/test_search.py:126 passed,8.15s,run-bbmsj_9g.
- wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q tests/test_v04_references.py tests/test_v04_types.py:
  25 passed,15.75s,run-wuz3y0nx (before final additional regressions). Initial
  restricted launch Wsl/E_ACCESSDENIED; elevated retry succeeded.
- Pinned parser --check passes with V026 command/environment. git diff --check
  passes (Git warns about CRLF normalization only). Initial failures recorded KB026.
No installation or complete0.4 validation yet. Package/artifact version migration
and old artifact respecialization guard remain T029 before any release.

## V027 - 2026-11-20 live operations

.venv/Scripts/python.exe tools/check.py -q tests/test_gates.py tests/test_cleanup.py tests/test_coherent_control.py tests/test_measurement_cleanup.py tests/test_v04_references.py
138 passed,5.42s,run-7r8jaife.
.venv/Scripts/python.exe tools/check.py -q tests/test_v04_operations.py
16 passed,1.80s,run-d6d7hq_6 (initial cases).
.venv/Scripts/python.exe tools/check.py -q tests/test_v04_operations.py tests/test_coherent_control.py tests/test_measurement_cleanup.py tests/test_cleanup.py tests/test_wire_execution.py tests/test_search.py
177 passed,8.72s,run-y3w8_ajz (18 final operation cases). QFT compares the full8x8
operator to an independent Fourier matrix; inverse compares full operators;
teleportation checks external correlations in complementary bases. Joint cleanup
checks the complete final state and zero certificates. Final Windows/Linux/package
validation remains T029. No independent human review claimed.

## V028 - 2026-11-20 preparation and subtraction

Windows Python3.13.5, existing pinned dependencies.
- .venv/Scripts/python.exe tools/check.py -q tests/test_v04_preparation.py:
  20 passed,4.58s,run-76wcfsmn (before two further correlation/control tests).
- .venv/Scripts/python.exe tools/check.py -q:
  974 passed/2 failed,57.48s,run-4jqgbudz; both corrected as KB028.
- .venv/Scripts/python.exe tools/check.py -q tests/test_v04_preparation.py tests/test_checker.py tests/test_feedforward.py:
  220 passed,12.43s,run-7pkw7b34. Includes22 new preparation/arithmetic cases.
- git diff --check passes; only line-ending normalization warnings.
Full final Windows/Linux/package checks remain T029. No release claim yet.

## V029 - 2026-11-20 coherent indexing

Windows Python3.13.5, pinned backend. Commands:
- .venv/Scripts/python.exe tools/check.py -q:
  1006 passed/1 failed,61.12s,run-57jpnj3y. R011 now explicitly validates its
  construction-time bounds rejection; type analysis alone cannot prove bounds.
- .venv/Scripts/python.exe tools/check.py -q tests/test_v04_indexing.py tests/test_checker.py tests/test_construction.py tests/test_search.py tests/test_v04_references.py:
  220 passed,5.36s,run-kea5b2gr. Includes31 indexing/support cases.
Earlier focused failures and fixes are recorded KB029. Full final platform and
distribution validation remains T029. No simulator or samples used for proof.

## V030 - 2026-11-20 Qutes0.4 integration and delivery

Final source: package0.4.0.dev0/language0.4/artifact5. Windows11 and Debian/WSL2,
Python3.13.5; ANTLR4.13.2/Qiskit2.3.0/Aer0.17.2/NumPy2.1.3. No independent review,
hardware/hosted CI or Python3.12 execution. Exact evidence stays in ignored artifacts.

- `.venv/Scripts/python.exe tools/check.py -q`: **1032 passed**,83.44s,
  artifacts/checks/run-f40mx194. Prior1031 passed85.98s run-j6foy26j precedes the
  final unsupported whole-slice assignment guard. Earlier1030 passed90.86s run-fg7587z9 precedes the
  final mutable-binding/readonly-view regression. Focused final100 passed17.75s,
  run-rwggcob1. Initial rendering keyword failures are recorded KB030.
- `wsl.exe -d Debian -- /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/artifacts/linux-venv/bin/python /mnt/c/Users/gabry/Work/Quantum/qutes_lang_chatgpt/tools/check.py -q`:
  **1032 passed**,123.51s,run-s0dkm8xk. Prior1031 passed109.30s run-zjpl31z4;
  earlier1030 passed119.04s run-70bx56ej. Both superseded by the final run.
- `.venv/Scripts/python.exe tools/generate_parser.py --jar artifacts/antlr/antlr-4.13.2-complete.jar --java "C:/Program Files/Android/openjdk/jdk-21.0.8/bin/java.exe" --check`:
  pass, byte-reproducible generated parser. TEMP/TMP=workspace artifacts/install-temp.
- `.venv/Scripts/python.exe tools/verify_walkthrough.py`:26 commands pass;
  artifacts/walkthrough-v04.json. Covers all seven modes, JSON/inputs/generated
  execution, console, PNG/SVG and unfolded views. QFT PNG inspected visually.
- All50 tour files execute at64 shots/seed17 within24 wires (full-suite test).
  Installed compiler resource audit: max15; examples40-50 respectively
  0,2,3,3,4,12,6,3,1,3,0. artifacts/tour-v04-resources.json. Unicode probe retry KB030.
- `.venv/Scripts/python.exe -m pip wheel --no-build-isolation --no-deps . -w dist`
  with workspace TEMP/TMP: qutes_lang-0.4.0.dev0-py3-none-any.whl, SHA256
  39317efad83e27d30387e6ea8b1423dfef7225054bcaf92352823b78f9e64168.
  Zip entries match all45 src/qutes Python files byte-for-byte, including parser
  sources, numeric/reference/support/preparation and artifact adapters.
- `python -m pip install --no-deps --force-reinstall WHEEL` in project .venv,
  artifacts/linux-venv and artifacts/core-venv. Windows TEMP retry detailed KB030.
  `.venv/Scripts/python.exe -I tools/verify_install.py` and Linux equivalent pass:
  artifacts/installation/windows.json and linux.json. Both `python -m pip check`
  pass with no broken requirements. Installed wheel retains all CLI modes.
- Core-only `artifacts/core-venv/Scripts/python.exe -I` with PATH empty and no
  Qiskit: compile sparse preparation/coherent read/phase and generate schema5
  successfully. Installation/compilation requires no Java.
- Source archive: `setuptools.build_meta.build_sdist('dist')`; checked inclusion
  of grammar, active docs, new source/tests, all50 tour files and walkthrough tool.
  `git diff --check` passes; normalization warnings only. Snapshots/config/ignore
  file diff is empty; both untracked user images preserved. No remote/push.

Full phase/correlation/operator checks include Bell, teleportation with reference
entanglement, QFT versus DFT, inverse preparation/gates, index/data correlations,
zero scratch and deliberately impossible cleanup. Schemas3/4 cached array-copy
semantics and changed-input rejection are tested before compiler invocation.

V031 (Windows, Python 3.13.5): python tools/check.py -q passed 1032 in 97.93s (run-f1eopz74), including all 50 tour programs. python tools/verify_walkthrough.py passed 26. Executed the notebook code cells in order with PYTHONIOENCODING=utf-8 and release src on PYTHONPATH; both matching and opposite correlations passed on Aer.
Import diff flags three inherited blank lines at EOF, two in byte-reproducible ANTLR output. Retained source bytes.

Clean 0.4.0 wheel installation: artifacts/rc-env/Scripts/python.exe -I tools/verify_install.py passed; pip check clean. First hosted run 44784591985 rejected workflow YAML before jobs; block-quoted the pip filter containing a colon.

V032: corrected run 44785749075 passed Windows and Ubuntu on Python 3.12 and 3.13. Release a78cc16, bundle SHA-256 3764ecf7e8ea7767b929660ec87643b7a81d3314f19019c07fbadf41db218a88. Fresh wheel verifier and pip check passed. Executed extracted notebook in the clean wheel environment with -I -X utf8 (Windows -I ignores PYTHONIOENCODING); both correlations passed. Standalone starter SHA-256 3a96943d51a5ea0ad7d97a444906f4d504d6437d797c3171406a21b416c6c552: extracted and ran main.qut with bundled inputs/config in clean Aer, 34/30 equal outcomes. Browser export gave 30/34 opposite outcomes. Chromium/Firefox/WebKit passed four curated cases, diagnostics, cancellation/restart, limits and exports on Windows. Website tests/test_engine.py passed full-state comparisons and feedforward. Native Safari untested.

V033: gh run view 44785749075 reported 1032 successes in each matrix job (Linux 3.12/3.13 29.24s/38.78s; Windows 3.12/3.13 31.55s/47.49s). Website npm test passed with published ZIP in hosted runs 44786813596 and 44787628431; the Firebase preview and live site returned only opposite bits for the edited Bell source, and manifest.commit matched a78cc16. Live Build route linked the verified starter. gh release view v0.4.0 confirmed a public non-prerelease with three assets. A clean build from 9d49e5e produced the matching canonical standalone source and config; release assets remain the pinned published bytes. Hosted actions reported Node 20 action-runtime deprecation warnings; deployments succeeded.

V034 (Windows, Git/GitHub CLI): git show -s --format="%H %P %T" 2.0 identified merge 6bc0ecf, parents d4410ae and e1c78a8, tree 8fc8e21. git diff --exit-code d4410ae 2.0 passed. git rev-list --count e1c78a8 returned 30. git merge-base --is-ancestor e1c78a8 2.0 passed. GitHub commit API confirmed both parents. git ls-remote origin refs/tags/2.0 refs/tags/v0.4.0 returned only 2.0. GitHub releases API before/after matched the same release ID, asset IDs, names, sizes and digests. curl -L on the new starter URL returned 200; the old returned 404. Compiler tests were not rerun locally for this history-only merge.

V035: Windows: python scripts/build.py downloaded the 2.0 release archive and verified the pinned SHA-256 and build revision a78cc16. Hosted npm test and python tests/test_engine.py passed in preview run 44791119262 and production run 44791968090. Playwright Chromium followed the link on /build, verified HTTP 200 and SHA-256 3a96943d51a5ea0ad7d97a444906f4d504d6437d797c3171406a21b416c6c552 for the starter and 3764ecf7e8ea7767b929660ec87643b7a81d3314f19019c07fbadf41db218a88 for /qutes-resources.zip, then ran the Bell example with not(bob) before return. Both Firebase endpoints produced only opposite pairs. Downloadable compiler version is 0.4.0.
V036: Windows Python 3.13.5, python tools/check.py -q: 1032 passed in 69.01s (run-1j6wq1qi) with package version 2.0.0 and unchanged schema 5. Release asset validation follows after the build from this commit.

V036 release: python tools/build_resource_bundle.py dist/qutes-resources-2.0.0.zip from clean commit 0367b52; manifest file digests and starter wheel equality verified. Bundle SHA-256 30819d5be08edd3357fa94cbc9c1af38876513c22854e5ccb7669a4f48a3cc1f, starter 71a4b63a7ab0a2c96a9f1d9eace2355949f80ad188c964807b2f4cb59c40b7ed, wheel 289dfafbab44ccf25d685e4fd28384021947b97c87a4abe1a27821938d27f6d7. Installed wheel in artifacts/rc-env; python -I tools/verify_install.py, python -m pip check and qutes --version passed. Starter run: 64 shots, 34/30 equal pairs. Website python scripts/build.py fetched the published package; python tests/test_engine.py passed both cases. A local Chromium check followed the new download URL, verified starter bytes, and ran the 2.0.0 browser compiler on the Bell program. Tag pushed to dispatch hosting; no website pipeline wait.

V037: Windows, pinned 2.0.0 bundle, python scripts/build.py --bundle PATH followed by python -m http.server 4197 --bind 127.0.0.1 --directory dist. QUTES_PREVIEW_URL=http://127.0.0.1:4197 npm test passed 4/4 in 147.4 seconds: Chromium, Firefox, WebKit playground regressions and mobile Chromium walkthrough, keyboard, exact Python download, stale output, source/input handoff, redirects. Build starter returned HTTP 200. Desktop and small-phone UX rechecked; native Safari untested.

V038: Windows, local website qutes2.0 at 81bd84c. From the website checkout, using the language checkout’s artifacts/rc-env/Scripts/python.exe, `python scripts/build.py --bundle C:/Users/gabry/.codex/worktrees/qutes-release/qutes_lang/dist/qutes-resources-2.0.0.zip` verified the pinned release from 0367b52. `python tests/test_engine.py` passed both reference checks. Against `python -m http.server 4197 --bind 127.0.0.1 --directory dist`, `$env:QUTES_PREVIEW_URL='http://127.0.0.1:4197'` then `npm.cmd test` passed all four tests in 143.2 s on the final preview. Chromium completed all eight labs, diagnosed Q2003, compared 39 and 15 logical qubits on six wires, repaired and audited the receiver, resumed drafts and progress and transferred source and inputs to Playground. Chromium, Firefox and Playwright WebKit passed the playground and download regressions. A separate Sol agent visited desktop and mobile widths, checked tables at 320/390/768/1440 px and exercised the capstone fault and evidence gates. Written reports are self-reviewed. Native Safari and hosted deployment were outside this local check.

V039 initial: Python py_compile checked the portable launcher, packager and smoke harness. git diff --exit-code 0367b52 -- requirements-dev.lock passed. GitHub release metadata matched the original tag and the three existing asset digests.

V039 Windows attempt 44808550082: native archive built. Clean verification stopped on the combined parent-path/size assertion for the exported circuit. Publication stayed gated.

V039 final: workflow 44809167547 ran Python 3.12 tools/portable/build.py on five native runners with the pinned release wheel. Separate jobs ran python -I tools/portable/verify.py on the exact uploaded archives; all seven CLI commands, Bell pairs, phase, 39 logical / 6 physical qubits, generated Python, PNG, SVG and compiler diagnostics passed. A local Windows run of the corrected verifier also passed on the first candidate. The publisher re-downloaded and SHA-256-verified all five delivered archives and their manifest, confirmed original asset IDs and hashes and the release tag. Anonymous HTTPS HEAD returned 200 for every platform asset after fetching the public checksum file. The baseline suite at the packaging commit is tracked separately by CI run 44809167569.

V040: rebuilt the website with python scripts/build.py --bundle PATH_TO_PINNED_2.0.0_ZIP. Anonymous HEAD against all eight GitHub release links in the served Build page returned 200. From a temporary Windows portable folder, qutes.exe run examples\bell.qut --shots 64 produced 38 false/false and 26 true/true; adding not(bob) before return produced only opposite pairs. With QUTES_PREVIEW_URL=http://127.0.0.1:4197, npm.cmd test passed 5/5 in 129.5 s. After final copy and command-wrap edits, node --test tests/build.test.cjs passed again. The Build check covered static links, both shell commands, keyboard disclosure and layout at 320/820/1440 px. Reviewed desktop/mobile renders. No website publish.

V041 initial: compiled all 50 tour sources with the installed 2.0.0 wheel and UTF-8 decoding. Only examples 22 and 30 report QW0001. Bell passed at 64 shots (34/30 matching pairs). An initial ad hoc Windows check using the system text encoding misread a Unicode literal; explicit UTF-8 fixed the check.

V041 final release: compiler CI 44813512750 passed all four Windows/Ubuntu Python 3.12/3.13 jobs; portable workflow 44813512817 passed five build/clean-verification pairs, including the default and explicit wildcard checks. The publisher downloaded and re-hashed all r2 assets before changing the release description. The local starter emitted no warning, and both bundled wheels matched the original release exactly.

V042: website npm.cmd test against http://127.0.0.1:4197 passed all five browser checks. Rebuilt directly from the verified GitHub resource ZIP and reran node --test tests/build.test.cjs tests/tutorial.test.cjs (2/2). Eight public release links returned HTTP 200. Verified ABC in the served config and the in-lab explanations and command layout at 390 and 1280 pixels. Website remains local.

V043 local: in the website checkout, python scripts/build.py fetched and checked both pinned inputs. With QUTES_PREVIEW_URL=http://127.0.0.1:4197, npm.cmd test passed 5/5 (Chromium, Firefox, WebKit, static download page and eight labs). python tests/test_engine.py passed both comparisons with Qiskit. The local website change starts at 191c5f7. At 0d0d46d verified both python scripts/build.py --source PATH and python scripts/build.py produce an identical browser compiler ZIP with SHA-256 07e43644affb2e1a98c10f0362e8a9ab56a8d6cf5b1a7022ebf00502bab3cc00 and unchanged browser-tested contents. Language packaging scripts passed python -m compileall -q tools/portable. No browser or compiler semantics changed.

V043 packaging: git archive of 0367b52 followed by python -m pip wheel --no-deps built Qutes 2.0.0. Compared all compiler modules with the original SHA-256-verified release wheel. Only the line endings of qutes/__init__.py differed. An initial comparison used a cached 0.4.0 artifact, which was discarded before this check.

V043 release: gh release download 2.0.0 --repo GabrieleMessina/qutes_lang --pattern 'qutes-2.0.0-r2-*' --dir artifacts/portable-only fetched the five archives and original manifest. Each file matched its previous manifest row and the GitHub API SHA-256. After cleanup, gh api repos/GabrieleMessina/qutes_lang/releases/tags/2.0.0 showed six uploaded assets, the same five archive IDs and the updated notes. An anonymous GET of the canonical checksum URL returned five rows, file SHA-256 8627f863eba00bc2c3cf7e1dfcd11356fbf0dbfcabd852ae5d4120ced49cad2a. python -I tools/portable/verify.py on the public Windows archive passed Bell, phase, reuse, diagnostics, export and all seven CLI commands. Compiler CI 44817037480 passed all four jobs. Anonymous HEAD confirmed the live starter link returns 404 and the old site-hosted ZIP returns 200.

V043 publisher: tested the matching release and unexpected-asset refusal using a temporary offline fixture and disabled external subprocess calls. Live release verification used the read-only release API and public downloads.

V043 hosted: run 44817037408 built the compiler from the Git source pin and passed all five clean archive verifications. The publisher was skipped. At website commit 0d0d46d, node --test tests/build.test.cjs tests/tutorial.test.cjs passed 2/2 again against the final local preview.

V044: git ls-remote --heads origin, git branch --merged origin/qutes2.0, git worktree list and gh pr list established the scope of branch cleanup. No local or remote Codex working refs remained in either repository. Website commit 0d0d46d058294f64f37aeaec9869040328ef1e46 was pushed to qutes2.0. gh workflow run 425273117 --ref qutes2.0 -f channel=live --repo GabrieleMessina/qutes_website started run 44818550125. Hosted tests, preview manifest verification and production promotion all passed. Anonymous HTTPS verified the production Build HTML, five archive HEAD responses (200), the five-row checksum file against GitHub asset digests, and the 2.0.0 manifest at source revision 7070205. HEAD /qutes-resources.zip and /release/wheels/qutes_lang-2.0.0-py3-none-any.whl each returned 404.

V044 live browser: with QUTES_PREVIEW_URL=https://qutes-lang.web.app, node --test --test-name-pattern 'Build offers|chromium runs' tests/build.test.cjs tests/playground.test.cjs passed 2/2. This exercised the five visible downloads without JavaScript, first-run commands, responsive layouts, and playground execution and generated Qiskit export in Chromium.

V045 compiler: python -m pytest -q tests/test_standalone.py tests/test_delivery.py passed 102 tests. The new exporter produced matching circuits and decoded sampled classical bit patterns for all 50 tour examples. Compared the original Git revision of python_source with the refactored CLI generator on all 50 examples and got byte-identical modules. The isolated Windows Python 3.13.5 environment passed pip check and has neither the qutes nor antlr4 module.

V045 decoder: reproduced Python SyntaxError on an unrolled 225-iteration return expression. After emitting intermediate assignments, python -m pytest -q tests/test_standalone.py passed all 52 cases including this regression.

V045 final: on Windows/Python 3.13.5, python -m pytest -q passed 1,084 compiler tests on 5ee169d. Website python scripts/build.py used the local Git archive; tests/test_engine.py passed both native Qiskit comparisons. QUTES_PREVIEW_URL=http://127.0.0.1:4197 and QUTES_EXPORT_PYTHON pointing to artifacts/standalone-aer-env/Scripts/python.exe: npm.cmd test passed 6/6 across Chromium, Firefox and WebKit. The expanded node --test tests/standalone.test.cjs passed again, including text and complex results. It saved actual browser downloads to an external temp directory, verified the qutes module was absent, ran each file under python -I, and checked the public circuit API, selected shots, overrides, Bell edits, signed wire reuse, two construction-time bindings, phase and feedforward. Only qiskit==2.3.0 and qiskit-aer==0.17.2 were directly installed in the fresh venv. The saved review file in website artifacts/standalone-review/experiment.qiskit.py, run with --seed 17, returned 34 false/false and 30 true/true in 64 shots. Local HTTP verified the final source revision and export panel.

V046 published: the public GitHub source ZIP for 5ee169df2a6995714d4df9bdd24f24f12fe3f2c4 had source tree SHA-256 ee408767298f72586b84cbcf64eaa586158cba1fc633d37006b9f7669a6e7632. After this check, pushed website qutes2.0 to c55aa4c63795d5a32255cfdae5ecdfbc62c9f39e and ran gh workflow run 425273117 --repo GabrieleMessina/qutes_website --ref qutes2.0 -f channel=live. Compiler CI 44824554587 passed all four Windows/Ubuntu Python 3.12/3.13 jobs. Production run 44824624905 passed. Public GET /release/manifest.json matched 5ee169d on both Firebase channels.

V046 live download: with QUTES_PREVIEW_URL=https://qutes-lang.web.app and QUTES_EXPORT_PYTHON pointing to artifacts/standalone-aer-env/Scripts/python.exe, node --test tests/standalone.test.cjs passed with no skips. Each download matched the displayed Python and ran from a temporary directory with python -I. Coverage included Bell, an edited Bell circuit, wire reuse, two input sizes, phase and feedforward, text and complex outputs. pip check passed. python -I -X utf8 -m pip inspect --local confirmed pip, qiskit==2.3.0 and qiskit-aer==0.17.2 as requested distributions and confirmed the absence of qutes. UTF-8 was needed for the Windows package metadata inspection. A separately saved production Bell download (SHA-256 9cd24aabed8cf6ad90d52a3133661440b9545365082952f7e474623e056b5afc) returned 34 false/false and 30 true/true with --shots 64 --seed 17.

V047 local: Firebase CLI 15.1.0 hosting emulator served a disposable copy of the actual playground. Used firebase emulators:exec --only hosting --project demo-qutes-cache --non-interactive with a persistent Chromium profile. Changed the page, editor module, worker, Python engine and compiler ZIP at the same paths. After an ordinary navigation away and back, Bell ran and all five generation markers reported the second revision. Both real Firebase profiles saved the working Bell export before rollout.

V047 hosted: ran tests/verify_hosting.py with Python against https://qutes-lang--qutes-04-preview-r8h62doo.web.app and https://qutes-lang.web.app. Both returned compiler 5ee169df2a6995714d4df9bdd24f24f12fe3f2c4, Cache-Control public, max-age=0, must-revalidate, s-maxage=60 and HTTP 304 on a conditional WebAssembly GET. The Firebase deployment passed in GitHub Actions run 44828171128 at f027525 (branch preview 44828151606).

V047 transition: reopened Playwright chromium.launchPersistentContext profiles primed under the old policy on each host. First visits returned max-age=3600, Bell completed and the download SHA-256 was 9cd24aabed8cf6ad90d52a3133661440b9545365082952f7e474623e056b5afc. A normal reload received max-age=0 for HTML. A live Page.reload(ignoreCache=true) also refreshed the editor, while the on-demand worker, compiler and engine still carried the old policy. After Network.clearBrowserCache in the disposable live profile, ordinary navigation and Run received max-age=0 for all four assets, kept the original localStorage marker and downloaded Bell with build_circuit and no Qutes import. Pre-existing cached files expire within their original hour. The two-revision emulator test verifies future updates under normal navigation.

V048 initial: from qutes_website run the rc-env Python 3 interpreter with -B tests/verify_catania.py PATH/TO/qutes_lang/resources/lessons/catania/programs. All 16 experiments and 72 variants passed at 128 shots using the pinned playground engine, including probability and bit-order checks.

V048 final local verification: build in qutes_website with Python 3.13.5 and scripts/build.py; serve dist on 127.0.0.1:4197. Set QUTES_PREVIEW_URL=http://127.0.0.1:4197 and QUTES_EXPORT_PYTHON to the standalone-aer-env interpreter. node --test tests/catania.test.cjs passed three tests covering all topics, state recovery, 16 browser-file executions with Qiskit 2.3.0 and Aer 0.17.2, and 72 real worker variants. node --test tests/tutorial.test.cjs tests/playground.test.cjs tests/build.test.cjs tests/standalone.test.cjs passed six tests with zero skips. tests/verify_catania.py checked 72 cases at 128 shots. tests/test_engine.py passed both reference comparisons with PYTHONPATH pointing at qutes_lang/src; the pre-existing installed rc-env package alone lacked the newer standalone module. Desktop and 390px phone layouts inspected. Firefox and Playwright WebKit ran inline Grover and followed the companion return link. Hardware runs and native Safari were outside local verification.

V049: python -B scripts/build.py succeeded. With QUTES_PREVIEW_URL=http://127.0.0.1:4197, node --test --test-name-pattern="Catania workbook links" tests/catania.test.cjs passed. Confirmed navigation from home, HTTP 404 for the companion, all twenty topics, workbook editing and draft restoration.

V050: python -B scripts/build.py and node --test --test-name-pattern="workbook links" tests/catania.test.cjs against localhost:4197 passed after waiting for the chapter editor before checking keyboard focus. Verified twenty topics, progress restoration and playground handoff.

Local build passed. python -B tests/verify_workbook.py passed 16 programs and 72 variants. Against port 4197, node --test --test-name-pattern="workbook links" tests/workbook.test.cjs passed.

V054 candidate. Verified the selected upstream package fixes against PyPI release metadata. macOS Intel and ARM Linux wheels are available for the patched image and font packages. Native execution and public asset checks are release gates.

Windows: the development interpreter with PYTHONPATH=src passed all 67 tests in test_artifact_v2.py, test_diagnostics.py and test_standalone.py. The four hosted compiler jobs exercise the updated dependency pins.

V055 (2026-11-21). All four required language checks passed (Ubuntu and Windows, Python 3.12 and 3.13). Ubuntu/Python 3.12 reported 1,084 passed. The optional CodeQL JavaScript analysis found no JavaScript/TypeScript source in the compiler branch; the Python and Actions analyses passed. Native run 44896877774 built and exercised all five archives, including Aer Bell outcomes, phase, wire reuse and circuit images. Downloaded all five again anonymously, compared the full SHA-256 to the public checksum file and GitHub asset digests, and inspected all five receipts for 1c560fd, CPython 3.12.16, Pillow 13.0.0 and fontTools 4.68.0. The older release retained all six original digests.

Website verification: python -B scripts/build.py, python -B tests/verify_workbook.py (16 experiments and 72 variants), and npm test (nine passed, zero skipped with QUTES_EXPORT_PYTHON set). Protected PR run 44897574570 and live run 44898076520 passed. Independently ran python -B tests/verify_hosting.py https://qutes-lang.web.app and node tests/published-smoke.cjs against both hosting origins (browser smoke on both, cache verification on live). A fresh 390px browser counted 17 chapters and three extensions, ran Grover to [true,false], retained studied progress after reload, and followed /build to /downloads. Confirmed six release links including the checksum file and 206 responses with valid archive bytes for each of the five binaries. Google confirmed separate Hosting IAM grants and billing disabled on the preview project. GitHub reports one active hosting workflow and no legacy deployment secret.

Website deployment verification (2026-11-21, local qutes2.0 entry V056). Website push run 44899994227 built b30aca3, deployed only preview, and passed its public checks. PR run 44900004712 deployed neither environment. Merging PR 6 created 99a4897 and triggered production push run 44900496145. Firebase Hosting confirmed the preview release ID stayed ed2f331b94cf537f while the production release changed from e5d804dd4f299e0b to 4fec98539dc2e4de. Independently ran node tests/published-smoke.cjs https://qutes-lang.web.app from the website checkout: Grover completed, all five release archives served file bytes, and the checksum list matched. Verified the two Google provider conditions and GitHub deployment branch rules.

CodeQL verification (local qutes2.0 entry V057). Checked gh run view and the code-scanning/analyses endpoint by branch and commit. Push 44902049939 on qutes2.0 uploaded Python and Actions. Pushes 44902031623 on development and 44902043538 on main uploaded Python, Actions and JavaScript/TypeScript. Every analyzer succeeded. The weekly default-branch scan is configured; the push and pull-request events were exercised.

V056 local checkpoint. Windows, Python 3.13: with PYTHONPATH=src, the development interpreter ran tools/check.py -q: 1,087 passed. node --test editors/language.test.mjs: 3 passed including all 50 tour programs. python editors/generate.py --check passed. qutes-vscode/package.py verified five release digests, VSIX identities and embedded payload hashes. npm install in qutes-vscode reported zero vulnerabilities after the packaging-tool override. Fresh Windows VS Code host initially reported Q5001 at a deeply nested extraction path; native and browser results follow separately.

V057. Installed the Windows VSIX into a new VS Code desktop profile with external DNS disabled and no Python on the extension-host PATH. The installed.cjs suite passed Bell, unsaved edits, project config, Unicode diagnostic ranges, completion, signatures, Stop and restart. On Debian x64, extracted the actual VSIX payload and ran tools/portable/verify.py: all seven CLI commands, Bell/phase/reuse, PNG/SVG and error diagnostics passed. The focused editor circuit suite now passes four tests including controlled-NOT source ranges and full-state equivalence.

V058. Windows 11/Python 3.13.5: PYTHONPATH=src python tools/check.py -q passed 1,088 tests. node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs verified incomplete source, scopes, UTF-16 and TextMate/website token classifications across the 50 examples. Both Windows x64 and Debian 13 x64: installed the corresponding final VSIX and ran qutes-vscode/tests/run-installed.cjs with a clean profile, blocked external browser DNS and no host Python on the extension PATH. Both exited 0. Checked the five packaged identities and the full SHA-256 of their embedded runtime. Website: python tests/test_engine.py passed 2 tests; python tests/verify_workbook.py passed 16 programs/72 variants. QUTES_PREVIEW_URL=http://127.0.0.1:4288 and QUTES_EXPORT_PYTHON pointing to the isolated standalone-aer-env: npm test passed 13 tests with zero skips. Checked desktop light/dark editor colors and a 390px workbook viewport. macOS Intel/ARM64 and Linux ARM64 VSIXs still need native host verification. Neither Marketplace publication nor live Firebase deployment was performed.

V059. GitHub candidate run 44951396964 installed and tested a2af516 on windows-2022 x64, macos-15 ARM64, macos-15-intel x64, ubuntu-22.04 x64 and ubuntu-22.04-arm ARM64. All five jobs succeeded. Compiler run 44951396920 also succeeded. The final local website 2569cad passed npm test with 13/13 and no skips against port 4288, including the visible source mark after keyboard activation and the isolated Aer exports. No Firebase workflow or Marketplace publication was requested.

Recovered the exact five VSIXs from run 44951396964. Verified each Actions artifact SHA-256 against the API before extraction, then checked extension identity, target, editor code and bundled runtime SHA-256. Local review files are in artifacts/exact-native-packages. SHA-256 of the VSIX files:

- win32-x64: 78c2a4b8bb00b9a125ae478046250c3de58f937a0a23c7e6256b8aec00367817
- darwin-arm64: 2f29268daf887b463bd633faba9eb96452d86f7e82b058567ef380f29f030ab0
- darwin-x64: 285fe9367a0dc952ff2f0fe1d4fc411052739fb4cd83523cd70807b3a7d9be39
- linux-arm64: 1e01e3c1f3c4cf559c34641a9e376f6cb7afc9034f9b6cfb8dbf2f6b0d2a2561
- linux-x64: 35e1990aba020f721a0a49a21b8c1f3a18505dcf3c6e0076a97696a8f8a746d2

V060. Windows x64 installed candidate verified against the V059 digest. Ran `code.cmd --install-extension artifacts/exact-native-packages/qutes-2.0.1-win32-x64.vsix --force` and `code.cmd --reuse-window examples/language/41_bell_gates.qut` using resolved paths. The extension list reported gabrielemessina.qutes@2.0.1 and the regular window title confirmed Bell. On the local website preview, deleting the semicolon after hadamard(alice) reproduced Q1002. The new browser test failed on the old popup surface. Rebuilt with `artifacts/rc-env/Scripts/python.exe artifacts/website-devtools/scripts/build.py`; with QUTES_PREVIEW_URL=http://127.0.0.1:4288, `node --test tests/editor-tools.test.cjs` passed 3/3. Verified the diagnostic text, hint, and code on dark and light surfaces, with contrast ratios of 11.1:1 and 12.1:1.

V061. Windows x64. Built with `python qutes-vscode/package.py artifacts/editor-runtimes artifacts/editor-packages --target win32-x64`. The 2.0.2 VSIX has SHA-256 347d15da0d7c113a9ff234f1e9bdf782c650f96ed057dd5d684e718fed352759 and embeds compiler 2.0.1. `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed 4/4. With QUTES_VSCODE pointing to the installed Code.exe, `node qutes-vscode/tests/run-installed.cjs artifacts/editor-packages/qutes-2.0.2-win32-x64.vsix` passed in the workspace and single-file windows. The latter exercised the F5 and Ctrl+F5 workbench commands, Bell correlations, Q2002, Stop, and a successful rerun. The regular profile reported gabrielemessina.qutes@2.0.2. Its sidebar ran Bell after a window reload and showed 34 false/false and 30 true/true results. Other native hosts have not been tested with this extension revision.

V062. Windows x64, Python 3.13.5. Installed the project's pinned pytest 9.0.3 in artifacts/rc-env. `python tools/check.py -q tests/test_source_debug.py` passed 3/3. All 47 tour examples within the 12-wire bound matched the normal compiled operations and return layout and produced an allowed result. Three larger examples reported the stepping limit. Verified repeated loop stops, skipped classical branches, teleportation phase recovery and both Bell outcomes. `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed 4/4. Built the Windows candidate with the V061 packaging command. With QUTES_VSCODE pointing to Code.exe, `node qutes-vscode/tests/run-installed.cjs artifacts/editor-packages/qutes-2.0.3-win32-x64.vsix` passed both hosts, including dirty-file toolbar execution, the four Bell source stops (7, 2, 3, 8), the function stack, state probabilities, stepping over the call, cancellation while paused and Ctrl+F5 bypassing breakpoints. SHA-256 089893045aa4dce05d08edb64337e53b10801184138300a2eacfe71393d200b1. Verified the owner profile showed the active line 7 breakpoint and the 100% initial 00 state. Only Windows x64 was packaged and installed in this batch.

V063. Windows x64. From the repository root, `artifacts/rc-env/Scripts/python.exe tools/check.py -q tests/test_source_debug.py` passed 5/5. `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed 4/4. A stepping probe checked source scopes at 324 stops across 47 tour examples within the debugger's 12-wire bound. Built with `artifacts/rc-env/Scripts/python.exe qutes-vscode/package.py artifacts/editor-runtimes artifacts/editor-packages --target win32-x64`. The 2.0.4 VSIX SHA-256 is `25d61d06b47e01fead44c96931948dab9141d4381589878f400e4b2feb6c1aec`. With QUTES_VSCODE pointing to Code.exe, `node qutes-vscode/tests/run-installed.cjs artifacts/editor-packages/qutes-2.0.4-win32-x64.vsix` passed in workspace and single-file windows. The regular profile showed alice = q[0], bob = q[1] and a joint state ordered |bob alice⟩ with |00⟩ and |01⟩ at 50% each at Bell line 3. Other platforms have not been tested with this revision.

V064. Windows 11 x64, Python 3.13.5. From the repository root, `artifacts/rc-env/Scripts/python.exe tools/check.py -q tests/test_source_debug.py` passed 6/6, including the 50-example tour, Bell correlations, post-measurement values, and a 32-outcome distribution with a 25/75 qubit. `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed 4/4. Built with `artifacts/rc-env/Scripts/python.exe qutes-vscode/package.py artifacts/editor-runtimes artifacts/editor-packages --target win32-x64`. The VSIX SHA-256 is `a99acda10e3d29fde0d35527f72013937605af6b153a0001e8c67ce07758e0ff`. With QUTES_VSCODE pointing to Code.exe, `node qutes-vscode/tests/run-installed.cjs artifacts/editor-packages/qutes-2.0.5-win32-x64.vsix` passed in isolated workspace and single-file profiles. Checked marginals at Bell lines 7, 2, 3 and 8. Installed the package in the regular Windows profile, clicked the floating toolbar to Bell line 3 and observed Alice 50/50 and Bob 100/0 beside the 00 and 01 joint outcomes. This revision was packaged and installed on Windows x64 only.

V065. Windows 11 x64, Python 3.13.5. `artifacts/rc-env/Scripts/python.exe tools/check.py -q tests/test_source_debug.py tests/test_lowering.py tests/test_values.py tests/test_v04_preparation.py tests/test_v04_references.py tests/test_v04_indexing.py` passed 154 tests. A source-stop probe checked distribution totals at 327 stops in 47 tour programs using their catalog input and config (including the owner's modified Bell). The remaining three exceed the existing 12-wire bound. `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed 4/4. Built with `artifacts/rc-env/Scripts/python.exe qutes-vscode/package.py artifacts/editor-runtimes artifacts/editor-packages --target win32-x64`. VSIX SHA-256 7882d97a91a8c4f2832cf99ed850b4e8afb16f77b07d9c0b836e6bb41fc0ba90. Staged qutes-vscode/tests and the original Bell from HEAD under artifacts/typed-review, set NODE_PATH to qutes-vscode/node_modules and QUTES_VSCODE to Code.exe, and ran `node artifacts/typed-review/qutes-vscode/tests/run-installed.cjs artifacts/editor-packages/qutes-2.0.6-win32-x64.vsix`. Both isolated hosts exited 0. Checked the expanded and paged signed-integer, character and string distributions. The regular Windows profile lists 2.0.6 and its installed debug.cjs hash matches the tested adapter. The CLI location query returned no path, so verification used the profile extension directory. The separate example window is in Restricted Mode. Only the Windows x64 package was built and tested for this change.

V066. Extension 2.0.6 RC1 at `ea40fdfeceb1d039eaca886eac05324a7dbfb0a8`. The verification-only push used `git -c push.followTags=false push origin ea40fdfeceb1d039eaca886eac05324a7dbfb0a8:refs/heads/codex/verify-editor-2.0.6-rc1`. `gh run watch 45009272870 --repo GabrieleMessina/qutes_lang --exit-status` succeeded. Checked the jobs, their full logs and the artifact listing for this exact run. Each target built and installed its own 2.0.6 VSIX and ran both VS Code hosts to exit code 0, including Bell debugging and signed integer, character and string probabilities. The test hosts use isolated profiles, blocked external browser DNS and an extension-host PATH without system Python. The companion compiler workflow also succeeded at the frozen SHA. [Native packages and tests](https://github.com/GabrieleMessina/qutes_lang/actions/runs/45009272870) · [Compiler checks](https://github.com/GabrieleMessina/qutes_lang/actions/runs/45009272871).

Downloaded the five GitHub Actions artifacts with `gh run download 45009272870 --repo GabrieleMessina/qutes_lang --dir artifacts/editor-2.0.6-rc1-45009272870` and named downloads for Linux ARM64 and Windows x64. Verified each package manifest's identity, version and target, hashed the bundled native archive against the frozen runtime checksums, and compared debug.cjs and the embedded source_debug.py against the frozen Git blobs (normalizing line endings). Local copies and SHA256SUMS.txt are under that artifacts directory. These digests cover the VSIX bytes inside the Actions artifacts.

| Package | SHA-256 |
| --- | --- |
| qutes-2.0.6-darwin-arm64.vsix | `18b5967ea576d78630fa0e0ed34a20ffcbf6b56acaf63a7bb312d12fdd97c669` |
| qutes-2.0.6-darwin-x64.vsix | `2d270d95300a0124a9e871b7251a4163138aa3bbb88064ec8d04628dde2365d5` |
| qutes-2.0.6-linux-arm64.vsix | `8362d4c50ccdf619b2d3d2e73a17aab04f12bb5d80f5464883b84556e9088823` |
| qutes-2.0.6-linux-x64.vsix | `8d4e2de2796918f6e30f1cff8b0f6106b9dc0451c01a783bc317ec121449ae63` |
| qutes-2.0.6-win32-x64.vsix | `11c17e360cdc1af16df4e790a215502ed5f9b78cb8e1186171fc036aa44c68f8` |

V067. Local website commit `8265174` tested on Windows against frozen language `ea40fdfeceb1d039eaca886eac05324a7dbfb0a8`. From the website checkout, `npm ci` and `python scripts/build.py --source artifacts/qutes_lang-ea40fdfeceb1d039eaca886eac05324a7dbfb0a8.zip` passed. The downloaded archive and `git -c core.autocrlf=false archive --format=zip --prefix=qutes_lang-ea40fdfeceb1d039eaca886eac05324a7dbfb0a8/ ea40fdfeceb1d039eaca886eac05324a7dbfb0a8` yielded the same canonical source digest `b33ddc3e4c947e83bd22798e2eb7ad25a2347679c11397a29d2accedefa4407b`. All 49 served compiler Python modules matched the frozen sources byte for byte.

With `PYTHONPATH` pointing to `dist/runtime/compiler.zip` and the project's backend environment active, `python tests/test_engine.py` passed both comparisons and `python tests/verify_workbook.py` passed 16 experiments and 72 variants. Serve `dist` on port 4288, set `QUTES_PREVIEW_URL=http://127.0.0.1:4288`, `QUTES_UI_PROFILE=full`, and `QUTES_EXPORT_PYTHON` to the isolated interpreter with Qiskit 2.3.0 and Aer 0.17.2, then run `npm test`. All 14 tests passed with zero skips. Coverage included Chromium, Firefox and WebKit, eight practice labs, 16 workbook downloads executed without Qutes, and the graphical Bell construction and two-Hadamard preview. An additional Chromium check removed the semicolon after `hadamard(alice)`, showed Q1002 and its hint, restored the semicolon and ran Bell with both matching outcomes. All five compiler archive URLs served the correct file signatures to HTTP range requests. This last check covered link availability and archive format. Hosting was exercised only on the local preview.

V068. Production website release. [PR #14](https://github.com/GabrieleMessina/qutes_website/pull/14) merged as `8b2f29d2a610173d6b47b389990f93ca581406c4`. In the website checkout `git rev-parse '8265174^{tree}' '8b2f29d^{tree}'` returned `7cfa4d68f3413e925c40d1d36fb1ea6012390cfe` for both. [PR verification](https://github.com/GabrieleMessina/qutes_website/actions/runs/45011454937) and [production workflow](https://github.com/GabrieleMessina/qutes_website/actions/runs/45012044702) both passed 14 browser checks with zero skips and 72 variants across 16 teaching experiments. `python tests/verify_hosting.py https://qutes-lang.web.app` and `node tests/published-smoke.cjs https://qutes-lang.web.app` passed in the production check. The public compiler manifest changed from `1c560fd` to `ea40fdf`. The hosted Grover exercise returned its marked value, and all five archive links served their expected file signatures and appeared in the checksum list.

Additional Windows verification used `QUTES_PREVIEW_URL=https://qutes-lang.web.app` and `QUTES_EXPORT_PYTHON` pointing to the previously isolated Qiskit/Aer interpreter. `node --test tests/editor-tools.test.cjs tests/standalone.test.cjs` passed all four checks on the public deployment, including light/dark Bell diagnostics, completion, cancellation, source-linked graphical edits, the two-Hadamard preview and downloadable scripts executed without Qutes installed.

V069. [VS Code Marketplace 2.0.6](https://marketplace.visualstudio.com/items?itemName=GabrieleMessina.qutes). Before upload, ran `Get-FileHash -Algorithm SHA256` on all five VSIX artifacts from run 45009272870 and checked them against the immutable values in V066. After the five uploads, queried the public gallery extensionquery endpoint with name filter `GabrieleMessina.qutes`, flags 131, and version `2.0.6`. Downloaded the VSIX for each platform and compared its full SHA-256 to the tested file. All five matched byte for byte. The older universal package is version 1.2.1. All checks passed on [README PR #107](https://github.com/GabrieleMessina/qutes_lang/pull/107). Confirmed `gh api 'repos/GabrieleMessina/qutes_lang/contents/README.md?ref=qutes2.0' --jq '.sha'` returned `bfedefe18f140da351a5a7af36c8c5e8cad51ffd`, the reviewed text.

Checked validation separately with the same gallery query using flags 179, including ExcludeNonValidated. Four targets appeared. The unfiltered Windows entry had no validation flag or error message. With desktop VS Code 1.147.0 x64 and fresh temporary directories, `code --user-data-dir PROFILE --extensions-dir EXTENSIONS --install-extension GabrieleMessina.qutes` installed 1.2.1. Pinning `@2.0.6` returned version not found during review. Stopped desktop polling on the owner's instruction. Windows Marketplace installation remains unverified.

V070. On Windows, `artifacts/rc-env/Scripts/python.exe -B tools/check.py -q tests/test_marketplace_release.py tests/test_source_debug.py tests/test_editor_circuit.py` passed 16 tests. The release regression checks cover version detection, a failed partial upload, exact duplicates and refusal to publish on a checksum conflict. `marketplace.py plan 1cd9da683be2e12838b1da1137c52c0f89b0e6fb` selected check-only, and `marketplace.py plan ea40fdf` reported the version unchanged. Confirmed the pinned vsce exposes its OIDC exchange function.

The final local regression run passed 17 tests, including the per-platform gallery asset lookup. Linked the five V066 candidate files into a temporary artifact tree, generated receipts with the workflow command, and verified their manifests and SHA-256. Queried the Marketplace with gallery flags 131 and the VSIX asset type, downloaded all five returned asset URLs, and exercised the already-published path with the write operation disabled. Corrupting one receipt prevented publication.

After merging, `gh run view 45022170891 --repo GabrieleMessina/qutes_lang --json conclusion,jobs,headSha` confirmed success at `9f8183605388d6f0f99c9b13c3c34fbd18f44f0d` for the four compiler checks and the five native targets. The [publisher job](https://github.com/GabrieleMessina/qutes_lang/actions/runs/45022170891/job/137208072019) verified all five VSIX receipts and logged “Marketplace authenticated this workflow.” Its upload step was skipped as intended for the existing version. This verifies real authentication. The first end-to-end upload under this policy requires a new extension version.

V071. On Windows, `gh pr view 108 --repo GabrieleMessina/qutes_lang --json state,headRefOid,mergeCommit` identified merged tip `25a824e`. `git merge-base --is-ancestor 25a824e 9f81836` succeeded. After cleanup, `git branch --all --list '*verify-editor-marketplace'` and `git ls-remote --heads origin refs/heads/codex/verify-editor-marketplace` returned no matches. Compared GitHub's branch tips, PRs, workflow contents and Actions artifact sizes with the ignored local build directories. All five files in `artifacts/publish-check-bv3c7rjt` with the VSIX extension have the same filesystem identity as the corresponding original release candidates.

V072. On Windows, `artifacts/rc-env/Scripts/python.exe -B tools/check.py -q tests/test_marketplace_release.py` passed all three release tests. Compared the candidate workflow line by line against `9f81836`; the only removed lines were the push event and branch pattern. Checked all five targets, the manual and reusable triggers and the CI publisher's dependency on the native tests. Verified all three deleted branch tips were ancestors of `9f81836` and `git ls-remote --heads` returned none of the three names after deletion.

Extracted both qutes fences from docs/reference/measurement.md and ran qutes run on each with --shots 32 --seed 7. The qubit example gave 11 false/true and 21 true/false pairs; the array gave [1,2] on all 32 shots.

Ran all 13 fenced Qutes examples from docs/reference with compile_source(...).run(shots=32, seed=7), binding steps=3 for the input example. Checked all seven CLI commands on Bell, printed and saved an SVG circuit, executed the CLI-generated Bell module, and ran both Python API examples. The generated count module returned 2 for all 32 shots. No hardware or external publication involved.

Ran tools/publish_wiki.py GabrieleMessina/qutes_lang artifacts/wiki-publication in a dedicated Wiki clone, verified 15 generated pages and all Wiki link targets, committed the output, ran sync again and confirmed an empty staged diff. Confirmed the remote Wiki HEAD was 44d06e247f23a883fcbd4938a9af46f3d8f4408a.

GitHub REST release reads for tags 2.0.0, latest, and 2.0.1 returned 0, 0, and 6 uploaded assets respectively after removal. The original 2.0.0 notes compared equal. Inspect the three Analyze jobs in the CodeQL run for each qutes2.0 revision.

User-program tests (Windows 11, Python 3.12.16). `python tools/check.py -q` passed 1,119 tests, including 18 user-suite regressions. The visualization suite reported one Pillow deprecation warning. Installed the local wheel with `python -I -m pip install --no-index --no-build-isolation --no-deps .` in a separate environment reusing the pinned backend dependencies. `python -I tools/verify_install.py` passed, including the isolated test command, Qiskit/Aer execution and schema-5 rebinding. Invoking the installed qutes.exe on registers.toml returned status 1 and identified the starter’s unset high qubit.

Website verification against f9ac839 on Windows. Built with `npm ci` and `python scripts/build.py` using the local Git archive. `python tests/verify_workbook.py` passed 16 experiments and 72 variants. `python tests/test_engine.py` passed both Qiskit comparisons. All 19 Node website tests passed with Playwright and QUTES_EXPORT_PYTHON set to the isolated Qiskit/Aer interpreter, including Chromium, Firefox, WebKit and runnable downloads. All four starter/solution reports matched the API, including expected and actual evidence. Checks ran on loopback.

The focused compiler suite passed 20 tests covering relative phase, resource ownership, search and width. The first full run exposed three diagram marker regressions. Transparent lexical blocks restore those diagram markers.

## Parameterized circuit experiments

The initial feature branch passed 1,057 tests on Windows with Python 3.13.5, ANTLR 4.13.2, Qiskit 2.3.0 and Aer 0.17.2. The pinned ANTLR regeneration check passed with workspace-local TEMP and TMP. The observable example ran five angles per basis at 4,096 shots. At zero angle the measured Z expectation was 1.000 ideally and 0.800 with 10% symmetric readout error.

After integration with 2.0.2, `python tools/check.py -q tests/test_circuit_parameters.py` passed all 27 cases on Windows with Python 3.13.5. The pinned parser regeneration check and `python examples/observable_sweep.py` also passed. The additional cases verify generic resource counts for controlled symbolic rotations and the concrete-input diagnostics for the standalone exporter and source debugger.

On Windows with Python 3.12.16, `python tools/check.py -q tests/test_program_suite.py tests/test_circuit_parameters.py tests/test_resource_report.py` passed all 66 tests after the merge. Qiskit emitted three deprecation warnings.

For the Qiskit tab rename on Windows, `python -m json.tool resources/lessons/tutorial/course.json` validated the updated course data and `git diff --check` passed.

For the local qutes2.0 merge of feature/user-program-tests, `python tools/check.py -q` passed all 1,167 tests on Windows with Python 3.12.16 and the pinned synthesis dependencies. Qiskit and Pillow emitted four deprecation warnings. The merged tree matches the feature commit outside docs/knowledge.

Dependabot #30 (Windows, Node 22.19.0, npm 10.9.3). In `qutes-vscode`, `npm ci --ignore-scripts --no-audit --no-fund` succeeded, `npm ls minimatch --all` showed only 11.0.11 under vsce 4.1.1, and `npm audit --package-lock-only --json` reported zero vulnerabilities. `node node_modules/@vscode/vsce/vsce ls --no-dependencies` listed the extension files. From the repository root, `node --test editors/language.test.mjs qutes-vscode/tests/highlighting.cjs` passed all four tests.
