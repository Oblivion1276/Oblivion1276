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


## PFC-004B (v0.3, December 6, 2026) — True Name

Section 14 of the [working preprint](paper.md) introduces protected identity, authorized model evolution, neural integrity monitoring and hardware-backed recovery. Run `node true_name_experiment.mjs` for the [finite integer-vector control](true_name_experiment.mjs). Equivalent JavaScript logic was executed for 256 trials; this is not trained-model validation or a cryptographic security proof. PFC-004A structural cryptanalysis, physical telemetry and hardware experiments remain open.


## PFC-004A / True Name (v0.4, December 6, 2026)

- [Research Lab application source](research_lab/index.html): download the single HTML file using GitHub's Raw/Download control and open it in a modern browser. No build, server, GPU, model or external dependency is required. The app contains the experiment routines, 3D point graph, layers, heatmap, data view, JSON import/export and identity field simulator. Browser integration has not been independently tested.
- [Executable controls](research_lab/experiments.js): run `node research_lab/experiments.js` from this directory, or use Run all experiments in the application. [Recorded results](research_lab/results.json).
- [Paper, section 15](paper.md): equations, methodology, negative structural and distribution-shift results, and pending research gates.

All graph data are synthetic unless imported, in which case they remain unverified. No actual LLM, neural backdoor, secure signature implementation or hardware chip was tested. The clock invariant demonstrates that the reversible field is not a secure pseudorandom permutation.

The newly authored Research Lab software is provided under the [MIT license](research_lab/LICENSE); this license is scoped to the lab, not the entire repository or prior papers.


## PFC v0.5 (December 6, 2026)

[Paper section 16](paper.md) adds literary credit to *Shadow Slave* by Guiltythree, identity plurality/conflict resolution, PFC-005A public-clock synchronization, and actual CPU neural telemetry. Run `node research_lab/identity_clock_controls.js` for the eight identity cases and 5,120 clock round trips. Run `python3 research_lab/neural_telemetry.py --out telemetry` with PyTorch installed in an isolated Python environment (tested 2.10.0+cpu; official install instructions https://pytorch.org/get-started/locally/). Import `telemetry/measured_telemetry.json` into the [v0.5 lab](research_lab/index.html), or download and import [the rounded measured example](research_lab/measured_example.json). [Neural results](research_lab/neural_results.json) contain signed activation values for two probes (signed here means positive/negative numbers, not cryptographically signed). The lab imports normalized magnitude and architectural connectivity; full observations are recorded separately. No pretrained model or GPU needed. The browser UI has not been independently tested; actual LLM defenses, cryptographic authentication and hardware remain open.


## PFC v0.6 (December 6, 2026)

[Section 17](paper.md) supersedes multiple-True-Names-per-agent as the intended architecture: one canonical identity per intelligence, contextual personas/aliases/application suits. Run `python3 research_lab/ewc_roles.py` with CPU PyTorch to reproduce the five-seed EWC, freezing, replay and separate-head experiment; the script generates full seed-level `ewc_results.json`. [Executed summary](research_lab/ewc_summary.json). Negative EWC controls and independent-head limitations are retained. No LLM or security defense validation. APS integration is proposed; no Yggdrasil deployment change.


## PFC v0.7 (December 9, 2026) — PFC-SPF-001

[Paper section 18](paper.md#18-pfc-v07--pfc-spf-001-semantic-probability-fields-aligned-representations-and-protected-conceptual-identity-december-9-2026) introduces the hybrid conceptual ontology, choice, contextual distributions, geometric alignment, conceptual integrity and exact versus semantic encryption tracks. Run `node research_lab/spf_alignment_controls.js` for the [synthetic controls](research_lab/spf_alignment_controls.js); [recorded results](research_lab/spf_alignment_results.json). Executed JavaScript controls show exact 2D rotation alignment, failure of rotation alone on a shear, geometry leakage, one-anchor rotation recovery, toy drift detection and loss/leakage in random aliases. No actual neural model or encryption implementation was tested. Standard authenticated encryption remains the security baseline; SPF/PFC is experimental. No Yggdrasil deployment changes.
