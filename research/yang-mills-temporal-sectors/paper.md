# Exploratory SU(2) Yang–Mills Spectroscopy and Temporal-Sector Coupling: Finite-Lattice Evidence, Spectral Constraints, and a Research Program

**Version 0.1 — December 1, 2026. Working preprint, not peer reviewed.**  
Research direction and original questions: **Oblivion1276**. Mathematical exposition, computations and drafting: AI-assisted (OpenAI GPT). Earlier mathematical and physical results are attributed below.

## Abstract

We investigate the four-dimensional pure SU(2) Yang–Mills mass-gap problem through finite-lattice scalar-channel spectroscopy and separately examine a proposed cross-force, gravitational and temporal-sector mechanism. Earlier exploratory Monte Carlo runs at bare coupling beta = 2.2 compared loop operators, spatial APE smearing, overrelaxation, and matched spatial volumes. The matched 4³×12 and 6³×12 ensembles each contain 1,300 configurations; the larger lattice did not improve the late-time signal in these samples. Neither yields a statistically defensible effective-mass plateau. We prove a limited negative result for a nonnegative temporal-echo filter: it preserves spectral support, and therefore cannot generate a mass gap. A two-sector harmonic model illustrates why coupling and relative temporal phase must be distinguished from physical chronology violation. We formulate testable constraints on a prospective gauge-invariant gravitational/temporal theory and supply candidate Lean and TLA+ formalizations of elementary finite-model properties. No continuum construction, positive mass-gap proof, or new physical mechanism is claimed.

## 1. Problem, motivation, and epistemic status

The Clay problem asks for a nontrivial quantum Yang–Mills theory on R⁴ for every compact simple gauge group, satisfying appropriate axioms, with a positive gap above its vacuum [1]. With the physical Hamiltonian H vacuum-normalized, the spectral target is

$$\Delta=\inf(\sigma(H)\setminus\{0\})>0.$$

A finite lattice, a finite-volume gap, a scalar-channel exponential, and a positive continuum gap across the entire physical spectrum are different statements. Our project initially considered nuclear-size effects, spectral frequencies and strong-force energy transfer, then narrowed to pure SU(2). We preserve the additional hypotheses as separate work. The pure theory does not contain electrically charged quarks, electroweak bosons, a Higgs field, or dynamical gravity.

The central speculative proposal is that energy transferred among strong, electromagnetic and weak sectors may interact with Higgs/gravitational degrees of freedom, perhaps through distinct temporal sectors, generating a gravitational disturbance and contributing to effective mass. This is a hypothesis to constrain, not an observed effect. In established QCD, confinement and dynamical scales are not evidence of a new temporal mechanism; photon energy transfer can already occur through charged matter. Energy is not created by a massless photon. The physical W and Z bosons are massive.

## 2. Lattice formulation and methodology

On a periodic four-dimensional hypercubic lattice, a directed link has U_mu(x) in SU(2). The elementary plaquette product is

$$U_{\mu\nu}(x)=U_\mu(x)U_\nu(x+\hat\mu)U_\mu(x+\hat\nu)^{-1}U_\nu(x)^{-1}.$$

The Wilson action [2] is

$$S_W[U]=\beta\sum_p(1-\tfrac12\operatorname{ReTr}U_p),\quad \beta=4/g_0^2.$$

The lattice measure is proportional to exp(-S_W) times product Haar measure. Local gauge transformations act by U_xy -> g_x U_xy g_y^{-1}; a closed path product transforms by conjugation at its basepoint, hence its trace is invariant. This algebraic identity is independent of lattice dynamics and does not imply a gap.

The earlier numerical program used local Metropolis proposals interleaved with action-preserving microcanonical overrelaxation; overrelaxation alone is not ergodic. Spatial-only APE smearing improves overlap without explicitly smearing across time slices. Time-slice observables are spatial averages of plaquettes, 1×2 rectangles and 2×2 squares. They are in the cubic A1++ channel, coupling to continuum scalar states and possibly higher-spin admixtures.

For loop operators O_a, the connected correlator is

$$C_{ab}(t)=\langle (O_a(t)-\langle O_a\rangle)(O_b(0)-\langle O_b\rangle)\rangle.$$

In a vacuum-dominated positive-transfer-matrix setting with periodic temporal extent T, the approximate spectral form is

$$C_{ab}(t)\simeq\sum_{n>0}Z_{an}\overline{Z_{bn}}(e^{-E_nt}+e^{-E_n(T-t)}).$$

Finite-temperature contributions and excited-state contamination may matter. Log-ratio effective energies away from the midpoint and periodic cosh-ratio estimates elsewhere are diagnostics. We also considered C(t)v=lambda(t,t0)C(t0)v, a covariance-truncated generalized eigenvalue method [3]. Correlator signs, fit stability, autocorrelation, independent chains, operator redundancy, and fit-window uncertainty are essential; one must not take a logarithm of a nonpositive noisy estimate.

## 3. Earlier numerical observations (November 9, 2026)

This section transcribes results from the earlier consolidated research notebook; the raw historical ensembles and original simulator have not been recovered into this publication package, and these Monte Carlo runs were not rerun for v0.1. The numerical evidence is therefore explicitly historical and not independently reproducible from this paper alone.

Initial unsmeared 4³×8 and 6³×10 experiments used beta=2.2. Aggregate baseline correlators survived but the initial per-configuration series was unavailable. Two subsequent 4³×8 chains each stored 1,000 configurations. Without overrelaxation the estimated effective plaquette counts were about 48 and 57; with two overrelaxation sweeps after each Metropolis sweep they rose to about 176 and 220. In the latter run the smeared rectangle's exploratory periodic-cosh estimates in lattice units were 1.200 ± 0.112 (lags 1–2), 0.963 ± 0.252 (2–3), and 1.536 ± 0.871 (3–4). These are not a validated plateau.

The expanded 6³×12 design used two independent chains, 650 recorded configurations each, 350 thermalization cycles, five Metropolis sweeps per recorded configuration and two overrelaxation sweeps after each Metropolis sweep. APE levels were 0, 4, 8. The six operators were P1_s0, P1_s4, P1_s8, R12_s4, S22_s4, S22_s8. The reported maximum absolute gauge-invariance discrepancy under random local transformations was about 2.2e-16. Plaquette autocorrelation estimates were 3.05 and 2.17 recorded intervals, corresponding to roughly 107 and 149 effective samples.

A matched 4³×12 control used the same algorithm, coupling, operator basis and sample count, with different seeds:

| Diagnostic | 4³×12 | 6³×12 |
|---|---:|---:|
| Configurations | 1300 | 1300 |
| Mean plaquette, chain 1 | 0.571758 | 0.570019 |
| Mean plaquette, chain 2 | 0.570410 | 0.570295 |
| Approximate summed effective plaquette count | 300 | 256 |
| CPU-seconds, including startup | 65.6 | 202.6 |
| Effective plaquette count/CPU-second | 4.57 | 1.26 |
| S22_s4 signal/noise, lag 2 | 5.99 | 3.89 |
| S22_s4 signal/noise, lag 3 | 2.19 | 0.68 |
| R12_s4 signal/noise, lag 2 | 5.13 | 3.92 |
| C(0) condition number | ~2150 | ~1970 |

Chain-respecting block jackknife used 25 stored configurations per block. At the larger volume, R12_s4 effective masses were 1.408 ± 0.224 (lags 1–2) and 1.320 ± 0.556 (2–3); lag 4 was not positive. Only three covariance directions survived a cutoff at 2% of the largest eigenvalue in both six-operator bases.

Interpretation: increasing spatial size under this limited sampling budget did not improve the long-time scalar signal. It does not imply that finite-volume effects are absent. CPU time is not a measurement of electrical energy. The immediate priorities are improved estimators, nonredundant nonplanar loops and multilevel variance reduction [4], then a matched volume/coupling ladder. Physical mass estimates require scale setting; a fixed physical mass generally corresponds to lattice am tending to zero as a tends to zero.

## 4. A temporal-echo no-go proposition

Let a nonzero positive spectral measure mu on [0,infinity) have finite Laplace transform for t>0. In an infinite-time, vacuum-connected model,

$$C(t)=\int_{[0,\infty)}e^{-Et}\,d\mu(E).$$

Define a nonnegative observational echo at delay tau>=0 and strength lambda>=0:

$$C_{\rm echo}(t)=C(t)+\lambda C(t+\tau).$$

**Proposition 1.** Its spectral measure is dnu(E)=(1+lambda exp(-E tau))dmu(E), and supp(nu)=supp(mu). In particular the infimum of the positive spectral support is unchanged.

**Proof.** Substitute the integral into the two terms. For finite E>=0 the multiplier lies between 1 and 1+lambda. For every measurable set B, mu(B)<=nu(B)<=(1+lambda)mu(B). Thus mu and nu have exactly the same null sets; equivalently their open-neighborhood support criteria coincide. QED.

The proposition generalizes to a finite sum of nonnegative delayed copies including a strictly positive undelayed term. It applies to an observation filter, not arbitrary interacting nonlocal field theories. A signed coefficient can instead cancel support or destroy positivity. This makes spectral support and reflection positivity critical constraints on proposed temporal mechanisms.

Example: if C(t)=exp(-mt) with m>0, the echo multiplies amplitude by 1+lambda exp(-m tau), not m. If C(t)=1/(1+t) (the Laplace transform of exp(-E)dE), the support still extends to arbitrarily small positive E. Neither apparent change in effective slope nor temporal reflection is evidence of a new excitation.

## 5. Temporal-sector interaction hypothesis

Let sector A be a gauge-invariant observable algebra of an ordinary gauge/matter model and sector B describe proposed additional degrees of freedom. Consider a schematic Euclidean coupling

$$S_{\rm bridge}=\lambda\int dt\,dt'\,K(t,t')O_A(t)O_B(t').$$

Spatial dependence and invariant integration must be specified in a full theory. A kernel nonlocal in Euclidean time is not automatically compatible with a positive Hamiltonian or causal Lorentzian evolution. No literal past-directed signal is implied. Temporal reflection in time-modulated media and photonic closed-timelike-curve analogues [5,6] do not demonstrate physical chronology violation.

A useful exactly soluble sanity check is a positive semidefinite quadratic two-mode stiffness matrix with a temporal-mode phase,

$$M(\omega)=\begin{pmatrix}a&z(\omega)\\\overline{z(\omega)}&b\end{pmatrix},\qquad z(\omega)=c e^{i\omega\tau}.$$

Its eigenvalues are (a+b±sqrt((a-b)^2+4|z|²))/2. A single phase is removable by a diagonal unitary, so these eigenvalues do not depend on tau. This is a statement about the matrix at fixed frequency, not a general claim about poles of a frequency-dependent propagator. Two paths z=c1+c2 exp(i omega tau) change |z|²=c1²+c2²+2c1 c2 cos(omega tau), hence can change the eigenvalues. Positive semidefiniteness requires a,b>=0 and ab>=|z|², and this is weaker than reflection positivity for the full Euclidean covariance.

If a=0, b>0 and c nonzero, the determinant is negative; a purely off-diagonal coupling of a zero stiffness mode is unstable. A stable toy model needs diagonal counterterms or a coupling such as k(q_A-q_B)². If the second sector has bare stiffness m², the matrix [[k,-k],[-k,k+m²]] has determinant k m² and positive trace for k,m²>0, so both normal-mode stiffnesses are positive. This is an elementary oscillator example with an explicit restoring term, not a gauge-invariant mass generation theorem. Earlier toy work reported an excitation around 0.485 lattice units under a particular stable coupling and no change under a single shifted connection, with positivity concerns under competing connections; those numerical toy parameters are not available here and the value is not used as proof.

## 6. Gravitational and cross-force research direction

A conventional starting point, independent of the temporal proposal, is a gauge/matter theory coupled to a metric, with Einstein-Hilbert term (in units c=hbar=1)

$$S_{\rm EH}=\frac{1}{16\pi G}\int d^4x\,\sqrt{-g}(R-2\Lambda),\qquad G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu}.$$

Gauge field strengths use the covariant commutator; the Yang–Mills stress tensor follows by metric variation of its action. General covariance requires compatible total stress-energy conservation. Known gauge and matter interactions can exchange energy; gg -> gamma gamma through a charged-quark loop is not a new energy source. An extension with additional fields or a temporal bridge must specify the field content, action, symmetries, units, degrees of freedom, and conserved total stress-energy, and reproduce known physics in a decoupling limit.

Hypothesis H1: a consistent gauge-invariant cross-sector coupling could modify gauge-invariant spectral observables or generate a measurable gravitational disturbance. Hypothesis H2: temporal memory kernels could modify correlations beyond an observational echo. Hypothesis H3: any effective mass attributed to such a mechanism must be distinguished from ordinary Higgs physics, QCD binding energy and gravitational response to stress-energy. No evidence in the reported data establishes H1–H3. A physical gravitational wave is a propagating metric perturbation, not merely a ripple in a numerical probability field.

The original nuclear-size/frequency-grid question remains an independent control problem: isotope shifts are influenced by nuclear charge radii, recoil and QED effects; they do not directly measure the pure SU(2) gap. No mathematical relation to the Riemann hypothesis is established.

## 7. Verification and open research gates

The companion Lean file states elementary group cancellation/conjugation and positivity lemmas; the TLA+ model enumerates a bounded finite spectral-support echo example. These are candidate formalizations, not checked in the current environment (Lean and TLC were unavailable). A finite support model cannot establish continuum QFT. Run the supplied commands in the formalization notes; contributions including machine-checked proofs are invited.

Proposed next experiments: (1) reproduce historical scalar data with raw per-chain configurations and fixed seeds, thermalization and autocorrelation diagnostics; (2) preregister multi-time fit and operator-selection criteria; (3) implement a two-level estimator and measure effective precision per computational resource; (4) test the reflection-positive quadratic kernels against negative-eigenvalue counterexamples; (5) investigate invariant stress tensors and causality of any proposed bridge; (6) demonstrate scale-controlled continuum and infinite-volume convergence, construction of a physical Hilbert space, and uniform physical spectral bounds. None of these last continuum tasks is complete.

## 8. Conclusion

The finite simulations establish useful estimator limitations, not the mass gap. The positive echo proposition rules out a simple class of temporal-filter explanations for new gaps. The two-sector model identifies phase-removal and stability constraints, providing falsifiable groundwork for the more speculative gravity/temporal hypothesis. Further independent work is needed on data recovery, larger ensembles, exact bounds, positivity, renormalization and the continuum construction.

## References

1. A. Jaffe and E. Witten, *Quantum Yang–Mills Theory*, Clay Mathematics Institute: https://www.claymath.org/millennium/yang-mills-the-maths-gap/
2. K. G. Wilson, Confinement of Quarks, Phys. Rev. D 10 (1974), 2445. https://doi.org/10.1103/PhysRevD.10.2445
3. B. Blossier et al., On the generalized eigenvalue method for energies and matrix elements in lattice field theory. https://arxiv.org/abs/0902.1265
4. Exponential error reduction for glueball calculations using a two-level algorithm in pure gauge theory, Phys. Rev. D 110 (2024), 054515. https://doi.org/10.1103/PhysRevD.110.054515
5. M. Ringbauer et al., Experimental simulation of closed timelike curves, Nature Communications 5 (2014), 4145. https://doi.org/10.1038/ncomms5145
6. H. Moussa et al., Observation of temporal reflection and broadband frequency translation at photonic time interfaces, Nature Physics (2023). https://doi.org/10.1038/s41567-023-01975-y
7. Companion project, *Probability Field Cryptography*, ../probability-field-cryptography/paper.md (see research directory).
8. Earlier project research: November 9 consolidated Yang–Mills notebook and November 9–10 temporal-echo addendum (historical research records; raw ensembles not attached to this release).

**Availability and attribution:** original research questions by Oblivion1276; AI-assisted exposition. No independent peer review or formal verification of the complete theory is claimed. Numerical summaries are retained with their provenance and limitations.