# Probability Field Cryptography: reproducibility and verification

Read [the working preprint](paper.md). Research direction: Oblivion1276; AI-assisted analysis. No peer review or security/continuum proof is claimed.

## Python

Run `python3 experiment.py` from this directory. The finite Collatz and gauge calculations were rerun with matching outputs. The energy policy uses abstract work ticks, not verified joules. The thermal examples are analytic, not hardware observations.

## Lean 4 / mathlib

Copy `formal/PFC.lean` into a Lean project with a compatible mathlib installation, then run `lake env lean PFC.lean` from that project (adjust the path if copied elsewhere). These are elementary candidate lemmas, not a mechanized proof of the full research programme. Lean was unavailable in the authoring runtime; no successful compilation is claimed. Please report diagnostics and pin the toolchain when independently reproducing.

## TLA+ / TLC

From the formal directory, with Java and the official tla2tools.jar installed, run:

```sh
java -cp /path/to/tla2tools.jar tlc2.TLC -config Convergence.cfg Convergence.tla
```

The model is bounded and abstracts the relevant transitions. TLC was unavailable in the authoring runtime; no model-checking result is claimed. See https://lamport.azurewebsites.net/tla/tla.html and https://leanprover-community.github.io/ for tooling.

## PFC-003 (v0.2, December 3, 2026)

The [updated paper](paper.md) now includes sections 11–13 on fixed-domain temporal reversibility, nonconservative circulation, driven thermodynamics and post-quantum analysis.

Run `python3 temporal_experiment.py` using the Python standard library; compare with [the recorded results](pfc003-results.txt). These controls were executed: 5,120 round trips passed, two directed cost paths exhibited opposite asymmetries, the driven first-law and cycle examples were checked, and Grover/Shor toy distributions were simulated. No actual hardware energy, quantum hardware or production cipher was tested.

Candidate formalizations: [TemporalField.lean](formal/TemporalField.lean), [TemporalField.tla](formal/TemporalField.tla), [TemporalField.cfg](formal/TemporalField.cfg). Run `lake env lean TemporalField.lean` in a compatible mathlib project and `java -cp /path/to/tla2tools.jar tlc2.TLC -config TemporalField.cfg TemporalField.tla` from `formal/`. Neither Lean nor TLC was available locally; these are unexecuted sources.


## PFC-004B (v0.3, December 6, 2026) — True Name

Section 14 of the [working preprint](paper.md) introduces protected identity, authorized model evolution, neural integrity monitoring and hardware-backed recovery. Run `node true_name_experiment.mjs` for the [finite integer-vector control](true_name_experiment.mjs). Equivalent JavaScript logic was executed for 256 trials; this is not trained-model validation or a cryptographic security proof. PFC-004A structural cryptanalysis, physical telemetry and hardware experiments remain open.
