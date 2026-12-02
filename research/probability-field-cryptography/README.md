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
