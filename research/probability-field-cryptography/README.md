# Probability Field Cryptography: reproducibility and verification

Read [the working preprint](paper.md). Research direction: Oblivion1276; AI-assisted analysis. No peer review or security/continuum proof is claimed.

## Python

Run `python3 experiment.py` from this directory. The finite Collatz and gauge calculations were rerun with matching outputs. The energy policy uses abstract work ticks, not verified joules. The thermal examples are analytic, not hardware observations.

## Lean 4 / mathlib

Copy `formal/PFC.lean` into a Lean project with a compatible mathlib installation, then run `lake env lean PFC.lean` from that project (adjust the path if copied elsewhere). These are elementary candidate lemmas, not a mechanized proof of the full research programme. Lean was unavailable in the authoring runtime; no successful compilation is claimed. Please report diagnostics and pin the toolchain when independently reproducing.

## TLA+ / TLC

From `formal/`, with Java and the official [TLA+ v1.7.4 release JAR](https://github.com/tlaplus/tlaplus/releases/tag/v1.7.4), run:

```sh
java -XX:+UseParallelGC -cp /path/to/tla2tools.jar tlc2.TLC -workers 1 -config Convergence.cfg Convergence.tla
java -XX:+UseParallelGC -cp /path/to/tla2tools.jar tlc2.TLC -workers 1 -config TemporalField.cfg TemporalField.tla
```

Reproduced December 3, 2026 with TLC 2.19 (revision `5a47802`) and OpenJDK 21.0.13.1.
JAR SHA-256: `936a262061c914694dfd669a543be24573c45d5aa0ff20a8b96b23d01e050e88`.

| Model | States generated | Distinct states | Result |
| --- | ---: | ---: | --- |
| `Convergence` (unchanged) | 43,680 | 6,240 | No errors |
| `TemporalField` (scalar assignments; unchanged configuration) | 132,096 | 65,536 | `TypeOK` and `RoundTrip` passed |

The original temporal model stopped while generating initial states because the tuple equality did not bind `x`. The correction binds each variable separately in both initial and successor states without changing the forward or backward functions. These are bounded model checks, not a proof of general reversibility or cryptographic security.

## PFC-003 (v0.2, December 3, 2026)

The [updated paper](paper.md) now includes sections 11–13 on fixed-domain temporal reversibility, nonconservative circulation, driven thermodynamics and post-quantum analysis.

Run `python3 temporal_experiment.py` using the Python standard library; compare with [the recorded results](pfc003-results.txt). These controls were executed: 5,120 round trips passed, two directed cost paths exhibited opposite asymmetries, the driven first-law and cycle examples were checked, and Grover/Shor toy distributions were simulated. No actual hardware energy, quantum hardware or production cipher was tested.

Formalizations: [TemporalField.lean](formal/TemporalField.lean), [TemporalField.tla](formal/TemporalField.tla), and [TemporalField.cfg](formal/TemporalField.cfg). The TLC result is above. Lean remains unverified; to reproduce the Lean check, run `lake env lean TemporalField.lean` in a compatible mathlib project.
