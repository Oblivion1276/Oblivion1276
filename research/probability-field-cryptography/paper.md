# Probability Field Cryptography (PFC): Reversible Convergence, Gauge-Field Event Dynamics, and Configurable Thermodynamic Costs

**PFC-001/002 consolidated working preprint — version 0.1, December 1, 2026**  
Research direction and original questions: **Oblivion1276**. Mathematical formulation, numerical verification, and writing: AI-assisted (OpenAI GPT). Not peer reviewed; not a deployable cipher.

## Abstract

We propose Probability Field Cryptography (PFC), a research framework in which ordered secret events, probability distributions over transformations, convergent paths, non-Abelian gauge transport, and gravitational-inspired potentials interact with explicit computational-energy policies. Our first exact experiments use an accelerated Collatz map lifted into a history register: all 20,480 round trips over 4,096 inputs and five depths are recovered, while the visible projection contracts to 337 distinct states after 32 steps. For uniform consecutive inputs, a single step loses asymptotically one-third of a bit in its visible projection. A finite quaternion-group model distinguishes two convergent paths through relative holonomy; all 262,144 local gauge assignments preserve the loop trace. A conservative potential model gives directional cost asymmetry but constrains the difference to endpoint potentials. We formulate a driven extension, a thermal energy-estimation model, and an adversarial energy-to-success metric. Exact joule enforcement, cryptographic hardness, physical gravitation, continuum Yang–Mills and secure autobiographical credentials remain open research questions. Python experiments and candidate Lean/TLA+ models accompany the paper.

## 1. Research objective and scope

Standard disk encryption (e.g. XTS-AES [1]) uses a fixed, public, key-dependent block transformation and a sector-dependent tweak. Probability already plays central roles in randomized encryption, entropy, key generation and security definitions [2]. PFC asks a distinct design question: can an evolving field of probabilities control reversible information trajectories, while explicit energy policies allow expensive encryption/cheap authorized decryption, the opposite, or dynamically varying authorized costs?

This is a research programme, not a claim of a superior cryptosystem or a new branch of physics. Related work includes reversible computation [3], pseudorandom permutations and Feistel constructions [4], memory- and bandwidth-hard functions [5,6], stochastic thermodynamics [7] and the earlier Collatz study [8]. The companion Yang–Mills paper [9] preserves the broader hypotheses about interacting strong, weak, electromagnetic, Higgs and gravitational sectors, mass, gravitational disturbances and temporal coupling; those are speculative physical hypotheses. We use mathematically defined analogues here, not evidence of physical gravitational encryption.

## 2. State, probability, and reversibility

Let the experimental state be X=(x,h,U,V,Phi,e), where x is visible information, h a hidden history, U a gauge configuration, V a potential, Phi a probability distribution, and e an accumulated modeled cost. Let F_j be reversible event operators on a complete domain. A secret key K and public context (nonce, sector, version, round) determine or protect the event sequence j_1,...,j_N. Then

$$C=F_{j_N}\circ\cdots\circ F_{j_1}(P),\qquad P=F_{j_1}^{-1}\circ\cdots\circ F_{j_N}^{-1}(C).$$

Reversibility of the component operators is insufficient if the decoder cannot recover the event sequence, or if state-dependent selection causes two complete inputs to collide. An implementation must retain a protected history, reconstruct it from shared inputs, or use an invertible wrapper such as a Feistel step (L,R)->(R,L xor f_K(R,t)). Its inverse is (L',R')->(R' xor f_K(L',t),L'). This makes even a noninvertible field function reversible, not necessarily secure. A history register can grow and may be observable; it is not a cryptographic secret by itself. A finite permutation on equal-length blocks cannot be many-to-one. Convergence therefore applies to a projection or to separate authorized key-recovery mechanisms.

For a key-dependent field, define weights p_j(x,t,K)>=0 with sum_j p_j=1. To replay sampled transitions, use deterministic secret-dependent sampling with a specified public nonce and exact arithmetic, or store authenticated encrypted event choices. Nonces and public metadata are not secret entropy. Floating-point differences across devices must not alter the cryptographic result. Sampling bias, side channels, and state-dependent branching require independent analysis.

## 3. Exact Collatz lift and conditional information loss

On positive integers define accelerated Collatz T(n)=n/2 for even n and (3n+1)/2 otherwise. Set b=n mod 2 and lift

$$L(n,h)=(T(n),2h+b).$$

**Proposition 1 (injective lift).** On positive n and nonnegative integer h, L is injective and invertible onto its image.

Proof: for (m,h') in the image recover b=h' mod 2 and h=floor(h'/2). If b=0 recover n=2m; if b=1 recover n=(2m-1)/3. The latter is an odd positive integer on the reachable odd branch. These rules recover the original pair. Iterating with a known number of steps permits leading zero parity bits to be recovered; the history is unbounded in this simple construction. This is a direct instance of established history-preserving reversibility.

Let X be uniform on {1,...,N}, with N even. The only distinct-input collisions of one T step occur between an odd n and the even integer 3n+1, provided 3n+1<=N. There are D_N=floor((N+2)/6) such pairs. Each output has at most two preimages. Since an equiprobable collision pair has one bit of posterior uncertainty,

$$H(X|T(X))=H(X)-H(T(X))=2D_N/N\longrightarrow 1/3\ \mathrm{bit}.$$

The limit is conditional uncertainty, not key entropy, and does not solve the Collatz conjecture. For t steps and preimage counts c_y, H(X|T^t(X))=sum_y (c_y/N) log2(c_y).

### 3.1 Computational experiment

The companion Python program uses exact integers, tests all initial n=1,...,4096 and records the complete lift. The experiment was rerun on December 1 and reproduced the previous output exactly.

| Depth | Distinct visible states | Largest preimage | Conditional bits | Distinct full states | Round-trip failures |
|---:|---:|---:|---:|---:|---:|
| 1 | 3413 | 2 | 0.333496094 | 4096 | 0 |
| 4 | 2134 | 7 | 1.209339819 | 4096 | 0 |
| 8 | 1362 | 21 | 2.171447053 | 4096 | 0 |
| 16 | 794 | 153 | 3.654222457 | 4096 | 0 |
| 32 | 337 | 766 | 6.227662063 | 4096 | 0 |

All 20,480 round trips pass. Visible-state counts decline 91.77% by depth 32; full-state uniqueness remains. No asymptotic convergence assertion is necessary.

## 4. Gravitational cryptographic events and gauge interactions

Define a discrete graph of information events with an assigned metric d. A candidate gravity-inspired softened potential is

$$V_K(x,t)=-\sum_i\frac{\mu_i(t)}{\sqrt{d(x,e_i)^2+\epsilon^2}},\quad\epsilon>0.$$

The e_i are event centers; mu_i are modeled strengths, and all terms must use compatible units. On a continuous state manifold the negative gradient defines a modeled attraction; on a discrete graph use finite differences. This is a numerical potential, not the Einstein equations. If physical gravitation is investigated, the companion physics paper's covariant action and stress-energy constraints must be satisfied independently.

For exact finite gauge transport choose Q8={±1,±i,±j,±k}, a subgroup of SU(2), with ij=k and ji=-k. Take the actual Collatz paths 3->5->8 and 32->16->8 and add a common abstract event selector S (not a Collatz transition). The graph has six distinct vertices. Assign three edge labels on route A (i,j,1) and on B (j,i,1). Then U_A=k, U_B=-k. For the relative closed loop W=U_A U_B^{-1}=-1 define

$$q(W)=1-\tfrac12\operatorname{ReTr}(W).$$

The SU(2) fundamental trace gives q=2; a matched control with identical route products gives q=0.

**Proposition 2 (closed-loop gauge invariance).** Under local transformations U_xy -> g_x U_xy g_y^{-1}, both route products transform as U_r -> g_S U_r g_8^{-1}. Hence W -> g_S W g_S^{-1}, and q is unchanged by trace cyclicity. Open path products themselves are covariant, not invariant.

The Python experiment enumerates all 8^6=262,144 local gauge assignments and reports zero failures. Q8 has only eight elements and is not a secure key space. This algebraic graph calculation is neither a simulation of four-dimensional continuum Yang–Mills nor evidence of its mass gap.

## 5. Asymmetric energy and a conservative-potential limitation

For the two routes assign V(S)=-1, V(3)=-2, V(5)=-3, V(32)=-1.5, V(16)=-2.5, V(8)=-4. Define positive directed transition cost in dimensionless modeled units

$$w(x,y)=1+\max(0,V(y)-V(x)).$$

Both forward paths cost 3 and both reverse paths cost 6. Either direction can be designated encryption, allowing high-encryption/low-decryption or low-encryption/high-decryption costs. These costs are assigned scores, not electrical joules.

**Proposition 3 (endpoint constraint).** For any finite directed path pi and reverse pi^R,

$$W(\pi)-W(\pi^R)=V(x_{\rm end})-V(x_{\rm start}).$$

Proof: max(0,d)-max(0,-d)=d. Sum over edges and telescope. Thus the forward/reverse difference cannot vary independently between two routes with identical endpoints in a fixed conservative landscape.

A driven extension can use a time-dependent potential V_t, external work, direction-dependent friction or a history-dependent protocol. One possible generalization is w_t(x,y)=b_t(x,y)+max(0,V_t(y)-V_t(x))+d_t(x,y), with b_t>=0 and d_t>=0. Comparing reverse trajectories requires specifying the reversed protocol, reservoir exchanges and history; arbitrary directed scores are not a thermodynamically consistent physical model. For a physical interpretation, a transition kernel must satisfy an appropriate local detailed balance relation with explicitly defined heat/work and reservoirs.

Our route-level probability experiment uses reference-dependent barriers B_A=3, B_B=3+lambda q(W), and

$$p_r=\frac{e^{-B_r/\theta}}{\sum_s e^{-B_s/\theta}},\quad\theta>0.$$

At theta=1, lambda=0 gives (.5,.5), lambda=1 gives (.880797078,.119202922), and lambda=2 gives (.982013790,.017986210). The reference preference is imposed by design. This is a distribution on entire paths, not a locally equilibrated Markov process or new entropy source.

## 6. Temporal interactions and cryptographic mass-gap analogue

The companion physics study examines a speculative nonlocal temporal bridge and proves that a nonnegative delayed observational echo preserves spectral support. In PFC one may instead introduce driven field history, e.g. Phi_{t+1}=G_K(Phi_t,x_t,h_t) and a bounded kernel on past event records. A time-dependent configuration must be recoverable during inverse evolution. One may record field updates or embed them in an invertible joint update; a one-way dissipative update generally loses information.

A schematic combined score can be written as S_PFC=a S_gauge+b S_gravity+c S_event+d S_temporal+e S_information after normalization. These terms must be explicitly defined before this becomes a usable model. Gauge-invariant terms can be constructed from loop traces. Temporal terms must not be mistaken for physical time travel. The term "cryptographic mass gap" denotes a proposed graph barrier, not the Yang–Mills spectral gap:

$$\Delta_K=\min_{\pi:x_0\to x_*}\max_{x\in\pi}(V_K(x)-V_K(x_0)).$$

On a finite graph with at least one allowed route this minimax quantity is well-defined. It is zero if a nonascending route exists. It does not exclude an algorithm that directly computes x_* without following graph edges. Showing computational hardness requires a defined adversary and a reduction or credible independent cryptanalysis.

## 7. Thermodynamic Event Measurement (TEM)

Energy in joules is the time integral of electrical power. Temperature is not energy. Let T(t) be component temperature, T_a constant ambient temperature, C_th effective thermal capacitance in J/K, R_th thermal resistance in K/W. A first-order lumped model [10] obeys

$$C_{\rm th}\dot T=P_{\rm heat}(t)-(T-T_a)/R_{\rm th}.$$

Integrate:

$$E_{\rm heat}=C_{\rm th}(T(t)-T(0))+\frac1{R_{\rm th}}\int_0^t(T(s)-T_a)ds.$$

The first term stores thermal energy; the second transfers it to ambient. The model assumes calibrated constant parameters and a single thermal node. CPU temperature may lag power and does not measure RAM, GPU, fans, PSU losses, or other system components. Electrical energy need not equal a particular component's dissipated heat over the measurement interval.

For constant P and T(0)=T_a, T(t)=T_a+PR_th(1-exp(-t/(R_th C_th))). At T_a=25°C, R_th=.5 K/W, C_th=20 J/K, 100 W for 10 s and 10 W for 100 s each consume 1000 J in the model, but reach 56.606°C and 29.9998°C respectively. Conversely, 100 W reaches 50°C in 10 ln 2 seconds (693.147 J); 60 W reaches it in 10 ln 6 seconds (1075.056 J). Equal peak temperature or energy does not uniquely identify the other. The attached script recomputes these analytic examples.

Landauer's principle [11] gives k_B T ln 2 per bit of unknown information erased in an ideal isothermal, logically irreversible setting. For the one-step Collatz projection's limiting uncertainty, an ideal conditional-erasure model gives (k_B T ln 2)/3≈9.57e-22 J at 300 K. This does not represent the measured energy of computing Collatz or an unavoidable cryptographic attack cost; reversible computation and retained side information change the accounting.

### 7.1 Energy measurement and policy

Propose distinct E_enc, E_dec(auth), E_attack(q). Define an adversary class A with allowed hardware, temperature, access, parallelism, memory, and success condition, then

$$E_{\rm attack}^*(q)=\inf_{A:\Pr[\mathrm{success}]\ge q}\mathbb E[E(A)].$$

Define an asymmetry ratio E_attack*(q)/E_dec(auth) where denominator is positive. For a uniform n-bit secret and constant cost e per distinct exhaustive guess, the expected cost of search until success is e(2^n+1)/2; this is an attack estimate, not a lower bound against all adversaries. Path count does not increase entropy beyond the generating secret. P versus NP remains open [12]; P!=NP by itself does not establish average-case cryptographic hardness.

A policy can choose target budgets B_enc and B_dec(t,context). Calibration, resource-hard computations, or trusted instrumentation could aim at a tolerance around a target, not a universal exact joule cost. A hardware-enforced key-release protocol would require trusted sensors, attestation, anti-replay, key isolation and safe temperature limits. An adversary with ciphertext may bypass an untrusted software policy. Artificially burning energy or heating the computer is not a security proof. Never disable cooling or thermal protection.

Suggested independent experiment: use package energy counters, GPU power, ambient sensor, fan RPM, and calibrated wall meter; compare AES-GCM, XTS-AES, ChaCha20-Poly1305, Argon2id and experimental transforms. Report baseline-adjusted and total joules, memory traffic, time, confidence intervals, and error relative to wall energy. Compare across CPUs/GPUs and workload durations. No real hardware energy measurements were performed here.

## 8. Event Chain Key Derivation (ECKD)

The proposed credential is an exact ordered sequence of privately written life-event descriptions. Use length-prefixed, versioned byte encoding, public random salt, and domain-separated hashing or an approved memory-hard KDF [6]. Distinguish event probability in the world from the probability an attacker guesses the wording.

$$\Pr(e_1,\ldots,e_n\mid A)=\prod_i\Pr(e_i\mid e_{<i},A).$$

Correlated memories, public information and language-model guesses can reduce effective entropy; a long narrative is not equivalent to random bits. The exact input policy also risks irrecoverable typos or memory drift. Use random data-encryption keys and a standard authenticated encryption baseline; consider a random secret or hardware-backed factor plus offline recovery. Do not store personal event text or independent per-event verifiers. Recovery paths that wrap the same data key independently behave as alternatives: the weakest offline route dominates unless a separate trusted policy enforces stronger conditions. No actual autobiographical secrets are part of this study.

To explore convergence, each authorized event route could recover the same independently random data key using separate authenticated key wrappers, or a threshold policy could require multiple branches. This is a practical architectural baseline, not a new primitive. For a research-only field transformation, protect route history and metadata using established AEAD and never claim the experimental field replaces it.

## 9. Threat model and falsifiable tests

Target adversaries include offline ciphertext attackers, chosen-input distinguishers, compromised measurement devices and observers of timing/power/temperature traces. Thermal leakage may reveal event-dependent branches; PLATYPUS demonstrated power side channels in real processors [13]. A proposed leakage metric is I(K;Y), mutual information between key and observable trace. Measure it or bound distinguishability using preregistered tests; avoid conflating low observed leakage with proof. Public parameters may be adaptive, but secret-dependent cost changes can leak information.

A viable candidate must meet correctness on its declared domain, authenticated integrity, nonce handling, key separation, bounded storage, resistance to known cryptanalysis, and independently assessed energy cost under a concrete attacker model. A statistical randomness test or a large number of reversible checks is not a security proof. The hypothetical exact-energy target is not claimed achievable in arbitrary hardware.

## 10. Reproducibility and formal methods

Run the companion experiment with Python 3 (standard library only). The table in section 3 and gauge results reproduce the earlier PFC-002 experiment. The total is 282,624 finite checks, not 282,624 attacks. Lean candidate theorems formalize the arithmetic lift and cost identity; TLA+ specifies a bounded Collatz transition system and authorized-energy policy safety conditions. These files are written for independent verification; Lean and TLC were not available in the authoring runtime and the formal files have not been executed. The Python checks are separate from machine-checked proofs. See the formalization notes.

Next research gates: construct a genuinely invertible fixed-domain driven field; test full state restoration and path-history collisions; compare equilibrium and driven kernels; evaluate a standard authenticated-encryption control; explore independent event routes and exact credential entropy; measure energy and leakage on real hardware; investigate bandwidth-hard lower bounds; invite external cryptanalysis. Keep the physical Yang–Mills/gravity hypotheses and simulated PFC analogues distinct. No claim of breaking or improving AES is made.

## References

1. NIST FIPS 197, Advanced Encryption Standard; NIST SP 800-38E, XTS-AES. https://csrc.nist.gov/pubs/fips/197/final ; https://csrc.nist.gov/pubs/sp/800/38/e/final
2. S. Goldwasser and S. Micali, Probabilistic Encryption (1984). https://doi.org/10.1016/0022-0000(84)90070-9
3. C. H. Bennett, Logical Reversibility of Computation (1973). https://doi.org/10.1147/rd.176.0525
4. M. Luby and C. Rackoff, How to Construct Pseudorandom Permutations from Pseudorandom Functions (1988). https://doi.org/10.1137/0217022
5. Bandwidth Hard Functions for ASIC Resistance (2017). https://eprint.iacr.org/2017/225
6. RFC 9106, Argon2 Memory-Hard Function. https://www.rfc-editor.org/rfc/rfc9106.html
7. U. Seifert, Stochastic thermodynamics, fluctuation theorems and molecular machines (2012). https://arxiv.org/abs/1205.4176
8. Oblivion1276, Deterministic Symbolic Structure in Collatz Iteration (2026). ../collatz-emergent-dynamics/paper/collatz_emergent_dynamics.md
9. Oblivion1276, Exploratory SU(2) Yang–Mills Spectroscopy and Temporal-Sector Coupling (2026). ../yang-mills-temporal-sectors/paper.md
10. HotSpot processor thermal modeling project. https://www.cs.virginia.edu/~skadron/lava/HotSpot/index.htm
11. R. Landauer, Irreversibility and Heat Generation in the Computing Process (1961). https://doi.org/10.1147/rd.53.0183 ; A. Bérut et al., experimental verification (2012), https://doi.org/10.1038/nature10872
12. Clay Mathematics Institute, P vs NP. https://www.claymath.org/millennium/p-vs-np/
13. PLATYPUS: Software-based Power Side-Channel Attacks on x86. https://platypusattack.com/
14. Pseudorandom Permutations from Random Reversible Circuits (2024). https://arxiv.org/abs/2404.14648

**Research status:** Exploratory; exact elementary mathematical properties and finite numerical evidence are distinguished from conjectures. All claimed physical energy and cryptographic security guarantees remain unproven. Research direction by Oblivion1276, with AI-assisted analysis, code and manuscript preparation. Independent replication, mathematical review and cryptanalysis are encouraged.