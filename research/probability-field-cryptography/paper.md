# Probability Field Cryptography (PFC): Reversible Convergence, Gauge-Field Event Dynamics, and Configurable Thermodynamic Costs

**PFC-001/002/003/004/005/SPF working preprint — version 0.7, December 9, 2026**  
Research direction and original questions: **Oblivion1276**. Mathematical formulation, numerical verification, and writing: AI-assisted (OpenAI GPT). Not peer reviewed; not a deployable cipher.

## Abstract

We propose Probability Field Cryptography (PFC), a research framework in which ordered secret events, probability distributions over transformations, convergent paths, non-Abelian gauge transport, and gravitational-inspired potentials interact with explicit computational-energy policies. Our first exact experiments use an accelerated Collatz map lifted into a history register: all 20,480 round trips over 4,096 inputs and five depths are recovered, while the visible projection contracts to 337 distinct states after 32 steps. For uniform consecutive inputs, a single step loses asymptotically one-third of a bit in its visible projection. A finite quaternion-group model distinguishes two convergent paths through relative holonomy; all 262,144 local gauge assignments preserve the loop trace. A conservative potential model gives directional cost asymmetry but constrains the difference to endpoint potentials. We formulate a driven extension, a thermal energy-estimation model, and an adversarial energy-to-success metric. Exact joule enforcement, cryptographic hardness, physical gravitation, continuum Yang–Mills and secure autobiographical credentials remain open research questions. Python experiments and candidate Lean/TLA+ models accompany the paper. Version 0.2 adds fixed-domain temporal reversibility (5,120 round trips), nonconservative circulation, first-law and driven-cycle controls, and simulations of Grover search and Shor order-finding distributions; none proves post-quantum security. Version 0.3 introduces True Name as a protected identity and authorized-evolution research architecture, including a finite recovery control and neural integrity monitoring proposal; no trained-model defense is established. Version 0.4 adds gauge-coupled reversible shears, a simulated unitary permutation, negative structural controls and three True Name numerical experiments, accompanied by a standalone research application. Version 0.5 adds scoped identity conflict controls, a public-clock inverse schedule, and measured activations from a small CPU-trained network; no trained-model security defense or cryptographic hardness is established. Version 0.6 clarifies singular canonical identity and contextual suits and reports a five-seed CPU continual-learning comparison, including negative EWC results.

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

## 11. PFC-003: Driven temporal fields and nonconservative costs (December 3, 2026)

This extension investigates a fixed-size reversible state, path-dependent directed costs, an explicit first-law toy model, and classical simulations of Shor/Grover controls. The experiments are independent controls, not a single implemented quantum-resistant cipher. The original Collatz and Q8 findings remain unchanged.

### 11.1 Fixed-domain temporal evolution

Let x,h belong to Z/MZ, t belong to Z/TZ, and let K be a fixed key. Use two coupled modular shears and advance the clock:

$h'=h+f_K(x,t)\pmod M,\quad x'=x+g_K(h',t)\pmod M,\quad t'=t+1\pmod T.$

The inverse first restores t=(t'-1) mod T, then x=x'-g_K(h',t) mod M, then h=h'-f_K(x,t) mod M. Substitution proves both compositions are identities on the declared domain; f and g need not be invertible. Any fixed number of iterations is therefore a permutation of the complete state. This is an elementary reversible coupling, not a new primitive. If the clock or field is discarded, reversibility of the projection is not implied.

In the numerical control, M=16, T=4, f=x²+(t+1)x+K mod M and g=h²+3h+t+floor(K/16) mod M. Exhaust all 1,024 states for each K in {0,1,37,173,255}, run seven rounds then reverse seven rounds. All 5,120 checks recover the initial state exactly; each key has 1,024 distinct complete outputs. The visible x coordinate has 16 values, each with 64 preimages across the full domain. This multiplicity follows from the permutation and projection sizes, not evidence of cryptographic hiding. Unlike the earlier Collatz lift the register is bounded; it does not encode arbitrary path histories without loss.

The eventual gauge-coupled version could derive f or g from exact encodings of conjugation-invariant loop observables (e.g. the Q8 trace score) and earlier recoverable state variables. If each shear depends only on variables that remain unchanged during that shear, inversion remains valid. A key-dependent probability sampler could similarly be a deterministic, exactly specified function of the unchanged variables, key, nonce and phase. Independently sampled or overwritten field values require a reversible extension or protected record. These gauge/probability/temporal couplings are proposed, not implemented in this control. Neither the continuum Yang–Mills theory nor physical gravity is established by modular arithmetic.

### 11.2 Nonconservative directed cost

Let directed transition costs w_t(x,y) be nonnegative modeled resource scores, independent of the mathematical inverse operation. A candidate decomposition is

$w_t(x,y)=b_t(x,y)+\max(0,V_t(y)-V_t(x))+d_t(x,y),$

with nonnegative baseline b and extra directed cost d. Define a_xy=w(x,y)-w(y,x). On a static graph, if a_xy=V(y)-V(x), every cycle sum of a is zero by telescoping. Conversely, on a connected graph with both directions allowed, zero circulation on all cycles implies a scalar representation: integrate a from a chosen reference node, with path independence guaranteed by the cycle condition. Nonzero circulation is therefore an obstruction to the static conservative model.

For a diamond graph S->A->D and S->B->D, assign edge costs (forward, reverse):

| Edge | Forward | Reverse |
|---|---:|---:|
| S-A | 1 | 5 |
| A-D | 2 | 6 |
| S-B | 3 | 2 |
| B-D | 4 | 3 |

Path A has (3,11) and path B (7,5); circulation along S-A-D-B-S is (3-11)-(7-5)=-10. If encryption is defined as the reverse direction, A is encryption-intensive (11 vs 3), whereas B is decryption-intensive (5 vs 7). Both are abstract scores. A graph traversal constraint does not bind an arbitrary attacker: the attacker may compute the same output without traversing any edge.

### 11.3 Driven field and first law

Separate mathematical cost scores from physical thermodynamic accounting. With heat Q and work W positive into the system, Delta U=W+Q. Consider two jumps at fixed potential with one external protocol switch while at an intermediate node. Let V0(S,A,B,D)=(0,1,2,0) and V1=(0,4,-1,0). Jump S->p at V0, switch V0->V1 at p, then jump p->D at V1. Assign Q=V0(p)-V0(S)+V1(D)-V1(p) to the jumps and W=V1(p)-V0(p) to the switch. Algebraically Q+W=V1(D)-V0(S). Path A gives W=3,Q=-3; path B gives W=-3,Q=3. Equal endpoints allow different exchange of work and heat without violating energy conservation. This is a dimensionless first-law example, not a physical heat experiment. It is not the preceding cost graph.

For a continuous-time Markov model with symmetric attempt frequency nu_xy=nu_yx>0, thermal energy theta>0 and antisymmetric driving A_xy=-A_yx, use

$k_{xy}=\nu_{xy}\exp[(A_{xy}-(V_y-V_x))/(2\theta)].$

Then log(k_xy/k_yx)=(A_xy-(V_y-V_x))/theta. Interpreting A_xy as external work per jump and heat to the bath as A_xy-(V_y-V_x) gives a local-detailed-balance ratio at a single temperature [15]. On a three-state cycle with flat potential, theta=1, nu=1, clockwise A=1 and counterclockwise A=-1, the stationary distribution is uniform. The net current per oriented edge J=(exp(1/2)-exp(-1/2))/3=0.347396870 and the stationary entropy production rate in dimensionless entropy units is 3J log(k+/k-)=1.042190611. Uniform probabilities therefore do not imply equilibrium or absence of dissipation. A physical model would need a justified reservoir, drive, units and rates. The Markov dynamics alone are not a reversible cipher; the reversible complete-state model above is a separate control.

A dynamic decryption policy may choose a work target based on public versioned context or an authenticated trusted policy. It must define who sets the policy, when budgets are frozen, how rollback/replay is prevented, and what protects the key-release boundary. The minimum cost across independently available offline recovery paths remains an upper bound on attack cost. Changing a software-defined score or applying extra unrelated computation does not make cryptographic inversion hard. Calibration of temperature/power traces is still required for energy measurements.

## 12. Post-quantum PFC: adversary models and controls

### 12.1 Shor and algebraic structure

Shor's algorithm solves integer factorization and discrete logarithms in polynomial quantum time under the standard circuit model [16]. It targets specific hidden algebraic structure; not every deterministic or periodic process is an instance of the efficient hidden-period problem. RSA and conventional elliptic-curve public-key primitives are affected; a sufficiently capable fault-tolerant quantum computer is required. The existence of a four-phase clock or Collatz parity structure is not itself evidence for or against a Shor attack.

Our control simulates the finite Fourier measurement distribution of modular exponentiation x -> 2^x mod 15 on x=0,...,63, tracing out the output register. For Q=64 and groups G_v={x:2^x mod 15=v},

$p(y)=Q^{-2}\sum_v\left|\sum_{x\in G_v}e^{2\pi ixy/Q}\right|^2.$

The only nonzero numerical peaks are y=0,16,32,48, each probability 1/4. An informative sample such as y=16 gives y/Q=1/4, suggesting order r=4, verified by modular powers. Since 2^(r/2)=4, gcd(4-1,15)=3 and gcd(4+1,15)=5. Some samples are uninformative or require retries. This is a classical Fourier-distribution simulation of a small known example, not an implementation on a quantum computer or a scalable factoring benchmark.

For PFC the next structural cryptanalysis should investigate whether public observations reveal periods, hidden shifts, low-degree polynomials, conjugacies, group symmetries or other efficiently exploitable relations. The tiny Q8 group and modular-shear control cannot be used as cryptographic keys.

### 12.2 Grover and probability trajectories

Grover's search [17] rotates a quantum state toward marked candidates. For N candidate keys and m marked keys, let sin²(theta)=m/N. After j ideal Grover iterations, the marked probability is

$P_j=\sin^2((2j+1)\theta).$

The generalized amplitude-amplification result applies to a coherent preparation A with initial success probability a and access to A and its inverse, with order 1/sqrt(a) uses [18]. Thus a biased probability field can favor either an authorized route or an adversary's candidate search. Probability distributions are not amplitudes; phases and coherent operations matter. No property of a probability field alone establishes quantum resistance.

Our toy control uses the seven-round temporal permutation, key space 0..255, target key 173, and three public input/output examples with inputs (0,0,0), (1,2,1), (8,13,2). Exhaustive enumeration finds one matching key. A direct state-vector simulation flips the sign of the marked amplitude and reflects amplitudes about their mean. It checks normalization and the analytic probability at each iteration.

| Grover iterations | Marked probability |
|---:|---:|
| 0 | 0.003906250 |
| 1 | 0.034790993 |
| 4 | 0.284742802 |
| 8 | 0.763722144 |
| 12 | 0.999947042 |

This is a useful negative control: exact reversibility and a dynamically evolving field did not obstruct generic quantum search. The simulator precomputes the marked set using classical enumeration; it models an ideal oracle, not its synthesis cost. A real coherent key-verification oracle would have to compute the trial transformation, compare against an independently recognizable target, mark success and uncompute scratch state. Estimate circuit width, depth, non-Clifford gates, error correction and energy for all those steps. Do not equate a query with a CPU operation.

For uniform n-bit keys and a unique verifiable candidate, ideal Grover query scaling is O(2^(n/2)); expected sequential classical exhaustive search is (2^n+1)/2 trials. Neither expression is a proven physical joule lower bound. An autobiographical secret is not necessarily uniform; candidate ordering and correlations matter. Multiple accepted keys or alternative recovery routes can increase marked probability. Longer path counts do not increase the original secret entropy.

### 12.3 Quantum extension of the field

A permutation of a finite complete state set defines a unitary matrix by U_K|s>=|F_K(s)>; its inverse is its adjoint. A time-dependent sequence of such operators is unitary and reverses in opposite order. More generally, a candidate finite Hermitian Hamiltonian H(t) defines time-ordered evolution U(t)=T exp[-i integral H(s)ds/hbar]; a reverse operation requires the inverse ordered protocol. Classical stochastic transitions generally do not define unitary maps without extra registers. One can embed a random seed and keep a coherent history, but discarding that history or measuring mid-computation changes the model.

Possible future Hamiltonian terms include gauge-invariant holonomy, a bounded gravity-inspired diagonal potential, temporal couplings and event-dependent interactions. Their units, Hermiticity, boundary conditions and symmetries must be stated. This is a proposal for mathematical quantum simulation, not quantum gravity, a solution of Yang–Mills, or an encryption hardness assumption. Unitary reversibility is also what makes a coherent search oracle possible.

### 12.4 Resource accounting and baseline architecture

Define the adversary class to include classical, quantum and hybrid algorithms. For fixed success q, report infimum expected energy separately within each class and take the minimum over their union. Quantum whole-system energy includes cryogenics where applicable, control electronics, classical preprocessing and error-correction processing, memory and communication, not just logical gates. Resource estimation must account for architectural tradeoffs [19]. Energy per ideal Grover query times the query count is a scenario estimate, not a hardware-independent lower bound. Physical data are still absent.

Use a conservative baseline: standardized ML-KEM (FIPS 203) for post-quantum key establishment when public-key exchange is needed, authenticated protocol integration and standard key derivation, AES-256-GCM or another reviewed AEAD for data protection, with unique nonces as required [20,21]. ML-DSA and SLH-DSA are signatures, not encryption. NIST selected HQC as an additional code-based KEM in March 2025; selection is distinct from a final standard [22]. A local password-protected store need not use a KEM at all. PFC may be an experimental inner transform under a separate domain-separated key; never claim the experimental layer adds proven strength or substitute it for reviewed primitives. A hybrid composition requires a justified combiner and authenticated negotiation. Maintain versioned algorithm identifiers and crypto agility. We do not rely on unverified news of encryption being broken.

## 13. Reproducibility, formalization and next research gates

Run python3 temporal_experiment.py in this directory; pfc003-results.txt records the December 3 execution. This uses only the Python standard library. The 5,120 finite round trips, two directed cost paths, first-law checks, cycle-rate calculation and two quantum controls were executed locally in the authoring environment. No real quantum or physical energy measurement was performed. Floating-point Fourier/amplitude values are checked to tolerance. See formal/TemporalField.lean for candidate inverse, circulation and first-law algebra and formal/TemporalField.tla with its cfg for bounded transition/inverse checks. Lean and TLC remain unavailable here; the formal files are unexecuted candidates, not machine-certified theorems. The pen-and-paper inverse argument is separate.

Priority gates: (1) integrate exact probability selection and gauge-invariant holonomy into the reversible shears; (2) specify keyed domain, nonce, field update and complete inverse with protected metadata; (3) analyze structural distinguishers and differential/linear behavior, then construct coherent oracle resource estimates; (4) compare classical and quantum memory-hard/bandwidth-hard assumptions with reviewed primitives, including reversible memory tradeoffs; (5) design calibrated thermal and wall-power experiments across hardware with leakage controls; (6) model authenticated policy epochs and alternative key-release paths, including rollback and bypass; (7) independently run Lean/TLC and publish counterexamples and negative results. The goal is falsifiable evidence, not security by complexity.

### PFC-003 references

15. U. Seifert, Stochastic thermodynamics, fluctuation theorems and molecular machines, Rep. Prog. Phys. 75 (2012), 126001. https://arxiv.org/abs/1205.4176
16. P. W. Shor, Polynomial-Time Algorithms for Prime Factorization and Discrete Logarithms on a Quantum Computer. https://arxiv.org/abs/quant-ph/9508027
17. L. K. Grover, A fast quantum mechanical algorithm for database search (1996). https://arxiv.org/abs/quant-ph/9605043
18. G. Brassard, P. Høyer, M. Mosca and A. Tapp, Quantum Amplitude Amplification and Estimation. https://arxiv.org/abs/quant-ph/0005055
19. Optimizing Resource Efficiencies for Scalable Full-Stack Quantum Computers, PRX Quantum 4, 040319 (2023). https://doi.org/10.1103/PRXQuantum.4.040319
20. NIST, Post-Quantum Cryptography and FAQ. https://csrc.nist.gov/projects/post-quantum-cryptography ; https://csrc.nist.gov/projects/post-quantum-cryptography/faqs
21. NIST FIPS 203 (ML-KEM). https://csrc.nist.gov/pubs/fips/203/final ; RFC 9958, Post-Quantum Cryptography for Engineers. https://www.rfc-editor.org/rfc/rfc9958.html
22. NIST, HQC selection (March 11, 2025). https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption


## References (PFC-001/002)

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

## 14. PFC-004B: True Name — Neural Identity, Authorized Evolution and Recovery (December 6, 2026)

**Status:** design hypothesis and finite integer-vector control, not a trained neural defense or a cryptographic proof. Inspired by the identity-anchor concept in *Shadow Slave*, proposed by Oblivion1276. PFC-004A (quantum gauge-coupled reversible fields and structural cryptanalysis) remains open; 004C covers physical telemetry and 004D post-quantum authentication. All earlier results and limitations remain unchanged.

### 14.1 Identity as a protected reference and lineage

Distinguish stable model instance identity, approved version, learned persona/memory and runtime state. Ordinary inference does not generally modify weights. A model's changing activations and context are not evidence of parameter tampering. Let theta_0 be an authenticated checkpoint and theta_v the latest independently approved checkpoint reconstructed by applying authorized, versioned transformations T_1,...,T_v. Transformations may include training, pruning and quantization; they need not be invertible. Use exact approved artifacts or retained checkpoints, not hypothetical inversion of training. Preserve owner-approved memories/adapters separately and verify their lineage. A candidate theta' differing from theta_v warrants quarantine or verification against an approved update, not automatically a malicious verdict. Without a trusted reference or authorization record, intent is not identifiable from parameter differences alone.

Three complementary designs: (I) an internal frozen or separately trained identity feature/module, experimentally reinforcing behavior; (II) an isolated neural auditor with activation probes and limited read-only access; (III) independent deterministic policy enforcement with hardware-backed verification, attestation, protected checkpoint storage and recovery. The internal anchor must never be the sole security boundary: with fixed a=1 and mutable b, output y=a+b changes from +1 to -1 when b changes from 0 to -2. Freezing a does not constrain b or the output. Similarly a signed identity.md is a policy/context input, not a guarantee of compliance. A hardware root protects a small trusted computing base, not arbitrary cognition; protect the complete execution path and anticipate physical, firmware and privileged-host threats.

Let a signed manifest bind instance ID, version, previous manifest digest, checkpoint/tensor digests, architecture, tokenizer, adapters, runtime and policy identifiers. Require authorized signatures and monotonic version/epoch controls; enforce approval outside the model, including tool permissions and network egress. Use standard cryptographic hashes and ML-DSA / SLH-DSA (FIPS 204/205), with reviewed implementation and explicit trust/key rotation/revocation. An offline trusted recovery key, reproducible artifacts and append-only independently witnessed records reduce rollback risk. A compromised signer, verifier, or approved upstream checkpoint remains a risk. Use TPM/secure element initially; investigate OpenTitan or FPGA prototyping only after specifying the trusted interface. Do not put all weights on a chip or expose signing keys to a model. PFC remains experimental and does not replace reviewed cryptography.

### 14.2 Attraction, probability fields and recovery

In a simplified Euclidean state representation, define error e_t=z_t-z_ref and a restoring map e_(t+1)=(1-alpha)e_t, with 0<alpha<2. Then ||e_t||=|1-alpha|^t||e_0||, so the error contracts in this toy system. A potential V(e)=||e||^2/2 and gradient step provide an analogy with the earlier gravity-inspired field. With a bounded disturbance ||d_t||<=epsilon, e_(t+1)=(1-alpha)e_t+d_t gives limsup ||e_t||<=epsilon/(1-|1-alpha|). Neither result establishes that transformer activations encode identity in a single identifiable coordinate or that real model dynamics contract. Attractor networks, continual-learning regularization and runtime assurance provide separate research baselines. Restoring arbitrary activation vectors can suppress valid context or knowledge. Prefer a constrained behavioral region rather than one fixed state, and test against normal role changes and approved learning. Feature similarity may inform a probabilistic risk estimate but must not grant authorization.

For PFC, preserve event history and distinguish an evolving approved state from an unauthorized perturbation. Unlike the reversible cipher domain, recovery may be a many-to-one projection; retain forensic evidence separately before repair. Gauge/coordinate symmetries and functionally equivalent reparameterizations complicate semantic comparisons; exact same-format artifact verification is distinct from functional equivalence. Model a probability distribution over hypotheses (approved evolution, corruption, benign numerical variance, unknown) conditioned on independently observed evidence, calibrate on held-out examples and abstain when uncertain. A field score is not a cryptographic secret or hardness proof.

### 14.3 Detection, triage and recovery evidence

- Weight comparison / Lazarus: compare exact approved tensors to candidate tensors; localize discrepancies before inference. Useful with an authentic reference; cannot establish safety of an already compromised baseline. One-neuron, handcrafted and subnet-replacement research motivate this layer; training-based NeuBA and sleeper-agent studies motivate independent behavioral evaluation.
- Neural Cleanse and Fine-Pruning: classifier-oriented backdoor detection/mitigation and an experimental comparison, not universal language-model repair.
- ROME: controlled factual association editing is evidence that localized parameter changes can have semantic effects; it is not proof that persona is localized or arbitrary edits can be inverted.
- Anthropic activation probes: promising state classification in controlled sleeper models; evaluate transfer, calibration and false positives.
- SpecGuard: inference-time signal where speculative decoding is already in use; benchmark coverage and latency on compatible runtimes rather than assuming universal zero overhead.
- Monosemanticity and circuit tracing: sparse autoencoders and causal analyses provide candidate feature/edge evidence; no literal thought reconstruction.
- Physical monitoring: FPGA side-channel research shows some models can leak information through power. PFC TEM and I(S;Y) are relevant; GPU/CPU power, temperature and timing are confounded by workload, hardware and scheduling. Do not infer a neuron from a power spike or assume all faults have measurable energy effects. Use calibrated measurements and report confidence intervals, sensitivity and negative results.

NIMS should separate artifact scanning, provenance, weight comparison, activation/feature analysis, behavior, physical monitoring, and runtime enforcement. Keep them independent of the monitored model. Use ModelAudit/ModelScan for serialization risks, Microsoft LLM Backdoor Scanner/Garak for compatible behavioral evaluation, TransformerLens/NNsight/SAELens/CircuitsVis/Neuronpedia as research adapters, and Wireshark/Suricata or host auditing for network/process observations. Kali can host isolated analysis tooling; no claim these are all packaged in Kali or work on all model formats. A suspect model is never allowed to autonomously rewrite itself. Preserve evidence; block tools/network; load independently verified checkpoint in isolation; test; require approval before reactivation. Selective exact restoration is only justified with an authenticated target and compatible artifacts. If unavailable, quarantine rather than guess; functional mitigation is experimental.

### 14.4 Finite recovery control

A deterministic benign integer-vector experiment (64 components, 256 trials, eight approved coordinate changes, three additional nonzero fault changes; seeded noncryptographic generator) compares candidate with the latest approved vector. Results from execution of the equivalent JavaScript logic: exact fault localization 256/256, exact restoration 256/256, clean approved state accepted 256/256, stale original restoration loses approved changes 256/256, single-coordinate integrity check misses 239/256, faults overlap an approved coordinate in 83/256. The 64-component example is deliberately idealized: trusted reference is supplied, faults are exact and nonzero, no model inference or security adversary is simulated. Exact recovery follows by construction; the result is a regression control for versioned recovery, not evidence of neural backdoor detection rates. The contraction example reduces error 10 to 0.3125 in five steps at alpha=0.5. Companion: [true_name_experiment.mjs](true_name_experiment.mjs), run with Node.js. No cryptographic verification or physical chip was tested.

### 14.5 Yggdrasil Neural Nexus application

Repository inspection identified src/brain-anatomy.js (traceMessage uses keyword scoring and synthetic timing), src/brain-editor.js, src/brain-point-clouds.js (Three.js grouped rendering), src/intelligence-crafter.js and the Neural Nexus Schema proposal in the Yggdrasil Vault. Preserve the existing visual templates, region assignments and character-owned checkpoint lineages. Add a versioned read-only telemetry graph with stable IDs, model instance/version, layer/tensor/feature references, measured values, sample timestamps, evidence source and confidence. Expose one graph through interchangeable 3D anatomical/synthetic, computational-layer, circuit, heatmap and table views. Distinguish measured runtime traces from simulated routing previews, statistical association and causal evidence. Security sectors are logical responsibilities, not claims of anatomically localized model functions. GUARDIAN coordinates, independent deterministic policy enforces, and all visual components remain read-only by default. Preserve approval and authorization boundaries in JS and Godot validators; no production code change or deployment is implied.

### 14.6 Next gates

1. Implement authenticated manifests and a protected version/rollback test harness; exercise missing references, authorized changes, corrupt records, replay and interrupted recovery.
2. Benchmark exact weight audits, model artifact scans, activation probes, speculative-decoding detection, sparse features and benign controlled fault fixtures on small authorized local models; hold out architectures and ordinary changes. Report sensitivity, false positives, false negatives, localization, latency and compute overhead.
3. Compare prompt-only identity, frozen feature anchor, independent auditor, and external enforcement, with ablations. Measure preservation of approved skills and memory separately from identity behavior. Evaluate policy violations and availability; do not infer consciousness or safety from self-report.
4. Develop telemetry adapters and 3D/2D rendering from the same graph, with explicit source labels and aggregation for large models.
5. Measure physical telemetry with calibrated hardware and matched workloads; estimate leakage, not just anomaly scores. Keep physical, modeled and optimization energies distinct.
6. Continue PFC-004A structural cryptanalysis and quantum resource accounting, and 004D standard post-quantum signature verification. No claim of post-quantum neural security or PFC production readiness.

### PFC-004B references

- Microsoft, Lazarus and weight auditing: https://www.microsoft.com/en-us/research/blog/lazare-veni-foras-reprogramming-dormant-neurons-to-backdoor-ai-agents/
- Wang et al., Neural Cleanse (2019): https://doi.org/10.1109/SP.2019.00031
- Liu et al., Fine-Pruning (2018): https://arxiv.org/abs/1805.12185
- Meng et al., ROME (2022): https://rome.baulab.info/
- Anthropic, Sleeper Agents and probes: https://www.anthropic.com/research/sleeper-agents-training-deceptive-llms-that-persist-through-safety-training ; https://www.anthropic.com/research/probes-catch-sleeper-agents
- Anthropic, Towards Monosemanticity (2023): https://transformer-circuits.pub/2023/monosemantic-features/
- Microsoft, backdoor detection at scale and SpecGuard: https://www.microsoft.com/en-us/security/blog/2026/02/04/detecting-backdoored-language-models-at-scale/ ; https://arxiv.org/abs/2609.11799
- Hopfield (1982): https://doi.org/10.1073/pnas.79.8.2554
- Kirkpatrick et al., Elastic Weight Consolidation (2017): https://doi.org/10.1073/PNAS.1611835114
- NASA, Runtime Assurance: https://ntrs.nasa.gov/citations/20230017350
- NIST SP 800-193: https://csrc.nist.gov/pubs/sp/800/193/final
- OpenTitan: https://opentitan.org/book/doc/security/specs/secure_boot/index.html
- OpenSSF Model Signing: https://openssf.org/projects/model-signing/
- FIPS 204 and 205: https://csrc.nist.gov/pubs/fips/204/final ; https://csrc.nist.gov/pubs/fips/205/final
- Neural Trojan side channels (2025): https://doi.org/10.3390/cryptography9010005
- Yggdrasil source: https://github.com/Oblivion1276/yggdrasil


## 15. PFC-004A and True Name research controls (version 0.4, December 6, 2026)

This section reports executed finite controls, not a production cipher or a validated neural security system. The companion [Research Lab](research_lab/index.html) is an offline browser application; [experiments.js](research_lab/experiments.js) contains the numerical routines and [results.json](research_lab/results.json) records their execution.

### 15.1 Gauge-coupled temporal shears

Retain the fixed state space (x,h,t) in Z16 × Z16 × Z4. Use two paths with products i*v and v*i in Q8, where v=i or j depending on (u+t) mod 2. Define q=1-ReTr(W)/2 for the relative loop, giving q=0 or 2. The selector is B(u,t,k)=1 if ((u²+13t+17k+7uk) mod 256)<128+32q, otherwise 0. This integer threshold is a deterministic toy selector, not a cryptographic PRF or independently uniform random draw. Under a uniform independent ticket, the nominal acceptance probabilities would be 1/2 and 3/4; this experiment does not assume that the actual ticket distribution is uniform.

Define F(x,t,k)=x²+(t+1)x+k+3B(x,t,k) and G(h,t,k)=h²+3h+t+floor(k/16)+5B(h,t,k), reduced mod 16. The update is h'=h+F(x,t,k), x'=x+G(h',t,k), t'=t+1 (mod corresponding domain). Invert by first recovering t=t'-1, then x=x'-G(h',t,k), then h=h'-F(x,t,k). This exact triangular construction requires neither selector invertibility nor an externally stored sampled history. The loop trace is invariant under local gauge changes, since each path product transforms with the same endpoint factors and their relative loop transforms by conjugation.

Results: 8,192 local gauge checks over two configurations and all 8^4 assignments; 5,120 seven-step round trips across five keys and 1,024 states per key, with full permutation coverage and no failure. These are small finite controls.

### 15.2 Quantum extension and negative structural controls

For any finite permutation P, U|s>=|P(s)> defines a unitary permutation operator, with inverse U†. The 1,024-component real normalized amplitude vector used here was permuted and recovered exactly (maximum amplitude error 0; norm-squared error 2.22e-16). This is a classical array simulation of a basis permutation, not a quantum circuit implementation, a quantum hardware experiment or evidence of post-quantum hardness.

The time register obeys t_out=t_in+7 mod 4 for every one of 5,120 checked states. Thus a trivial public invariant survives gauge coupling; the complete transform should not be treated as a pseudorandom permutation. For key 173, t=0 and input difference (+1,0) modulo 16, the output difference histogram has 163 distinct pairs in 256 observations, with maximum count 5 (1.953125%). This is one finite differential diagnostic, not an attack bound or comprehensive linear/differential analysis. Next: separate public clock from secret state, specify exact keyed probability selection and nonce domains, compare to random-permutation controls, test other differentials and linear correlations, estimate reversible circuit resources including selector computation and uncomputation, and retain negative results. Keep the approved AEAD and post-quantum signature baseline. No new encryption primitive is endorsed.

### 15.3 TN-003: frozen anchor

A two-output linear toy learner uses identity output a+b*x and skill output c*x, with x in {-1,+1}. Starting a=1,b=c=0, perform 100 epochs of sequential squared-error gradient updates toward identity target -1 and skill target 2*x, using half-squared loss step sizes .05 and .1. Compare mutable a and frozen a. The mutable coefficient ends at -0.9999468772 and fails both positive-identity tests. Frozen a stays 1, b=-0.0512802537 and both tests pass. Both skill coefficients converge to 1.9999999986. The separate skill channel is deliberately independent, so preservation is expected. A fixed anchor 1 plus other contribution -2 yields output -1, a counterexample to universal protection. This is a linear control inspired by continual learning, not an implementation of EWC or a pretrained LLM experiment.

### 15.4 TN-004: reference auditor

256 trials each use 32 integer coordinates, an approved change and one additional benign fault. A deterministic comparator accepts a matching reference, quarantines a mismatch and abstains when the reference is absent. Original and approved clean states accepted 256/256 each, detected faults 256/256, exact recovery 256/256, missing-reference abstentions 256/256. Authentication is assumed, not implemented; the auditor is separate logic, not a neural model. Recovery is exact by construction. Production must verify signed manifests, version freshness and authorization independently before restoration.

### 15.5 TN-005: learned activation probe and shift

Generate two-dimensional synthetic labeled vectors with independent uniform noise in [-1,1), class offsets (1.2,0.4), and optional first-coordinate shift. Fit a linear mean-difference probe on 128 samples per class; classify by the sign of the dot product of the difference vector with the observation minus the midpoint of class means. Evaluate on fresh balanced samples, not on training data. Original distribution: TP=108,TN=101,FP=27,FN=20, accuracy 81.640625%, FPR 21.09375%. Shift first coordinate by +0.8 for both classes: TP=128,TN=55,FP=73,FN=0, accuracy 71.484375%, FPR 57.03125%. This intentionally simplified synthetic test illustrates distribution-shift risk; it neither measures LLM detection performance nor establishes malicious intent. In production a probe must be calibrated for model version, context, legitimate training and workload; require independent corroboration and evaluate on held-out models.

### 15.6 Unified application

The standalone HTML lab includes a rotatable perspective-projected point graph, layer graph, heatmap and table sharing stable node IDs and one input dataset; region selection, inspection, bounded JSON import/export; identity-attractor simulation and executable numerical controls. Demo telemetry is explicitly synthetic; imported observations are explicitly unverified. No external dependency or model inference, networking, privileged operations or real model edits are required. Browser UI integration remains to be tested independently. For Yggdrasil integration preserve existing brain templates, per-character lineage and measured versus inferred versus simulated provenance. A real telemetry adapter is a separate next gate.

### 15.7 Open research gates

Train/evaluate a small authorized neural model with frozen internal module vs prompting and independent auditor; compare on identity consistency and approved skill retention. Use read-only activation instrumentation and held-out benign/fault controls, compare probe calibration and drift. Implement signed model manifest and version recovery tests using reviewed signatures, not the toy field. Physical telemetry and TPM/FPGA/custom silicon remain proposals. Independently validate the application and math; publish negative results. References: Kirkpatrick et al. EWC https://doi.org/10.1073/PNAS.1611835114 ; Anthropic activation probes https://www.anthropic.com/research/probes-catch-sleeper-agents ; NIST SP 800-193 https://csrc.nist.gov/pubs/sp/800/193/final . No hardware, LLM training or actual backdoor evaluation was conducted.


## 16. PFC v0.5: identity plurality, public temporal schedules and measured neural telemetry (December 6, 2026)

### 16.1 Acknowledgment and terminology

Project True Name takes its literary inspiration from *Shadow Slave* by Guiltythree, particularly the concept of a True Name as an anchor for identity. See the [original novel](https://www.webnovel.com/book/shadow-slave_22196546206090805) and [author's official site](https://www.shadow-slave.com/). The proposed computational security architecture and research questions originate with Oblivion1276, with AI-assisted development. This is an independent research project, not endorsed by or affiliated with the novel or author. No fictional mechanism is represented as scientific evidence.

Identity plurality means multiple independently authorized identity records or roles. Neural Identity Conflict (NIC) is a proposed engineering term for incompatible identity claims or policies; it is not a medical diagnosis. Schizophrenia may involve auditory hallucinations, but is distinct from dissociative identity disorder; neither is a model of machine identity. See NIMH https://www.nimh.nih.gov/health/publications/schizophrenia .

### 16.2 Multiple True Names and conflict resolution

Each stable instance identity binds an authenticated issuer, model lineage, scoped authority, version, parent relationships, revocation status and policy. Distinguish alias (same identity), role (scoped identity), independent model, historical version and impersonation. Multiple valid names are not inherently a fault. In a deterministic policy layer, conflicting applicable allow/deny decisions require abstention and external review; unknown or unverified claims confer no authority. Never infer authorization from the text of a name, an activation pattern, similarity or a model's self-report. An approved identity merger creates a new lineage referencing both parents, preserves forensic records, and requires independently approved permissions; no automatic union of privileges. Isolation and explicit context selection are alternatives to merging. Prevent cross-identity memory access without separate grants.

A toy combined potential V(z)=sum_i lambda_i ||z-z_i||²/2, with nonnegative lambda_i and positive sum, has unique minimizer z_bar=(sum_i lambda_i z_i)/(sum_i lambda_i). This is an average, not necessarily either valid identity. For two equal anchors -1 and +1 it yields 0; if only the endpoints are valid identities, naive averaging fails. Alternatives include discrete context selection, a hierarchy and independently maintained modules; evaluate legitimate role changes and disagreements separately from compromise. Neural-weight merging is not established by this potential.

The executable [identity and clock controls](research_lab/identity_clock_controls.js) passed eight cases: scoped plurality, contradictory authorization, compatible overlap, unverified claim, duplicate applicable identity, absent authority, explicit denial and missing identities. The comparator assumes the verified boolean is provided by a trusted verifier; it implements neither signatures nor a production identity registry. See [recorded results](research_lab/identity_clock_results.json). The policy checks are illustrative, not a complete authorization system.

### 16.3 Public clock as synchronization, not secrecy (PFC-005A)

Move t out of the protected domain and treat it as public authenticated schedule metadata. Retain the preceding toy gauge selector and shears. For start phase c, round i uses t_i=(c+i) mod 4, i=0..6. On (x,h) in Z16² apply h'=h+F(x,t_i,k), x'=x+G(h',t_i,k) mod 16. Reverse i=6..0, first x=x'-G(h',t_i,k), then h=h'-F(x,t_i,k). Given the same key and schedule, exact inversion follows from triangular addition. The clock is useful for synchronization and removes the trivially predictable clock coordinate from ciphertext, not for increasing entropy or proving pseudorandomness.

Executed across all 256 states per context, five toy keys, and four start phases: 5,120 successful round trips, full permutation coverage in all 20 contexts. Among 15,360 wrong-start-phase inverse tests, 68 accidentally recovered the original state. Therefore apparent correctness is not a verification of schedule authenticity. Authenticate version, nonce, phase and ciphertext with reviewed AEAD; do not accept plaintext before tag verification. Real protocols can transport/reconstruct public nonces and counters: RFC 5116 https://www.rfc-editor.org/info/rfc5116/ and RFC 8439 https://www.rfc-editor.org/info/rfc8439/. No nonce safety, differential security or key secrecy is established by this toy. Tiny state/key space and arithmetic ticket remain unsuitable for real cryptography. Next gates: reviewed keyed selector control, independent uniform-permutation comparator, differential/linear scans, nonce-domain and replay tests, then coherent circuit resource estimates.

### 16.4 First measured neural telemetry (TN-006A / LAB-002)

A CPU-only PyTorch 2.10.0+cpu MLP was trained from scratch on a synthetic two-dimensional sign-product classification task. Architecture: 2 inputs -> 16 tanh units -> 8 tanh units -> 2 logits, 202 trainable parameters. Seed 2026, one CPU thread, 1,024 training and 256 independently drawn test samples, Adam lr .025, 180 full-batch epochs. Observed accuracy 253/256 (98.828125%); training loop elapsed about 0.126 s in the authoring environment (excludes setup, inference and export; not a benchmark for the user's machines). Two fixed probes (0.7,0.6) and (-0.7,0.6) produce classes 1 and 0. Module forward hooks on hidden activations and output logits captured both probe observations under inference_mode; hooks removed afterward. No pretrained weights, GPU, downloads or private data used. See PyTorch documentation https://docs.pytorch.org/docs/stable/generated/torch.nn.Module and https://docs.pytorch.org/docs/stable/generated/torch.autograd.grad_mode.inference_mode.html .

[Exporter](research_lab/neural_telemetry.py) produces 28 graph nodes (including input coordinates), 176 actual architectural dense connections, signed activation records for both probes and an unsigned SHA-256 fingerprint of the local parameter byte sequence. Graph intensity |a|/(1+|a|) is a bounded visualization transform, not a probability or anomaly score. Edges are connectivity, not measured causal influence; positions are presentation choices; no anomaly labels are assigned solely from amplitude. [Measured example](research_lab/measured_example.json) and [recorded neural results](research_lab/neural_results.json) contain rounded observations from the executed run; rerun for native precision. Fingerprint is not an authenticated portable checkpoint manifest. Timing and exact parameters may differ across PyTorch/hardware versions. This demonstrates real activation capture, not identity training, a sleeper-agent detector, EWC, or trained True Name defense.

### 16.5 Lightweight Yggdrasil integration

Use the existing Research Lab v0.5 JSON import path and shared stable graph IDs across 3D, layers, heatmap and data. Run analysis workers on the same trusted local runtime as the authorized model; expose bounded aggregates, not raw weights or unrestricted memory. Default low-resource mode: selected layers only, on-demand snapshots, no training on production models, no always-on GPU load, bounded graph <=1,500 nodes / 6,000 edges in current lab, progressive level of detail and sampled activations. Initial engineering targets (not measured): 100–300 rendered units, 1–2 Hz snapshots when active, pause in background, CPU-first on existing hosts; GPU optional. For full models use model-specific hooks/adapters, versioned metadata and calibrated baselines; sampling can miss faults. Do not assume compatibility with every quantized inference engine. Imported observations are explicitly unverified. Keep deterministic independent policy enforcement outside visualizers and models. Existing Yggdrasil brain editor unchanged; build measured/inferred/simulated evidence adapters before integration. Browser integration not independently tested.

### 16.6 Remaining work

TN-003/004/005 toy controls remain preliminary. Next: compare frozen identity module, EWC, scoped multi-identity routing and external auditor using a small authorized neural network; independently verify manifest signatures and replay/recovery; evaluate calibration and real-model probes, false positives under role changes, retention and compute cost. Continue PFC structural negative controls and hardware telemetry; TPM/FPGA/custom chip design and full LLM training remain proposals. Publish counterexamples and negative results. No production neural defense or cipher is claimed.


## 17. PFC v0.6: singular True Name, contextual suits and continual learning (December 6, 2026)

### 17.1 Revised identity ontology

The owner clarifies that a True Name denotes exactly one canonical identity per independent intelligence, not multiple interchangeable identities. The preceding plurality study remains useful for multiple independent agents, scoped role claims, duplicate canonical identifiers, succession and conflict handling; it is not the intended ontology for a single agent. Aliases, social personas and application suits are contextual expressions of one identity. An inactive agent is not presumed conscious or thinking; canonical context is an explicitly defined neutral evaluation and default routing condition, rather than an inferred private self. Context-dependent behavior alone is not corruption. Literary inspiration remains *Shadow Slave* by Guiltythree.

Yggdrasil's Agent Presence System (APS) provides the application suit concept, application companions and MCP attachment. APS represents authenticated activity and presentation; a suit must neither change canonical identity nor confer permissions. True Name binds the instance and approved lineage; NIMS evaluates integrity; GUARDIAN independently enforces permissions. Different agents have different canonical IDs even when sharing a base checkpoint. Separate role modules may be selected by a trusted context router; unresolved or unverified identity claims fail closed for privileged operations. No automatic merging of canonical identities or authority. Retain versioned canonical evaluations and role-specific expectations, and evaluate both ordinary context changes and actual integrity faults.

### 17.2 TN-006B: EWC and role separation

Implemented a CPU-only PyTorch 2.10.0+cpu synthetic continual learning comparison. Five seeds 0–4. The 74-parameter MLP has three inputs (two coordinates and an explicit role bit), 12 tanh hidden units and two logits. For independent uniform coordinates in [-1,1), canonical label is 1 if x0+0.4*x1>0, and role label is its complement. This deliberately conflicting task is a proxy for context-conditioned behavior, not a persona or identity measurement. Per seed and task, 512 training examples and 1,024 held-out examples are drawn independently. Canonical training: 160 full-batch SGD steps, lr .15, cross entropy. New role training: same steps and lr; separate branches begin from the same trained canonical checkpoint.

EWC penalty is lambda/2 sum_i F_i(theta_i-theta_i*)², with empirical diagonal Fisher approximated by the mean squared gradient of observed-label negative log likelihood on the first 128 canonical training examples. Compare naive update, frozen hidden layer (output head still writable), EWC lambda 10, 100, 1000, replay of 128 canonical examples together with 512 role examples (unbalanced), and independent learned role head. The last branch freezes the original complete model, computes shared features with canonical context bit 0, and trains a new 12-to-2 output head (26 additional parameters); the trusted router selects which head to use. This intentionally favors protection of the original computation and is not a matched parameter-budget comparison.

Mean accuracies over five seeds:

| Method | Canonical | New role |
|---|---:|---:|
| Before role training | 99.1992% | — |
| Naive | 4.3164% | 98.8281% |
| Frozen hidden layer | 2.3047% | 99.0430% |
| EWC lambda=10 | 4.0234% | 98.3789% |
| EWC lambda=100 | 7.4023% | 96.0938% |
| EWC lambda=1000 | 50.5859% | 49.2188% |
| Replay 128 | 51.6211% | 97.4609% |
| Independent role head | 99.1992% | 99.1211% |

EWC and unbalanced replay did not adequately preserve the canonical task at the tested settings. Very strong regularization with the same learning rate resulted in near-chance performance; this could include optimization instability, not just a fundamental tradeoff. Frozen hidden weights alone did not protect the output. The independent head preserves canonical accuracy by construction, while still requiring a separately trained role head and an externally selected route. The simple label complement and adequate shared features make this an easy role adaptation for a separate head; no claim of general superiority follows. Results are descriptive across five seeds, no confidence intervals or held-out hyperparameter validation. Next controls: balanced replay, stable learning-rate/regularization sweep on validation data, matched capacity and context routing baselines, non-complementary tasks, more than two roles, role transitions and missing or contradictory role metadata. Evaluate shared-trunk updates independently; freezing alone is not a security boundary.

[Source](research_lab/ewc_roles.py) and [executed summary](research_lab/ewc_summary.json). Run locally to regenerate full seed-level results. Reference: Kirkpatrick et al., Overcoming catastrophic forgetting in neural networks, PNAS 2017, https://doi.org/10.1073/PNAS.1611835114 . No LLM identity, adversarial resistance or cryptographic security established.

### 17.3 Integration direction

A single canonical manifest binds model instance, version, base, role modules and approved routing policy. Store role adapters separately with independently approved digests and scopes. A role may evolve through controlled training; canonical learning remains possible through a new approved checkpoint rather than a permanent ban on growth. Neutral-context and role-context evaluation are different tests. Activation similarity is evidence, not authentication; a signed manifest and independent runtime/tool controls remain necessary. The development VM identified by the owner as opl-dev-014 is intended for development and agents, not hosting production Yggdrasil; production remains a separate cluster VM. This is a proposed deployment split, not a verified host inventory or deployment. CPU-first, on-demand telemetry continues to be the default. PFC-005B/C, post-quantum authentication and hardware testing remain open.


## 18. PFC v0.7 — PFC-SPF-001: Semantic probability fields, aligned representations and protected conceptual identity (December 9, 2026)

Research direction and original questions: Oblivion1276; AI-assisted mathematical analysis and writing. Working preprint; not peer reviewed. No security, consciousness, universal semantic ontology, or trained-model interoperability claim.

### 18.1 Hybrid conceptual ontology and choice

Adopt a hybrid, versioned ontology: explicit candidate primitives and learned relational structure, neither assumed universally irreducible. Keep four descriptive levels: formal (sets, functions, relations), ontological (existence, distinction, relation, state, transformation, order, magnitude, possibility), cognitive (recognition, prediction, memory, attention, preference), communicative (human-interpretable lexical meanings). Dependencies can be cyclic; distinguish a philosophical question about a primitive from an actual noncircular decomposition. Treat context as a first-class, recursively revisable concept, with provenance and timestamps. Contradictory observation triggers competing hypotheses and evidence evaluation, not automatic belief replacement. Preserve the historical observation while revising its interpretation. See Wierzbicka, Natural Semantic Metalanguage, https://journals.rudn.ru/linguistics/article/view/26795/en_US ; Harnad, Symbol Grounding Problem, https://www.southampton.ac.uk/~harnad/Papers/Harnad/harnad90.sgproblem.html ; Andreas et al., Translating Neuralese, https://aclanthology.org/P17-1022/ .

The owner interpreted an illustrative relational vector (similarity .72, persistence .59, interaction .90, independence .76) as communication, understanding and choice. These are compatible readings, not uniquely recoverable from four scalars. Choice warrants explicit modeling: feasible alternatives A(s), evidence/beliefs b, preference or policy parameters w, and decision rule pi(a|s,b,w). Distinguish available alternatives, permission, preference and actual selection. Preserve agent autonomy within authorized bounds; do not infer consciousness or free will from numerical weights. Evaluate role-specific behavior separately from identity integrity.

### 18.2 Shared space and alignable semantic fields

Represent a meaning in context c by a distribution p_i(z|m,c) in agent i's latent coordinates. Gaussian means and covariance are one baseline, not a universal model. For orthogonal alignment Q, column vectors map as z_j=Qz_i, mean mu_j=Qmu_i and covariance Sigma_j=Q Sigma_i Q^T. In a row-vector sample convention, solve min ||XW-Y||_F with W^T W=I; if X^T Y=U S V^T then W=U V^T. Translation can be estimated after centering and added separately. For nonisometric or unequal-dimensional representations compare regularized affine maps, learned adapters and task-conditioned stitching. Use authenticated shared observations as anchors; hold out anchors, concepts, compositions and contexts; compare task accuracy, calibration, geometry preservation and message efficiency to text and unaligned baselines. A basis change with consistent downstream transformation is not a change of semantic content. An intervention that changes functional interpretation is different. Separate the shared ontology and translator from each intelligence's singular canonical True Name, learned personality, memory and policy. Cross-model transfer may fail due to representational mismatch, information loss, contextual ambiguity or non-identifiability. See Artetxe et al. (2016) https://aclanthology.org/D16-1250/ ; Ormazabal et al. (2019) https://aclanthology.org/P19-1492/ ; Bansal et al. (2021) https://arxiv.org/abs/2106.07682 ; Vilnis and McCallum (2015) https://arxiv.org/abs/1412.6623 .

### 18.3 Neuron injection and conceptual integrity

Activation transfer is transient conditioning; changing weights or adding an adapter can persistently change the computation. A single unit need not encode a complete concept; distributed representations and compensating transformations matter. See Zou et al. (2023) https://arxiv.org/abs/2310.01405 and Meng et al. (2022) https://arxiv.org/abs/2202.05262 . Threat model: unauthorized modification of weights, hooks, adapters, translation tables, context, training data, anchors, or recovery artifacts; compromised trusted runtime or signing keys is a separate stronger threat. No neural defense can be guaranteed by checking a finite number of probes.

Proposed defense: keep canonical checkpoints and ontology manifests read-only to inference workers; accept updates only through a separate authorized build/review/signing workflow. Sign artifact digests and bind base model, adapters, alignment version, ontology, approved routing policy and monotonic version. Verify signatures against externally managed trust roots; isolate loader and signing key; reject replay and unauthorized downgrade; retain trusted recovery snapshots. Record evidence and update provenance in append-only externally witnessed audit logs. Treat received tensors as untrusted data, not executable code, permissions, or weight-update requests; validate shape, bounds, finite values, provenance and context; isolate adapter evaluation. Independent GUARDIAN policy and human authorization constrain privileged actions regardless of semantic state. NIMS should compare context-conditioned behavioral probes and geometry with calibrated baselines; drift is evidence, not identity authentication, and a valid signature is not proof of benign behavior. Allow authorized learning and role changes without treating legitimate evolution as corruption. Test normal learning, context changes, coordinate-only rotations, distribution shift, corrupted metadata and recovery, false alarms and missed detections in a sandbox. Refer to NIST AI 100-2e2025 https://doi.org/10.6028/NIST.AI.100-2e2025 . This is a design, not a deployed or validated defense.

### 18.4 SPF/PFC encryption: exact and semantic channels

Investigate two distinct tracks. Exact track: encode a canonical byte payload and optional semantic representation; apply a versioned, reversible experimental PFC field transform on a finite domain, with all information required for inversion retained; protect the resulting payload with a standard AEAD (e.g., RFC 8439 ChaCha20-Poly1305 using a vetted library and unique nonce per key). Authenticate protocol version, identities, ontology/alignment version and replay metadata; consider encrypting sensitive metadata, padding lengths and managing keys separately from model weights. On receipt, authenticate before parsing/inverting, reject invalid/replayed messages, and never treat semantic interpretation as authorization. Semantic track: sample z from p(z|m,c), permit approximate decoding only when the task explicitly tolerates it, and measure semantic fidelity and information leakage. If exact recovery is required, retain authenticated lossless payload or residual; a lossy semantic encoding cannot become reversible merely through encryption.

For an experimental keyed field construction, define a finite domain and exact inverse, compare against public-coordinate and ordinary AEAD-only controls, and test nonce uniqueness, chosen-plaintext distinguishability, known-plaintext leakage, replay, ciphertext modification, exact round trips and overhead. Assume design and model geometry are public; no security from obscurity. Orthogonal maps preserve pairwise distances, norms and inner products, leaking structure even when coordinates differ. If the key selects a rotation, known anchors can reveal it; increasing dimensions alone does not demonstrate security. Random semantic aliases can still leak their category and may discard exact information. Use no experimental primitive for production confidentiality; standard AEAD supplies protection, not SPF. Any claim of added security needs a precise threat model and independent cryptanalysis; no post-quantum claim. References: Song and Raghunathan (2020), https://arxiv.org/abs/2004.00053 ; RFC 8439, https://www.rfc-editor.org/rfc/rfc8439 .

### 18.5 Executed finite controls (SPF-001A/B)

64 synthetic points on an 8x8 grid; split by index mod 3 into 22 training and 42 held-out test points. Fit a 2D origin-preserving proper rotation by atan2 of summed cross and dot products. Compare a pure 1.17 radian rotation, a nonorthogonal shear/scale, and a fixed .15 displacement on held-out observations. RMSE is Euclidean vector root mean square. A one-anchor control assumes a known nonzero matched point and a pure 2D proper rotation; it does not generalize to arbitrary d-dimensional transforms. Exhaustive grid pairwise distance comparison.

| Control | Observed result |
|---|---:|
| Unaligned held-out RMSE | 1.0084674118 |
| Rotation fit held-out RMSE | 0 |
| Shear/scale rotation-only RMSE | 0.4717398618 |
| Maximum pairwise distance error under rotation | 6.66e-16 |
| One known anchor: held-out rotation recovery RMSE | 0 |
| Synthetic displacement RMSE | 0.15 |
| Alarm threshold .05 | clean false, displaced true |

Random alias negative control: 1,024 distinct synthetic originals in two alternating classes; class 0 aliases in [0,127], class 1 aliases in [128,255]. Seeded LCG is for reproducibility only, not a cryptographic RNG. The public bin rule recovered 1,024/1,024 classes; only 253 distinct aliases remained, so the encoding is not injective over this sample and exact originals cannot all be recovered from aliases alone. This intentionally simple counterexample is not a measured attack on any proposed secure construction. No AEAD implementation, actual neural model, injection, adversarial robustness, or cryptographic security test was executed. Alarm threshold chosen for this toy example, not validated or calibrated.

[Source](research_lab/spf_alignment_controls.js), [recorded results](research_lab/spf_alignment_results.json). Run node research_lab/spf_alignment_controls.js from this directory; source logic executed in a JavaScript runtime and assertions passed. Node CLI reproduction not independently run. Numerical last digits may differ by runtime.

### 18.6 Research gates

SPF-002: train two small independently initialized models on shared observations; compare rotation, affine and learned adapters, with held-out tasks and text baseline; test context revision and probabilistic calibration. SPF-003: evaluate authorized model/adapter change and integrity controls in a local sandbox; report sensitivity/specificity, drift and recovery, separate legitimate changes from corruption. SPF-004: implement exact finite PFC transform plus standard AEAD baseline using vetted library, perform round trips and negative tests; compare semantic-only and exact channel leakage, utility and overhead. SPF-005: evaluate hybrid ontology and explicit choice/role representations against unstructured baselines. Formalize finite invariants and authorization transitions in Lean/TLA+ only after specifying domains and threat boundaries; no new mechanized proof claimed. Existing PFC-005B/C and hardware verification remain open. Do not deploy in Yggdrasil until independent security and interoperability review; preserve GUARDIAN external policy boundary.
