L000001 | <!-- page 0001 start -->
L000002 | arXiv:2603.22109v4 [cs.CR] 23 Jul 2026
L000003 | P042
L000004 | 
L000005 | 
L000006 | Leo Kao and Raymond Chang
L000007 | 
L000008 | Codebat Technologies Inc.
L000009 | 
L000010 | **Abstract.** We present TALUS, a threshold signing protocol for ML-DSA (FIPS 204) that supports an arbitrary number of parties, emits signatures accepted by any unmodified ML-DSA verifier, and reduces, for a bounded number of signatures per key, to ML-DSA's own assumptions (Module-LWE and SelfTargetMSIS).
L000011 | 
L000012 | Its core is the *Boundary Clearance Condition* (BCC): for a constant fraction of nonces (31.7% at ML-DSA-65), the secret vector $\mathbf{s}_2$ provably cannot cross a rounding boundary, so the $\mathbf{s}_2$-dependent rejection check can be enforced offline on preprocessed nonces. This removes the interaction that forces multi-round signing in prior schemes, yielding a TEE-assisted one-round profile and a fully distributed honest-majority MPC profile with two online rounds, both built on a Carry Elimination Framework that computes the shared commitment $\text{HighBits}(\mathbf{A}\mathbf{y})$ on secret shares, a step we show is unavoidable.
L000013 | 
L000014 | We prove a lower bound: any FIPS-204-exact threshold scheme revealing a summed (Irwin-Hall) nonce admits an efficient key-recovery attack after about $2^{30}$ signatures under one key (at ML-DSA-65), so no $q_s$-independent unforgeability is possible for this class. Complementing it, a $q_s$-bounded analysis certifies over 105 bits at the operational signing cap for the external view, with insider ceilings disclosed per view and a mandatory key rotation capping each key's signing lifetime. A Rust implementation across all three FIPS 204 levels and a hardware-validated single-party core demonstrate practicality.¹
L000015 | 
L000016 | **Keywords:** threshold signatures · ML-DSA · FIPS 204 · post-quantum cryptography · lattice-based cryptography · boundary clearance · carry elimination
L000017 | 
L000018 | # 1 Introduction
L000019 | 
L000020 | Post-quantum migration is turning ML-DSA (FIPS 204 [Nat24]) into the default signature for high-assurance deployments: certificate authorities, hardware security modules, and enterprise key custody. Many of these settings need *threshold* signing (splitting the signing key across $N$ parties so that any $T$ can sign but fewer than $T$ learn nothing) while still emitting signatures that existing verifiers accept without modification. Threshold ML-DSA is therefore both practically pressing and technically awkward: unlike Schnorr, ML-DSA's signing loop contains a *secret-dependent rejection check*, and evaluating it on secret shares is what makes prior FIPS-compatible threshold schemes multi-round.²
L000021 | 
L000022 | **The observation.** ML-DSA signs $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ and accepts only if two norm bounds hold; the one that involves the second secret vector $\mathbf{s}_2$ is a check on the low bits $r_0$ of $\mathbf{w} = \mathbf{A}\mathbf{y}$. Prior threshold schemes evaluate this $\mathbf{s}_2$-dependent check distributively on every rejection-sampling attempt, and that distributed evaluation is the source of their round complexity. We observe that the check is frequently *redundant*: since $\|c\mathbf{s}_2\|_\infty \le \beta = \tau\eta$, a coefficient of $r_0$ that sits more than $\beta$ from its rounding boundary cannot be moved across the boundary by *any* admissible $\mathbf{s}_2$ and
L000023 | 
L000024 | E-mail: leo@codebat.ai (Leo Kao)
L000025 | 
L000026 | ¹Single-machine microbenchmarks isolate the arithmetic at low single-digit milliseconds per signature; deployment wall-clock is dominated by the one or two network round-trips, which we do not measure. What is proven in this paper versus deferred to the extended version is stated precisely in §1.
L000027 | 
L000028 | ²This version supersedes the earlier preprint; §11 records its relationship to concurrent cryptanalysis [Nio26].
L000029 | <!-- page 0001 end -->
L000030 | 
L000031 | <!-- page 0002 start -->
L000032 | **Table 1:** Online round count and party scale of FIPS-204-compatible threshold ML-DSA schemes. Rounds trade off against party scale, so the meaningful comparison is the pair. TALUS holds a low online round count at arbitrary $N$; the security cost of doing so is a $q_s$-bounded guarantee (§8). Beyond the lattice assumptions shown, TALUS-TEE additionally assumes a trusted enclave and TALUS-MPC an honest majority ($N \ge 2T-1$).
L000033 | 
L000034 | ![](figures/picture_p0002_02.png)
L000035 | 
L000036 | challenge $c$. We call the condition that every coefficient clears its boundary by $\beta$ the Boundary Clearance Condition (BCC). The per-coefficient geometry is exactly the hint-correctness lemma of Dilithium [DKL<sup>+</sup>18, Nat24]; our contribution is the two observations layered on top of it: BCC is *key- and message-independent*, hence checkable in preprocessing, and enforcing it lets a scheme *delete* the distributed $\mathbf{s}_2$ *rejection-check* rather than perform it on shares. The emitted hint still carries a $q_s$-bounded $\mathbf{s}_2$ residual (§8), so what is removed is the online $\mathbf{s}_2$ MPC, not every trace of $\mathbf{s}_2$. For ML-DSA-65, BCC holds for $\approx 31.7\%$ of nonces, so a usable nonce is found after $\approx 3.15$ offline trials.
L000037 | 
L000038 | BCC has no benefit for a single signer: there, the $r_0$ check is free (one resamples $\mathbf{y}$ locally), so pre-selecting nonces only wastes work. The value is intrinsic to the threshold setting, where that same check otherwise costs a multi-round MPC on $\mathbf{s}_2$. Offline nonce selection for single-party Dilithium has been explored [YLW25], but for a different rejection condition and by filtering the *key* at key generation in a way that changes the key distribution; BCC filters *nonces*, keeps the exact FIPS-204 nonce range $\gamma_1$ and the key distribution, and eliminates the online $\mathbf{s}_2$ computation, though not the $\mathbf{s}_2$ dependence of the emitted signature, which retains a $q_s$-bounded residual (§8). The impossibility of a homomorphic one-round shortcut (that some carry resolution is unavoidable) rests on **HighBits** being non-homomorphic, a fact traceable to [CS19, PMS26] that we formalize for this setting rather than claim as new.
L000039 | 
L000040 | **The cost of exactness.** Keeping the FIPS-204 signature distribution has a price that we make precise rather than hide. In the threshold setting the nonce is a *sum* of the parties' shares, so its distribution is Irwin-Hall, more concentrated than the uniform nonce of single-party ML-DSA. This concentration is the principal distributional difference from ML-DSA; moving the $\mathbf{s}_2$-shaping offline adds a second, $q_s$-bounded departure (the residual $\mathbf{s}_2$ channel of §8). Neither is free: we show (§8) that any FIPS-204-exact threshold scheme that *reveals* such a summed nonce leaks a constant amount of Fisher information about $\mathbf{s}_1$ per signature, giving an efficient key-recovery attack after $q_s \approx 4/(I\tau)$ signatures under a single key. No assumption removes this bound; it is intrinsic to the combination of exact FIPS output and a revealed sum-of-shares nonce. Schemes that avoid it do so by revealing an internally *uniform* nonce (via more interaction) or by changing the distribution (non-FIPS); TALUS instead accepts a $q_s$-bounded guarantee and pairs it with a mandatory key *rotation* (fresh key generation to a new public key) that caps a key's signing lifetime with margin below every wall in the accounting of §8. We regard this lower bound as a contribution: it delineates the design space that any FIPS-exact threshold ML-DSA must live in.
L000041 | 
L000042 | ## Contributions.
L000043 | 
L000044 | * **The Boundary Clearance Condition (§4).** A key- and message-independent predicate on the nonce that makes ML-DSA's $\mathbf{s}_2$-dependent *middle* rejection check redundant, moving that $\mathbf{s}_2$ evaluation (and the online rounds it costs) into preprocessing. We prove the redundancy (building on the Dilithium hint lemma), characterize the $\approx 31.7\%$ acceptance rate, and disclose the $q_s$-bounded $\mathbf{s}_2$ residual it leaves in the emitted signature.
L000045 | 
L000046 | Picture OCR: [picture_p0002_02](figures/picture_p0002_02_ocr.md)
L000047 | <!-- page 0002 end -->
L000048 | 
L000049 | <!-- page 0003 start -->
L000050 | * **A lower bound for FIPS-exact threshold ML-DSA (§8).** An efficient, assumption-free key-recovery attack showing that any FIPS-204-exact scheme revealing a summed nonce is $q_s$-bounded, with the wall at $q_s \approx 4/(I\tau)$. This is the technical boundary separating TALUS from schemes (Quorus [BdCE+26], Trilithium [DKLS25]) that reveal an internally uniform nonce.
L000051 | * **Two practical profiles and a carry framework (§6–§7).** A TEE-assisted profile with one online round for any $T$-of-$N$; a fully distributed MPC profile with two online rounds under an honest majority (identifiable abort for preprocessing faults, online attribution deferred); and a Carry Elimination Framework that computes $w_1 = \text{HighBits}(\mathbf{Ay})$ on shares without revealing the nonce, together with the impossibility result motivating it.
L000052 | * **Implementation (§10).** A Rust implementation across all three FIPS 204 levels and a hardware-validated single-party core, with single-machine compute microbenchmarks. All outputs are accepted by an unmodified ML-DSA verifier.
L000053 | 
L000054 | **Scope of the security claims.** We are explicit about what is and is not proven. The signatures are byte-identical in format to FIPS-204 outputs and accepted by any unmodified verifier; the *signing distribution* departs from single-party ML-DSA in $q_s$-bounded ways: the nonce concentration quantified above, and the residual $\mathbf{s}_2$ channel that moving the online $\mathbf{s}_2$-shaping offline introduces (§8). Security is analyzed directly against ML-DSA's own assumptions (Module-LWE for key hiding, SelfTargetMSIS for unforgeability), not by treating single-party ML-DSA as a black box. The summed nonce is not ML-DSA-distributed, so such a reduction does not apply. The guarantee is $q_s$-bounded as the lower bound forces. EUF-CMA unforgeability is proven against malicious adversaries with well-formed (extractable) key-generation outputs (Theorem 4, Remark 1): the game sequence operates on honest-party randomness, with the insider ceiling $\lambda/m$ for $m$ honest nonce shares. Simulation-based transcript privacy is proven in the semi-honest model (Proposition 3); its malicious lift (requiring ZK-extractable inputs in the DKG and nonce generation) and the DKG instantiation are developed in the extended version. We flag each such boundary in place.
L000055 | 
L000056 | 2 Preliminaries
L000057 | 
L000058 | 2.1 Notation
L000059 | 
L000060 | Let $q = 8380417$ and $R_q = \mathbb{Z}_q[X]/(X^{256} + 1)$. Bold lower-case letters denote vectors over $R_q$ and bold upper-case letters matrices; $\|\cdot\|_{\infty}$ is the coefficient-wise $\ell_{\infty}$ norm. For a set $S$, $x \leftarrow_S S$ is a uniform draw. We write $[k] = \{1, \dots, k\}$. The public matrix is $\mathbf{A} \in R_q^{k \times \ell}$ with $k \ge \ell$; the secret is $(\mathbf{s}_1, \mathbf{s}_2)$ with $\|\mathbf{s}_1\|_{\infty}, \|\mathbf{s}_2\|_{\infty} \le \eta$; the public key is $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$, split as $\mathbf{t} = \mathbf{t}_1 \cdot 2^d + \mathbf{t}_0$. TALUS publishes the full $\mathbf{t}$ (both $\mathbf{t}_1$ and $\mathbf{t}_0$) so that hint formation is public (§10); standard ML-DSA keeps $\mathbf{t}_0$ in the secret key. We write $n_{\ell} = 256\ell$ and $n_k = 256k$ for the number of integer coefficients in an $\ell$-vector and a $k$-vector over $R_q$.
L000061 | 
L000062 | 2.2 ML-DSA (FIPS 204)
L000063 | 
L000064 | We recall the parameters used throughout at security level 3 (ML-DSA-65); levels 2 and 5 are analogous and stated where they matter.
L000065 | 
L000066 | * $\gamma_1 = 2^{19}$ (nonce range), $\gamma_2 = (q-1)/32 = 261,888$ (rounding granularity), $\alpha = 2\gamma_2 = (q-1)/16$ (stripe width), $\tau = 49$, $\eta = 4$, hence $\beta = \tau\eta = 196$; $(k, \ell) = (6, 5)$, $\omega = 55$, $d = 13$.
L000067 | 
L000068 | All three levels are tabulated in Table 2; every per-level security number in this paper is computed from these FIPS-204 parameters.
L000069 | 
L000070 | **Rounding.** Decompose($w, \alpha$) = $(w_1, r_0)$ writes $w = w_1 \cdot \alpha + r_0$ with $r_0 \in (-\alpha/2, \alpha/2]$ (with the FIPS-204 boundary convention); HighBits($w, \alpha$) = $w_1$ and LowBits($w, \alpha$) = $r_0$. The hint functions MakeHint and UseHint let a verifier recover HighBits($w$) from an approximation, and satisfy the Dilithium hint-correctness property recalled in §4.
L000071 | <!-- page 0003 end -->
L000072 | 
L000073 | <!-- page 0004 start -->
L000074 | **Table 2:** FIPS-204 parameters for the three security levels ($q = 8,380,417$, $d = 13$ throughout).
L000075 | 
L000076 | ![](figures/picture_p0004_02.png)
L000077 | 
L000078 | **Signing (single-party, simplified).** Sample $\mathbf{y} \leftarrow \mathcal{S}[-\gamma_1+1, \gamma_1]^{n_\ell}$, set $\mathbf{w} = \mathbf{A}\mathbf{y}$ and $(w_1, r_0) = \text{Decompose}(\mathbf{w}, \alpha)$, compute, for the message representative $\mu$, the challenge $c = \text{SampleInBall}(\mathcal{H}(\mu \| w_1))$ (a polynomial in $R_q$ with exactly $\tau$ coefficients in $\{-1, +1\}$ and the rest zero) and the response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$. Reject (resample) unless
L000079 | 
L000080 | $$
L000081 | \|\mathbf{z}\|_{\infty} < \gamma_1 - \beta, \quad \|r_0 - c\mathbf{s}_2\|_{\infty} < \gamma_2 - \beta, \quad \text{wt}(\mathbf{h}) \le \omega, \quad (1)
L000082 | $$
L000083 | 
L000084 | where the hint is $\mathbf{h} = \text{MakeHint}(-c\mathbf{t}_0, \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0, \alpha)$. The signature is $(c, \mathbf{z}, \mathbf{h})$.
L000085 | 
L000086 | **Verification.** Recover $w'_1 = \text{UseHint}(\mathbf{h}, \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d, \alpha)$ and accept iff $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, $\text{wt}(\mathbf{h}) \le \omega$, and $c = \mathcal{H}(\mu \| w'_1)$. A signature accepted by this procedure is accepted by any unmodified FIPS-204 verifier.
L000087 | 
L000088 | **The secret-dependent check.** Of the three rejection conditions in (1), the $\mathbf{z}$-norm and hint-weight conditions depend on the message (through $c$) and are evaluated online in every threshold scheme; the middle condition, $\|r_0 - c\mathbf{s}_2\|_{\infty} < \gamma_2 - \beta$, is the one that touches $\mathbf{s}_2$, and evaluating it distributively is the source of prior schemes' online round cost. It is this condition that BCC makes redundant (§4).
L000089 | 
L000090 | ## 2.3 Shamir sharing and the nonce
L000091 | 
L000092 | We use standard Shamir [Sha79] ($T, N$) sharing over $R_q$: $\llbracket x \rrbracket$ denotes a degree-($T-1$) sharing, and any $T$ parties reconstruct $x$ by Lagrange interpolation while $T-1$ learn nothing. The signing key $\mathbf{s}_1$ is Shamir-shared and never reconstructed during signing.
L000093 | 
L000094 | **The summed nonce.** In the distributed profile no party holds the nonce; each contributes a share, and the effective nonce $\mathbf{y} = \sum_h \mathbf{y}_h$ is summed over the $\nu$ parties that contribute one. Because $\mathbf{y}$ is a sum of $\nu$ independent bounded terms, its per-coefficient law is a discrete Irwin-Hall law: the distribution of a sum of $\nu$ discrete uniforms, not the continuous Irwin-Hall density. We write $\mathcal{H}(\gamma_1, \nu)$ for it, keeping the name by analogy. The count $\nu$ is profile-dependent ($\nu \approx T$ signer shares for the TEE profile, $\nu = 2T - 1$ for the MPC committee; §7), and this law is more concentrated than the uniform law of the single-party nonce. This concentration is the principal distributional difference between TALUS signatures and single-party ML-DSA signatures; moving the $\mathbf{s}_2$-shaping offline adds a second, $q_s$-bounded one (the residual $\mathbf{s}_2$ channel), and both security costs are quantified in §8.
L000095 | 
L000096 | ## 2.4 Security definitions
L000097 | 
L000098 | **Definition 1 (EUF-CMA, threshold).** A $(T, N)$-threshold signature is EUF-CMA secure against static corruption if no PPT adversary that statically corrupts up to $T-1$ parties, and interacts with the honest parties over polynomially many signing sessions on adaptively chosen messages, produces a valid signature on a fresh message except with negligible probability. The adversary's view includes the full protocol transcript of every session it participates in, including any values revealed to corrupt parties before a message is chosen.
L000099 | 
L000100 | We treat static corruption throughout; adaptive corruption is left open. Definition 1 explicitly grants the adversary the pre-message transcript, so that a proof under it must handle values (such as an offline commitment) that are fixed before the message, the setting relevant to §8.
L000101 | 
L000102 | Picture OCR: [picture_p0004_02](figures/picture_p0004_02_ocr.md)
L000103 | <!-- page 0004 end -->
L000104 | 
L000105 | <!-- page 0005 start -->
L000106 | **Assumptions.** Key hiding rests on Module-LWE and unforgeability on the SelfTargetMSIS problem, the same pair underlying ML-DSA's own security [DKL$^{+18}$, KLS18, Nat24]. We state both in Appendix A. We do *not* reduce to single-party ML-DSA as a black box: the summed nonce is not ML-DSA-distributed, so such a reduction does not apply (§8).
L000107 | 
L000108 | **MPC primitives and threat model.** The distributed profile uses standard honest-majority MPC building blocks (secret-shared multiplication, opening) over $R_q$; we specify them together with the carry framework in Appendix B. The MPC profile assumes an honest majority ($N \ge 2T-1$) and provides identifiable abort on the optimistic path; EUF-CMA unforgeability is proven against malicious adversaries with well-formed key-generation outputs (§8); simulation-based transcript privacy is proven in the semi-honest model, with the malicious lift in the extended version (§11).
L000109 | 
L000110 | 3 The Boundary: Two Jobs of the Rejection Check
L000111 | 
L000112 | Threshold ML-DSA inherits a single hard constraint from FIPS-204, and every design decision in this paper is a response to it. We state it first, as one theorem, because it explains what BCC can and cannot buy, why the security analysis takes the shape it does, and where the honest limit of the construction lies.
L000113 | 
L000114 | **The rejection check does two separable jobs.** ML-DSA's middle rejection condition $\|\text{LowBits}(\mathbf{w} - c\mathbf{s}_2)\|_{\infty} < \gamma_2 - \beta$ (§2) simultaneously performs two logically distinct tasks:
L000115 | 
L000116 | 1. **correctness**: it certifies that the emitted hint recovers $w_1$, so the signature verifies under an unmodified verifier;
L000117 | 2. **secrecy**: as a rejection-sampling step it re-centres the accepted transcript so that the emitted signature is statistically *independent of* $\mathbf{s}_2$.
L000118 | 
L000119 | Any threshold scheme that emits FIPS-204 signatures must reproduce job 1. Whether it reproduces job 2 is a design choice, and it has a price.
L000120 | 
L000121 | **A nonce-only predicate can do only correctness.** The Boundary Clearance Condition of §4 is a predicate on $(\mathbf{A}, \mathbf{y})$ alone; it is blind to $\mathbf{s}_2$. It can therefore be enforced offline to certify job 1, but it cannot perform job 2, which is an operation *on* $\mathbf{s}_2$. Replacing the online $\mathbf{s}_2$-rejection by an offline BCC filter thus keeps correctness but drops the $\mathbf{s}_2$-shaping: each emitted signature then carries a residual, secret-dependent quantity.
L000122 | 
L000123 | **The two channels, both forced by the byte-exact corner.** A byte-exact threshold scheme reveals an aggregate nonce $\mathbf{y} = \sum_h \mathbf{y}_h$ that is a *sum* of bounded shares, hence Irwin-Hall rather than uniform. Write $I \approx \frac{2}{\gamma_1^2} \ln(\gamma_1/\beta)$ for the $\beta$-truncated Fisher information of that summed per-coordinate marginal about a location shift; $I > 0$ exactly because the sum is non-uniform, and $I = 0$ only when the revealed marginal is uniform (a single term, or an MPC-assembled uniform nonce). Two facts of the byte-exact threshold design, the revealed non-uniform summed nonce and BCC's dropping of the $\mathbf{s}_2$-shaping (job 2), open *two* leakage channels:
L000124 | 
L000125 | * the $\mathbf{s}_1$ channel (inherent to any summed nonce). The response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ is a location observation of $\mathbf{s}_1$ with per-coordinate information $I$; a passive, assumption-free estimator recovers $\mathbf{s}_1$ once $q_s \gtrsim 4/(I\tau)$ (§8.1, Theorem 3). At ML-DSA-65, $I = 5.74 \times 10^{-11}$ and this wall is $\approx 2^{30}$.
L000126 | * the $\mathbf{s}_2$ channel (introduced by dropping job 2). Once the online $\mathbf{s}_2$-rejection is removed, the emitted hint reveals $\mathbf{O} = r_0 + c(\mathbf{t}_0 - \mathbf{s}_2)$ with $r_0 = \text{LowBits}(\mathbf{A}\mathbf{y})$; since $\mathbf{t}_0 - \mathbf{s}_2 = \mathbf{A}\mathbf{s}_1 - \mathbf{t}_1 2^d$, recovering $\mathbf{O}$ yields $\mathbf{A}\mathbf{s}_1$, hence the key. The noise $r_0$ is the BCC-cleared low part: *uniform, with a sharp edge*. A bounded-noise estimator exploits that edge at a rate linear (not quadratic) in the noise range, giving a per-key wall $\approx 2\gamma_2$: $2^{17.5}/2^{19}/2^{19}$ at ML-DSA-44/65/87. Since $\mathbf{t}_0$ is published, $\mathbf{O}$ is directly computable from public data ($\mathbf{O} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 2^d - \alpha w_1$), so the sharp-edge observable is the actual channel, not an idealization.
L000127 | <!-- page 0005 end -->
L000128 | 
L000129 | <!-- page 0006 start -->
L000130 | The two channels are governed by *different* constants: the $\mathbf{s}_1$ wall by the nonce Fisher information $I$, the $\mathbf{s}_2$ wall by the range $2\gamma_2$ of the BCC-cleared low part (FIPS-fixed). But they are governed by a *single cause*: keeping the output byte-exact forces both a revealed summed nonce ($I > 0$) and a BCC that cannot reproduce the $\mathbf{s}_2$-shaping. Reshaping the nonce (wider or Gaussian) would relax the $\mathbf{s}_1$ side by lowering $I$, but forfeits byte-exactness and leaves the FIPS-fixed $\gamma_2$ untouched. *Two prices, one corner.*
L000131 | 
L000132 | **Theorem 1** (The FIPS-exact threshold boundary; informal). Let a threshold scheme emit FIPS-204-exact ML-DSA signatures whose revealed nonce is a sum of $\ge 2$ bounded shares (Fisher information $I > 0$). Then its per-key security is capped: the $\mathbf{s}_1$ channel alone forces $q_s \lesssim 4/(I\tau)$ ($\approx 2^{30}$ at ML-DSA-65), and if the scheme additionally omits the $\mathbf{s}_2$-output-shaping the $\mathbf{s}_2$ channel adds a per-key wall of order $\gamma_2$ ($\approx 2\gamma_2$ for the sharp-edge observable, directly computable from public data when $\mathbf{t}_0$ is published). No such scheme has $q_s$-independent unforgeability under any assumption.
L000133 | 
L000134 | **A trilemma, not a defect.** Theorem 1 says a byte-exact threshold ML-DSA cannot have all three of {FIPS-204-exact output, an efficient online phase, an uncapped/tight reduction}: it may have any two. Schemes that reveal an internally uniform nonce (Quorus [BdCE+26], Trilithium [DKLS25]) buy $I = 0$ with heavier interaction; flooding schemes (Raccoon lineage [dPKPR24]) buy it by reshaping the nonce, and are not FIPS-exact. TALUS keeps byte-exactness *and* an efficient online phase, and pays with a $q_s$-capped reduction. We regard characterising that price precisely as a contribution in its own right: an explicit attack (§8.1), an optimized upper bound whose remaining distance to the attack is an exact per-level constant we argue no black-box reduction closes (§8.2), and an honestly placed operational cap (§8.3). The rest of the paper does exactly that.
L000135 | 
L000136 | # 4 The Boundary Clearance Condition
L000137 | 
L000138 | This section defines BCC, proves that it makes the secret-dependent rejection check redundant, and records its acceptance rate. The per-coefficient geometry is the Dilithium hint-correctness lemma; the contribution is the observation that the resulting condition is key- and message-independent, hence enforceable offline, and that enforcing it lets a threshold scheme delete the distributed $\mathbf{s}_2$ computation rather than perform it.
L000139 | 
L000140 | ## 4.1 Definition
L000141 | 
L000142 | **Definition 2** (Boundary Clearance Condition). Fix public $\mathbf{A}$ and a nonce $\mathbf{y}$, and let $r_0 = \text{LowBits}(\mathbf{A}\mathbf{y}, \alpha)$. The nonce satisfies BCC if
L000143 | 
L000144 | $$
L000145 | \|(r_0)_j\|_{\infty} < \gamma_2 - \beta \quad \text{for every coefficient } j, \quad \beta = \tau\eta.
L000146 | $$
L000147 | 
L000148 | BCC is a predicate on $(\mathbf{A}, \mathbf{y})$ alone: it does not depend on the secret key $(\mathbf{s}_1, \mathbf{s}_2, \mathbf{t}_0)$ or on the message $\mu$. This is the property that makes it useful, and we return to it in §4.3.
L000149 | 
L000150 | ## 4.2 Redundancy of the secret-dependent check
L000151 | 
L000152 | The middle rejection condition of (1) is $\|r_0 - c\mathbf{s}_2\|_{\infty} < \gamma_2 - \beta$, equivalently $\text{HighBits}(\mathbf{w} - c\mathbf{s}_2) = \text{HighBits}(\mathbf{w}) = w_1$. The following is the standard Dilithium hint-correctness lemma [DKL+18, Nat24], restated for our use.
L000153 | 
L000154 | **Lemma 1** (Clearance implies invariance). Let $\mathbf{w} = \mathbf{A}\mathbf{y}$ and $r_0 = \text{LowBits}(\mathbf{w}, \alpha)$. If $\|(r_0)_j\|_{\infty} < \gamma_2 - \beta$ for all $j$, then for every admissible challenge $c$ (with $\tau$ nonzero $\pm 1$ coefficients) and every secret with $\|\mathbf{s}_2\|_{\infty} \le \eta$,
L000155 | 
L000156 | $$
L000157 | \text{HighBits}(\mathbf{w} - c\mathbf{s}_2, \alpha) = \text{HighBits}(\mathbf{w}, \alpha).
L000158 | $$
L000159 | <!-- page 0006 end -->
L000160 | 
L000161 | <!-- page 0007 start -->
L000162 | *Proof.* Coefficient-wise, $\|cs_2\|_{\infty} \le \tau\eta = \beta$, so each coefficient of $cs_2$ moves the corresponding coefficient of $\mathbf{w}$ by at most $\beta$. Under BCC the low part $(r_0)_j$ is more than $\beta$ from either stripe boundary $\pm\gamma_2$, so adding a shift of magnitude $\le \beta$ cannot cross a boundary; the high part is unchanged. This is exactly the argument by which the Dilithium hint is correct; we use it in the opposite direction, to certify when the low-bits check is automatically satisfied. $\square$
L000163 | 
L000164 | **Corollary 1** (The $s_2$-check is redundant under BCC). For any BCC-passing nonce, $\text{HighBits}(\mathbf{w} - cs_2) = w_1$ for every admissible $c, s_2$ (Lemma 1), equivalently $\|r_0 - cs_2\|_{\infty} < \gamma_2$. A scheme that signs only with BCC-passing nonces therefore substitutes BCC for this middle rejection condition and never evaluates it, and $s_2$ affects neither the high bits $w_1$, the challenge $c = \text{H}(\mu\|w_1)$, nor the response $\mathbf{z} = \mathbf{y} + cs_1$. This is not the ML-DSA norm condition $\|r_0 - cs_2\|_{\infty} < \gamma_2 - \beta$: TALUS's middle accept-region is a $cs_2$-shifted variant of ML-DSA's, accepting a thin $\beta$-shell that ML-DSA rejects and rejecting one it accepts; this shell is the source of the residual $s_2$-channel of §8. BCC removes only this middle check; $s_2$ still enters the online hint-weight rejection.
L000165 | 
L000166 | Corollary 1 is what removes $s_2$ from the online protocol: the one rejection condition that a threshold scheme would otherwise evaluate on secret shares is, on the BCC-passing subset, satisfied unconditionally. This redundancy concerns the online computation of $s_2$, which BCC removes; it is not a claim of $s_2$-secrecy for the emitted signature. The hint still carries a residual $s_2$-dependence, a $q_s$-bounded leakage channel accounted for in §8. Thus BCC provides hint-correctness, not $s_2$-independence of the output.
L000167 | 
L000168 | ## 4.3 Key- and message-independence, and where the value lies
L000169 | 
L000170 | BCC depends only on $\mathbf{A}\mathbf{y}$. Both inputs are independent of the long-term secret: $\mathbf{A}$ is public, and $\mathbf{y}$ is a fresh ephemeral nonce, uncorrelated with $(s_1, s_2)$. Hence the BCC bit reveals nothing about the key, and, being independent of $\mu$, can be evaluated before any message is known. This is what lets BCC filtering run in preprocessing. We emphasize that $\mathbf{y}$ itself is secret; it is BCC's independence from the key and message, not any publicity of $\mathbf{y}$, that makes it a sound offline filter.
L000171 | 
L000172 | **BCC is a predicate on the aggregate, evaluated privately.** A point that matters in the distributed profile: BCC is a predicate on the aggregate nonce $\mathbf{y} = \sum_h \mathbf{y}_h$, not on any party's individual share. It is not, and cannot be, checked per-party: $r_0 = \text{LowBits}(\mathbf{A}\mathbf{y})$ is a non-linear function of $\mathbf{y}$, so BCC($\mathbf{y}_h$) says nothing about BCC($\sum_h \mathbf{y}_h$). Since no party holds $\mathbf{y}$, and $\mathbf{y}$ is not known ahead of time, offline BCC filtering must be a privacy-preserving secure computation of the aggregate BCC bit on shares, revealing only the single (key-independent) pass/fail bit and never $\mathbf{y}$, $\mathbf{w}$, or $r_0$. This is precisely what the Carry Elimination Framework provides (§5); the enclave profile instead evaluates the same predicate on the aggregate held in the clear inside the enclave (§6).
L000173 | 
L000174 | **No single-party incentive.** BCC offers no cost benefit to a single signer: there the $r_0$-check is a local, essentially free comparison, so pre-selecting nonces to avoid it only wastes the $\approx 3\times$ oversampling below. The value is intrinsic to the threshold setting, where that same check costs a distributed, multi-round MPC on $s_2$. Offline nonce selection for single-party Dilithium has been studied [YLW25], but it filters the key at key generation for a different rejection condition and changes the key distribution; BCC filters nonces, keeps the exact FIPS-204 nonce range $\gamma_1$ and the key distribution, and eliminates the $s_2$ computation. This asymmetry (value only under threshold) is the reason the observation has been available yet unused.
L000175 | 
L000176 | ## 4.4 Acceptance rate
L000177 | 
L000178 | **Proposition 1 (BCC rate).** For a uniform single-coefficient low part, $\text{Pr}[|(r_0)_j| < \gamma_2 - \beta] = 1 - \beta/\gamma_2$, and over $n_k$ independent coefficients the BCC acceptance probability is $p_{\text{BCC}} = (1 - \beta/\gamma_2)^{n_k}$.
L000179 | <!-- page 0007 end -->
L000180 | 
L000181 | <!-- page 0008 start -->
L000182 | **Algorithm 1** Protocol overview: TALUS signing lifecycle (MPC profile; TEE differences noted).
L000183 | 
L000184 | **Phase 0 — Key generation** (once per key; DKG details in the extended version)
L000185 | 1: dealer-free DKG $\to$ Shamir shares $\llbracket \mathbf{s}_1 \rrbracket, \llbracket \mathbf{s}_2 \rrbracket$; publish $\mathbf{pk} = (\rho, \mathbf{t}_1, \mathbf{t}_0)$ with $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$
L000186 | 
L000187 | **Phase 1 — Preprocess** (offline, repeated; Alg. 3–4)
L000188 | 2: nonce DKG: each committee member $h$ samples $\hat{\mathbf{y}}_h$; Shamir shares sent to all $N$ parties give $\llbracket \mathbf{y} \rrbracket$
L000189 | 3: each $h$: $\hat{\mathbf{w}}_h \leftarrow \mathbf{A}\hat{\mathbf{y}}_h$; $(w_{1,h}, r_{0,h}) \leftarrow \text{Decompose}(\hat{\mathbf{w}}_h, \alpha)$
L000190 | 4: CEF (Alg. 4): full-stripe masked broadcast of low parts $\to$ carry $\kappa$; combine with shared high parts $\to w_1 = \text{HighBits}(\mathbf{A}\mathbf{y})$, exact $\triangleright \mathbf{y}, r_0$ never opened
L000191 | 5: BCC filter: on shares, check $\|(r_0)_j\|_\infty < \gamma_2 - \beta$; open one bit; discard if fail ($\approx 69\%$ at level 3; §4)
L000192 | 6: [TEE] enclave holds $\mathbf{y}$ in the clear; computes $w_1$ and BCC directly
L000193 | 7: commit: $\mathbf{com} \leftarrow \text{H}(w_1 \| r)$; pool $(w_1, \mathbf{com}, r, \{\hat{\mathbf{y}}_i\}_{i \in [N]})$
L000194 | 
L000195 | **Phase 2 — Sign**($\mu$) (online; Alg. 2)
L000196 | 8: [MPC] Round 1: open $\mathbf{com}$; all learn $w_1$
L000197 | 9: all signers: $c \leftarrow \text{SampleInBall}(\text{H}(\mu \| w_1))$
L000198 | 10: Round 2: each signer $h$ sends $\mathbf{z}_h \leftarrow \hat{\mathbf{y}}_h + c \cdot \mathbf{s}_{1,h}$
L000199 | 11: coordinator: $\mathbf{z} \leftarrow \sum_h \lambda_h \mathbf{z}_h$; $\mathbf{h} \leftarrow \text{MakeHint}(\dots)$; verify; emit $\sigma = (c, \mathbf{z}, \mathbf{h})$
L000200 | 12: [TEE] Rounds 1–2 collapse: enclave releases $w_1$ and aggregates $\mathbf{z}$ internally; only accepted $\sigma$ leaves
L000201 | 
L000202 | Numerically $p_{\text{BCC}} = 31.7\%$ at ML-DSA-65, and $43.2\% / 39.1\%$ at levels 2 / 5, matching a Monte-Carlo estimate to within 0.3%. A usable nonce is therefore found after $1/p_{\text{BCC}} \approx 3.15$ offline trials at level 3. These are offline nonce trials, done before any message is known; they are not online interaction rounds, a distinction we keep throughout (the online round count is stated separately in §6–§7).
L000203 | 
L000204 | # 5 Carry Elimination
L000205 | 
L000206 | BCC removes the $\mathbf{s}_2$ computation, but the parties still need the commitment $w_1 = \text{HighBits}(\mathbf{A}\mathbf{y})$ to form the challenge $c = \text{H}(\mu \| w_1)$. In the distributed profile no party holds $\mathbf{y}$, so $w_1$ must be computed on secret shares. This section gives that computation, the Carry Elimination Framework (CEF), and shows that some form of carry resolution is unavoidable. We begin with a protocol overview that ties together the full signing lifecycle (detailed in the subsections that follow and in the algorithms of Appendix B).
L000207 | 
L000208 | ## 5.1 What is easy and what is hard
L000209 | 
L000210 | The public matrix $\mathbf{A} = \text{ExpandA}(\rho)$ is derived from the public $\rho$, so it is known to all parties (and is injective with overwhelming probability over $\rho$; see Appendix E). Consequently $\mathbf{w} = \mathbf{A}\mathbf{y} = \mathbf{A} \sum_h \mathbf{y}_h = \sum_h \mathbf{A}\mathbf{y}_h$ is linear in the shares: each party locally forms $\mathbf{A}\mathbf{y}_h$, and the additive combination gives a sharing $\llbracket \mathbf{w} \rrbracket$ of the aggregate with no interaction. What is not linear is $\text{Decompose}(\mathbf{w})$: $\text{HighBits}$ does not distribute over the sum,
L000211 | 
L000212 | $$
L000213 | \sum_h \text{HighBits}(\mathbf{A}\mathbf{y}_h) \neq \text{HighBits}(\sum_h \mathbf{A}\mathbf{y}_h)
L000214 | $$
L000215 | 
L000216 | in general, because the low parts $\text{LowBits}(\mathbf{A}\mathbf{y}_h)$ can sum past a stripe boundary and carry into the high part. Resolving that carry on shares, without revealing the low sum, is the technical core.
L000217 | 
L000218 | **Proposition 2** (Carry-privacy). Revealing the aggregate low part $\sum_h \text{LowBits}(\mathbf{A}\mathbf{y}_h)$ mod $\alpha$ (equivalently the exact $r_0$) is unsafe: from a single signature it yields a noise-free lattice sample, from which $\mathbf{s}_1$ is recovered by linear algebra. Hence the low sum must never be opened in the
L000219 | <!-- page 0008 end -->
L000220 | 
L000221 | <!-- page 0009 start -->
L000222 | clear. CEF instead opens only a full-stripe-masked low sum $B = \sum_h (r_{0,h} + \rho_h)$, each $\rho_h$ drawn uniformly on the whole stripe $[0, \alpha)$, so that $B \bmod \alpha$ is a one-time pad and the opening leaks nothing about $r_0$ beyond the unmasked coarse quotient $\lfloor B/\alpha \rfloor$; only the key-independent stripe-carry, modulus-wrap, and FIPS boundary bits are then extracted (on shares, never opened). That residual quotient has committee-independent per-key wall $\ge 2^{28.2}$ across levels $(2^{28.2}/2^{30.8}/2^{30.5})$, above the $\mathbf{s}_1$ wall, hence non-binding (§8, Appendix B); we disclose it rather than treat it as zero.
L000223 | 
L000224 | ## 5.2 The framework
L000225 | 
L000226 | A modulus identity of ML-DSA makes the carry cheap. Because $q-1$ is an exact multiple of the stripe width ($q = m\alpha + 1$), the high part takes one of $m = (q-1)/\alpha$ values ($m = 16$ at levels 3 and 5; $m = 44$ at level 2, handled by parameterizing the reduction). With the full-stripe masks of Proposition 2 the masked low sum can wrap several stripes, so the secure carry is $\lceil \log_2 |C| \rceil + 1$ bits per coefficient (how many stripe boundaries the masked sum crossed) rather than the single bit a magnitude-bounded mask would give; this widening is exactly what makes the mask a true one-time pad while keeping $w_1$ byte-exact. CEF computes, on shares:
L000227 | 
L000228 | 1. the shared low-sum in carry-save form, without opening it;
L000229 | 2. the aggregate stripe carry and modulus-wrap (the multi-bit $\kappa^\rho$, the sub-stripe borrow $b$, and the mod-$q$ wrap count $k$; Appendix B) by secure comparisons on the shares;
L000230 | 3. the FIPS round-to-nearest centering bit $\delta$ for the centered representative, and combines them to obtain $\llbracket w_1 \rrbracket = \mathbf{HighBits}(\mathbf{Ay})$ on shares. The round and communication cost is $O(\log N)$ per signature and is confined to preprocessing; the full protocol, including the $T=2$ specialization and the $m=44$ case, is in Appendix B.
L000231 | 
L000232 | **BCC is a by-product of the same computation.** Once CEF has produced $\llbracket w_1 \rrbracket$, the low part follows linearly: $\llbracket r_0 \rrbracket = \llbracket \mathbf{w} \rrbracket - \alpha \cdot \llbracket w_1 \rrbracket$. The aggregate BCC bit is then the conjunction $\bigwedge_j [|(r_0)_j| < \gamma_2 - \beta]$, evaluated by the same secret-shared comparisons; only that single (key-independent) bit is opened, and a failing candidate is discarded. Thus one carry resolution yields both the commitment $w_1$ (used online) and the offline BCC filter; the exact low sum and $\mathbf{y}$ are never opened in the clear. Only the masked (fuzzy) $r_0$ is, per Proposition 2, and the full product $\mathbf{w}$ is never reconstructed. Because the opened bit is key-independent it leaks nothing about the key per candidate; the residual information from which candidates fail, accumulated over many signatures, is exactly the $q_s$-bounded regime of §8 and is capped by the mandatory key rotation.
L000233 | 
L000234 | ## 5.3 Unavoidability
L000235 | 
L000236 | CEF adds an offline carry resolution; the following says no FIPS-compatible scheme can avoid some such step by a one-round homomorphic shortcut. We state it here and prove it in Appendix E.
L000237 | 
L000238 | **Theorem 2 (Carry resolution is necessary; informal).** There is no one-round protocol in the plaintext linear-aggregation model (parties broadcast a linear image $\varphi(\mathbf{y}_h)$ and everyone computes $w_1$ from $\sum_h \varphi(\mathbf{y}_h)$ by a public map, with no trusted reconstruction, no extra rounds, and no rejection) that computes $w_1 = \mathbf{HighBits}(\mathbf{Ay})$ while hiding $\mathbf{y}$. Any FIPS-compatible lattice threshold scheme must therefore use one of: trusted/enclave or MPC reconstruction of the high bits, extra interaction, or a rejection step.
L000239 | 
L000240 | The mechanism is that $\mathbf{HighBits}$ is not a homomorphism (a fact we attribute to [CS19, PMS26]); the impossibility is a formalization of this folklore at the scope the result needs, not a claim that the non-homomorphism is new. It is unconditional for a wide nonce, and holds with overwhelming probability for ML-DSA's boxed nonce under a mild expansion hypothesis (Appendix E).
L000241 | 
L000242 | # 6 TALUS-TEE
L000243 | 
L000244 | The TEE profile establishes the one-round online phase using a trusted execution environment as the trust anchor, for any $T$-of-$N$ and with no honest-majority requirement.
L000245 | <!-- page 0009 end -->
L000246 | 
L000247 | <!-- page 0010 start -->
L000248 | **Protocol.** In preprocessing, an enclave coordinator receives the parties' nonce shares, forms the aggregate nonce $\mathbf{y}$ internally, computes $w_1$ and checks BCC directly (with $\mathbf{y}$ in cleartext inside the enclave), and discards nonces that fail BCC. It thereby holds a pool of BCC-passing nonces with their $w_1$. To sign $\mu$: the enclave releases $w_1$, the parties compute $c = \text{H}(\mu \| w_1)$ and broadcast $\mathbf{z}_h = \mathbf{y}_h + c\mathbf{s}_{1,h}$, and the enclave aggregates $\mathbf{z}$, forms the hint, verifies, and emits $\sigma$ only if verification passes. This is a single online broadcast round.
L000249 | 
L000250 | **Cost and guarantees.** Online latency is one round; measured single-box compute $\approx 1.5$ ms at ML-DSA-65, $T = 3$ (§10). Because BCC is enforced offline, the $r_0$ check never fires online; a first signing attempt succeeds with probability $\approx 99.6\%$ at ML-DSA-65 (measured over 12,645 attempts, Appendix H; $\approx 98.0\%$ / $99.2\%$ at levels 2 / 5). The residual comes *entirely* from ML-DSA's message-dependent hint-weight check: across our $\approx 33,000$ measured attempts the $\mathbf{z}$-norm check never fired, the summed nonce being concentrated well inside the norm bound (the same Irwin-Hall concentration quantified in §8). Neither residual can be pre-filtered offline, so the online phase is one round per attempt with expected $\approx 1.004$ attempts at level 3, not a guaranteed single pass.
L000251 | 
L000252 | **Trust and security.** The enclave is the coordinator; the $\mathbf{z}_h$, the aggregate, and the norm check are enclave-internal, and only an accepted $\sigma$ leaves. An adversary corrupting up to $T-1$ signers (not the enclave) never observes an aggregate or a rejected $\mathbf{z}$; its view is $w_1$ and $\sigma$, simulatable from $(\mathbf{pk}, \sigma)$ up to the $q_s$-bounded channels of §8; for a coalition of signers, subtracting its own contributions from $\sigma$'s response reduces the summed nonce to the conditional residual of the insider regime in Appendix D (and the emitted $\sigma$ carries the summed nonce, so Theorem 3 and the rotation cap apply to the TEE profile as well). The enclave must be trusted for both confidentiality and integrity: it holds the aggregate nonce $\mathbf{y}$ and aggregates $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$, so a confidentiality breach alone recovers $\mathbf{s}_1 = c^{-1}(\mathbf{z} - \mathbf{y})$ by a single linear solve (a full key compromise, not a reduction to Module-LWE), and an integrity breach can violate the $w_1$-after-$\mu$ ordering or the verify-before-emit guard. The TEE profile thus rests on the enclave assumption plus the standard assumptions of §8; under those, unforgeability follows from the $q_s$-bounded reduction of Theorem 4.
L000253 | 
L000254 | # 7 TALUS-MPC
L000255 | 
L000256 | The distributed profile removes the enclave. No party holds the nonce, so $w_1$ is computed on shares by CEF and BCC is filtered on shares; the online phase is two rounds. This section gives the structure, the principle that determines the round count, and the closure conditions for malicious security.
L000257 | 
L000258 | ## 7.1 Compute offline, reveal online
L000259 | 
L000260 | The challenge $c = \text{SampleInBall}(\text{H}(\mu \| w_1))$ needs both $\mu$ (online) and $w_1$. Crucially, *computing* $w_1 = \text{HighBits}(\mathbf{Ay})$ is message-independent and is done offline (by CEF, on shares); only *revealing* $w_1$ is timing-sensitive. This split is the whole design.
L000261 | 
L000262 | **What must stay hidden.** Since $\mathbf{A}$ is injective, $\mathbf{w} = \mathbf{Ay}$ determines $\mathbf{y}$; revealing $\mathbf{w}$ would reveal $\mathbf{y}$, and with the released $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ that gives $\mathbf{s}_1$. So the full product $\mathbf{w}$ and its low part $r_0$ are *never* opened; only the massively lossy high part $w_1 = \text{HighBits}(\mathbf{w})$ is released (and only online). CEF's job is exactly to extract the shared $\llbracket w_1 \rrbracket$ from the shared $\llbracket \mathbf{w} \rrbracket$ without ever reconstructing $\mathbf{w}$ or $r_0$ (§5).
L000263 | 
L000264 | **Offline.** Parties run a nonce DKG to obtain $\llbracket \mathbf{y} \rrbracket$ (each party $h$'s free term is $\hat{\mathbf{y}}_h$; we write $\mathbf{y}_h$ when the hat is clear from context) and locally form $\llbracket \mathbf{w} \rrbracket = \sum_h \mathbf{A}\hat{\mathbf{y}}_h$; CEF resolves the carry on shares by masked broadcast: each party masks its low part with a mask $\rho_h$ drawn uniformly on the full stripe $[0, \alpha)$, and the masked aggregate low part $B = \sum_h (r_{0,h} + \rho_h)$ is opened. Because each
L000265 | <!-- page 0010 end -->
L000266 | 
L000267 | <!-- page 0011 start -->
L000268 | Leo Kao, Raymond Chang
L000269 | <!-- page 0011 end -->
L000270 | 
L000271 | <!-- page 0012 start -->
L000272 | collapsing the reveal into the single online round, whereas the MPC profile has no such trusted party and must run the commit-then-open across the two rounds. In both profiles $w_1$ is revealed only after $\mu$; what the enclave saves is the extra online round the distributed open would otherwise cost. TALUS-MPC adopts the two-round ordering: keeping the headline standard-assumption is worth one online round. The one-round MPC variant (secure only under a one-more lattice assumption, in the manner of FROST [KG21] under OMDL [BCK+22]) is not pursued here, as its required structure conflicts with FIPS-exactness and arbitrary $N$.
L000273 | 
L000274 | ## 7.3 Honest majority is for the carry, not the round count
L000275 | 
L000276 | CEF is a non-linear computation on shares and requires an honest majority; the linear online reconstruction of $\mathbf{z}$ tolerates $T-1$ corruptions. These are independent axes: the two-round ordering fixes the *assumption* (removes the one-more requirement), while honest majority is what makes the on-shares $w_1$ computation possible at all. To place the honest-majority guarantee correctly, CEF is run over a committee of $\ge 2T-1$ parties, so a corrupt minority is a minority *within the committee*, decoupled from the size-$T$ online signing quorum. The nonce is carried in two coexisting representations from the same committee polynomials: an additive form over the committee (for the offline $w_1$) and a degree-$(T-1)$ Shamir form (for the online $\mathbf{z}$), which are numerically equal by linearity of Shamir interpolation ($\sum_h g_h(0)$ is reconstructed from the shares $\{\sum_h g_h(i)\}$). Because the committee's nonce polynomials are evaluated at all $N$ points (Alg. 3), any $T$ of the $N$ parties hold both a nonce share and a key share at their evaluation point, so the $T$-of-$N$ signing threshold is unchanged; the requirement added is offline liveness of the committee.
L000277 | 
L000278 | ## 7.4 Communication model and identifiable abort
L000279 | 
L000280 | The round counts above are stated in the standard threshold-signature model of one broadcast per round, as in FROST [KG21]. We do *not* require a heavyweight Byzantine broadcast channel: the parties communicate through an *untrusted* aggregator (coordinator), exactly the FROST topology. An untrusted aggregator could try to equivocate (send different $w_1$ to different signers, so they compute different $c$), but the offline *hiding-and-binding commitment* to $w_1$ binds it to a single value, so a divergent opening is detected (a lightweight echo of the opened value across signers suffices for delivery agreement; a full Byzantine broadcast is not needed). The same commitment removes the rushing/adaptive-$c$ concern (§7.5). A wrong aggregate $\mathbf{z}$ fails the pre-emission verification, so the coordinator cannot substitute a bad signature; note, however, that self-verification blocks a *forged* signature but not the coordinator-triggered Blame attack, which is the dominant malicious break and is closed separately in §7.5.
L000281 | 
L000282 | **Identifiable abort.** On the optimistic (fault-free) path, identifiable abort costs *no extra online round*: attribution rides on the authenticated/committed messages already sent in the two rounds. Only when a fault is detected does a *Blame subprotocol* run, adding a round on that path alone. Crucially, Blame attributes faults from the *authenticated offline transcript*, before the online round, and must never open a post-$\mathbf{z}$ nonce; otherwise it becomes the key-recovery of §7.5. Offline faults (bad preprocessing contributions) are attributable this way. A purely online fault, a signer sending a malformed $\mathbf{z}_h$, is the residual case: since a public per-party check would require publishing $\mathbf{A}_{y_h}$ (which must stay hidden), attributing it needs a per-party verifiable-$\mathbf{z}_h$ proof; we defer that component, and the complete identifiable-abort treatment, to the extended version. A broadcast-style agreement may be needed for dispute resolution inside Blame, but only on that failure path, never in the optimistic two rounds.
L000283 | 
L000284 | ## 7.5 Malicious model: the closure conditions
L000285 | 
L000286 | EUF-CMA unforgeability is proven against malicious adversaries with well-formed key-generation outputs (§8, Remark 1); simulation-based transcript privacy is proven in the semi-honest model
L000287 | <!-- page 0012 end -->
L000288 | 
L000289 | <!-- page 0013 start -->
L000290 | (Proposition 3). Identifiable abort on the optimistic path is provided as above; the simulation-based malicious lift, including online malformed-$\mathbf{z}_h$ attribution, is deferred to the extended version. We state here the protocol mechanisms it requires, because they determine the construction. Every catastrophic malicious break we are aware of has the same shape: two individually key-independent revealed values whose *join* determines the key. Each is closed by a standard identifiable-abort or threshold technique that severs one of the two reveals:
L000291 | 
L000292 | * **Post-$\mathbf{z}$ nonce reveal.** A coordinator holding $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ that could also trigger a Blame opening $\mathbf{y}$ would recover $\mathbf{s}_1 = c^{-1}(\mathbf{z} - \mathbf{y})$. Closure: attribute preprocessing faults *before* the online round, via authenticated offline transcripts, so Blame never opens a post-$\mathbf{z}$ nonce.
L000293 | * **Round-1 reveal binding.** A bare open of $w_1$ is rushing-steerable, which would restore adversary-chosen $c$ and re-introduce the one-more setting. Closure: an offline hiding-and-binding commitment to the $w_1$-shares, opened online; this costs no extra online round, since $w_1$ is message-independent.
L000294 | * **CEF integrity and key generation.** CEF uses authenticated (rather than plain preprocessing-based) multiplication; key generation is a dealer-free DKG whose only public lattice output is $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ (an MLWE sample, hence hiding) and *never* a per-party $\mathbf{A}\mathbf{s}_{1,h}$: that is a bare, error-free lattice image, and since $\mathbf{A}$ has full column rank at ML-DSA's dimensions its left-inversion would expose the share $\mathbf{s}_{1,h}$. Short-share well-formedness is therefore proved in zero knowledge rather than by a Feldman $\mathbf{A}\mathbf{s}_{1,h}$ commitment. Such a DKG is realizable in the manner of Quorus [BdCE+26]; not publishing the non-hiding image closes the passive-share-recovery route by construction, while the rogue-contribution and rogue-key routes are closed subject to the deferred UC composition; its full instantiation is developed in the extended version.
L000295 | 
L000296 | Because the committee fix increases the number of parties touching the sensitive computation, the Blame closure is applied first. With the full set in place, we expect malicious security in the $q_s$-bounded regime forced by §8; the mechanisms are recorded in Appendix G, and the complete simulation-based proof is deferred to the extended version, which we do not claim here.
L000297 | 
L000298 | # 8 Security
L000299 | 
L000300 | We instantiate the boundary of §3 against ML-DSA's own assumptions. Treating single-party ML-DSA as a black box is not available to us: the summed (Irwin-Hall) nonce is not ML-DSA-distributed, so a uniform-nonce oracle reduction does not apply. We give a concrete lower-bound attack, an optimized upper bound together with the exact proof-attack gap, the resulting cap, and the privacy accounting.
L000301 | 
L000302 | ## 8.1 A passive key-recovery attack
L000303 | 
L000304 | The revealed nonce is a sum of $\ge 2$ bounded shares, so its per-coordinate marginal is non-uniform, carrying $\beta$-truncated Fisher information $I > 0$ about a location shift (§3); the response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ is exactly such a shifted observation of $\mathbf{s}_1$.
L000305 | 
L000306 | **Theorem 3** (FIPS-exact revealed-sum-nonce lower bound). Let a threshold ML-DSA scheme emit FIPS-204-exact signatures whose revealed nonce is a sum of $\ge 2$ independent bounded shares, with per-coefficient nonce density $f$ of Fisher information $I = \int (f'/f)^2 f > 0$ ($I = 0$ iff the revealed marginal is uniform). Then a passive, assumption-free estimator recovers $\mathbf{s}_1$ from the signatures of a single key once $q_s \gtrsim 4/(I\tau)$, with $\tau$ the challenge weight. Consequently no such scheme has $q_s$-independent EUF-CMA under any assumption.
L000307 | 
L000308 | *Proof sketch.* The $\tau$ coordinates touched by $c$ give location observations of $\mathbf{s}_1$ through $\mathbf{z}$; the challenges are independent random-oracle outputs, so Fisher information accumulates linearly, $J = I\tau q_s \cdot \mathbf{Id}$. The estimator is *concrete*, not merely a converse. The poly-time linear solve $\hat{\mathbf{s}}_1 = (\sum_i \mathbf{C}_i^\top \mathbf{C}_i)^{-1} \sum_i \mathbf{C}_i^\top \mathbf{z}_i$ (with $\mathbf{C}_i$ the matrix of $c_i$) has per-coordinate signal gain $g \approx 0.9992$ (exactly 0 when $T = 1$, recovering single-party ML-DSA) and already recovers $\mathbf{s}_1$ at $q_s \approx 2^{31.8}$; the maximum-likelihood estimator, which additionally exploits the density's sharp edge, reaches
L000309 | <!-- page 0013 end -->
L000310 | 
L000311 | <!-- page 0014 start -->
L000312 | the tighter $\approx 2^{30.4}$ wall quoted below. Both are efficient and use only public signatures; their construction, gains, and walls are in Appendix C. $\square$
L000313 | 
L000314 | At ML-DSA-65, $I = 5.74 \times 10^{-11}$ and the wall is $q_s \approx 2^{30}$; across levels it is $2^{26.8}/2^{30.4}/2^{30.0}$ (ML-DSA-44/65/87; the two-share case $\nu=2$, with the share-count sweep in Appendix C). Two points, both in Appendix C. First, the wall $4/(I\tau)$ is *parameter-specific*: widening or reshaping the nonce pushes it out, but that departs from ML-DSA's fixed $\gamma_1$, so TALUS's only lever is the cap of §8.3. Second, the attack degrades *linearly* in $q_s$ with the sharp wall at $4/(I\tau)$; the $\sqrt{q_s}$ rate elsewhere is a feature of the security *proof's* change-of-measure bookkeeping (§8.2), not of the attack.
L000315 | 
L000316 | **Placement.** Theorem 3 separates TALUS from schemes that reveal an internally *uniform* nonce (Quorus [BdCE$^+$26], Trilithium [DKLS25]), which have $I = 0$ and escape the bound at the cost of heavier interaction, and from Raccoon-lineage flooding [dPKPR24], which escapes by reshaping the nonce and is not FIPS-exact. TALUS accepts the bound and delimits it operationally.
L000317 | 
L000318 | ## 8.2 An upper bound, and the proof-attack gap
L000319 | 
L000320 | Because $w_1$ is committed offline and opened only after $\mu$ (§7.2), there is no pre-message reveal an adversary could pin, and unforgeability reduces to Module-LWE (key hiding) and SelfTargetMSIS, with no one-more assumption. The Irwin-Hall nonce is discharged not by statistical distance (which saturates once the outputs are distinguishable) but by a *box-restricted* Rényi change of measure, and the forgery is extracted directly as a SelfTargetMSIS witness in the Dilithium manner, with no forking (Appendix D).
L000321 | 
L000322 | **Theorem 4 (EUF-CMA, TALUS).** In the random-oracle model, TALUS-TEE and two-round TALUS-MPC are EUF-CMA (Definition 1) in the sequential/bounded-concurrency setting under Module-LWE and SelfTargetMSIS, via the reduction of Appendix D, for $q_s \le Q_{\text{cap}}$ (§8.3), with the per-view certificate of that appendix (full-strength for the external view; insider views are weaker, below).
L000323 | 
L000324 | Since Definition 1 permits arbitrary adversary behaviour, the theorem covers malicious adversaries with well-formed (extractable) key-generation outputs: each game transition operates on honest-party randomness, from which the corrupt contributions factor out as known shifts (Remark 1; in the MPC profile honest-majority interpolation provides the extraction, with the DKG instantiation deferred). The insider ceiling $\lambda/m$ is the operative bound for a corrupt minority knowing $t$ nonce shares ($m = \nu - t$ honest); the MPC coordinator's rejected-response view is bounded separately (Appendix D).
L000325 | 
L000326 | On the acceptance box the summed-nonce density is bounded below, so the per-query divergence is soft (second order in the shift $\mathcal{O}(s_1)$) and every Rényi order is finite; optimizing the order gives the clean certificate $\lambda_{\text{prov}}(q_s) = \lambda(1 - \sqrt{q_s/Q_{\text{max}}})^2$, essentially full at $q_s=1$ and vacating at $Q_{\text{max}}$ (Appendix D, Theorem 6). At each level's operational cap this certifies $\approx 114-118$ bits for the external view over the deployed share counts ($\approx 112/118/121$ at the $\nu=3$ reference $q_s=2^{14}$ of Table 3). The box argument needs the nonce support to overhang the acceptance window; an *insider* who knows $t$ shares (an MPC committee member, or a coalition of TEE signers) can retract it inside the window, where the argument caps the certificate at $\lambda/m$ ($m = \nu - t$ unknown honest shares): for an MPC corrupt minority $m = T$, i.e. 64 bits at $T=2$ and about 42.7 at $T=3$, while a TEE coalition of $T-1$ signers reaches $m=1$, where the argument certifies nothing. No insider attack below the operational cap is known, and a tight insider bound is left open. The residual $[Q_{\text{max}}, \text{attack wall}]$ interval is characterized exactly (Corollary 2): its width is the $\lambda$-versus-$H(\mathbf{s}_1)$ gap $2n_\ell\sigma^2/(\lambda \ln 2)$, a per-level constant, and closing it to the attack wall ($\approx 2^{30}$ at ML-DSA-65) would need a third leakage-hardness assumption equal to the attack itself. We do not claim a tight reduction to the attack wall; that barrier, and full concurrency (open, as for FROST without its binding factor), are left to the extended version.
L000327 | <!-- page 0014 end -->
L000328 | 
L000329 | <!-- page 0015 start -->
L000330 | ## 8.3 The signing-lifetime cap, by key rotation
L000331 | 
L000332 | Theorem 3 makes a per-key signing cap mandatory. We set it at $Q_{\text{cap}} \approx 2^{13}/2^{14.5}/2^{15}$ ($\approx 8\text{k}/23\text{k}/33\text{k}$ signatures per key) at ML-DSA-44/65/87. The binding constraint is not the $\mathbf{s}_1$ side: the optimized reduction of §8.2 stays informative up to $Q_{\text{max}} \approx 2^{21.8}/2^{23.4}/2^{24.4}$ and still certifies $\approx 114-118$ bits at the cap for the external view. It is the $\mathbf{s}_2$ channel below, whose idealized wall $\approx 2\gamma_2 = 2^{17.5}/2^{19}/2^{19}$ is the smallest in the accounting: the cap sits $\ge 4$ bits under it at every level. Because that wall is an idealized (sharp-edge) estimate, proven no smaller but not proven attained, we keep the margin and present the cap as follows: below $Q_{\text{cap}}$, the external-view certificate of §8.2 is proven and every disclosed channel is $\ge 4$ bits from its nearest wall; between $Q_{\text{cap}}$ and the attack walls no attack is known, and we disclose that interval as such rather than claim it as proven security.
L000333 | 
L000334 | The cap is discharged by key rotation, not by proactive share-refresh, and the distinction is load-bearing. The $\mathbf{s}_1$ leak is about the fixed secret under a fixed public key: the Fisher clock $J = I\tau q_s$ accumulates over every signature ever emitted under that $\mathbf{pk}$. Re-randomising the sharing without changing $\mathbf{pk}$ (proactive refresh, which resists a mobile adversary) keeps $\mathbf{s}_1$ fixed and does not reset the leak; every past $\mathbf{z}$ remains a valid observation. The cap is met only by retiring the key and re-running key generation to a fresh $\mathbf{pk}$ (a light, one-time operation, §7). A lifetime cap is the appropriate mechanism for arbitrary $N$; nonce-widening is unavailable to a FIPS-fixed $\gamma_1$.
L000335 | 
L000336 | ## 8.4 Privacy: the $\mathbf{s}_2$ and rejected-response channels
L000337 | 
L000338 | BCC pass/fail bits are key- and message-independent (§4), simulatable from public data, and leak nothing about the key beyond Theorem 3. The accepted transcript departs from single-party ML-DSA only in $q_s$-bounded ways, every one of which sits below the cap of §8.3:
L000339 | 
L000340 | * the $\mathbf{s}_1$ nonce concentration (the $\delta_{\text{IH}}(q_s)$ term of Appendix D, accumulating the per-session box-restricted Rényi divergence); its attack wall is $\approx 2^{30}$ at ML-DSA-65 (Theorem 3);
L000341 | * the $\mathbf{s}_2$ channel from moving the $\mathbf{s}_2$-rejection offline: the emitted hint carries $\mathbf{O} = r_0 + c(\mathbf{t}_0 - \mathbf{s}_2)$ with $r_0 = \text{LowBits}(\mathbf{Ay})$, and since $\mathbf{t}_0 - \mathbf{s}_2 = \mathbf{A}\mathbf{s}_1 - \mathbf{t}_1 2^d$ this is a key-recovery observation. Its sharp-edged uniform noise makes it an integer-LWE recovery [BDE$^{+18}$, Nio26] with a per-key wall $\approx 2\gamma_2$ ($2^{17.5}/2^{19}/2^{19}$; since $\mathbf{t}_0$ is published, $\mathbf{O} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 2^d - \alpha w_1$ is directly computable from public data, so this sharp-edge channel is the actual observable, not an idealization). This is not $\mathbf{s}_2$-secrecy of the output (BCC provides hint-correctness, not $\mathbf{s}_2$-independence, §4) but a $q_s$-bounded channel;
L000342 | * (MPC only) the CEF fuzzy-$r_0$ opening: the full-stripe masking of §5 makes $B \bmod \alpha$ a one-time pad, leaving only the coarse quotient $\lfloor B/\alpha \rfloor$ as a committee-independent residual, with a per-key wall $\ge 2^{28.2}$ across levels ($2^{28.2}/2^{30.8}/2^{30.5}$ at ML-DSA-44/65/87).
L000343 | 
L000344 | Each wall exceeds $Q_{\text{cap}}$, so one cap covers all three; the ordering $Q_{\text{cap}} < (\mathbf{s}_2) < Q_{\text{max}}$ (the proof wall) holds at every level, and both the $\mathbf{s}_1$ and fuzzy-$r_0$ walls exceed $Q_{\text{max}}$ by $\ge 5$ bits at matched $\nu$ (their relative order is $\nu$-dependent; both are non-binding; see Table 3). The $\mathbf{s}_2$ channel is the binding one: its idealized wall $2^{17.5}$ at ML-DSA-44 sits only $\approx 4.5$ bits above the cap $2^{13}$, so the cap is placed to preserve that smallest margin rather than a comfortable gap. The $\approx 2\gamma_2$ figure is an estimator-model wall (demonstrated at reduced dimension, archived with the artifact) over the directly computable observable, so we treat it as the binding attack-model wall of the accounting and keep the margin under it, consistent with §8.3.
L000345 | 
L000346 | **The revealed-rejected response.** A coordinator collects the aggregate $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ before the online $\mathbf{z}$-norm and hint-weight checks decide acceptance, so a rejected $\mathbf{z}$, which single-party ML-DSA never emits, is exposed. It is the same location observation that Theorem 3 already charges, so we count signing attempts, not emitted signatures, toward $Q_{\text{cap}}$ (the $\le 1.02 \times$ attempt inflation is absorbed within the cap's margin), and we compute the exposure exactly (Appendix H). Hint-weight rejections, the only kind observed, satisfy $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, lie inside the acceptance box, and are covered by the same per-session bound. A $\mathbf{z}$-norm-rejected coordinate occurs once per $2^{22}-2^{25}$ sessions, an expected $< 2^{-9}$ occurrences over a key's entire signing lifetime at every level; an informative coordinate, one exceeding $\gamma_1$ with its excess attributable to $c\mathbf{s}_1$, once per
L000347 | <!-- page 0015 end -->
L000348 | 
L000349 | <!-- page 0016 start -->
L000350 | $2^{32}-2^{37}$ sessions, expected $< 2^{-19.4}$ per key lifetime. The coordinator's out-of-box view of a key is therefore empty except with probability $< 2^{-9}$; the $2^{-19.5}-2^{-21.6}$ union-bound terms in the certificate of Appendix D are the bookkeeping shadow of this tail, not an attack surface, and deployments that want the theorem without the term add one on-shares comparison before the reveal. The committee/Blame mechanisms of §7 and the simulation-based malicious-model treatment of rejected-attempt intermediates are in the extended version. Simulation-based transcript privacy is proven in the semi-honest model (Proposition 3): a corrupt minority's view is simulated from $(\mathbf{pk}, \sigma)$ and the public BCC bits, up to the $q_s$-bounded coarse-quotient residual of the CEF opening.
L000351 | 
L000352 | 9 Why Carry Resolution Is Necessary
L000353 | 
L000354 | This section states, as motivation for CEF, the impossibility informally given as Theorem 2: no one-round homomorphic shortcut computes $w_1$ while hiding the nonce. The result is a formalization of the folklore that HighBits is non-homomorphic; we claim only the formalization at the scope the construction needs, and the BCC/CEF workaround, not the non-homomorphism itself, which is attributed to [CS19, PMS26].
L000355 | 
L000356 | **Model.** Consider a one-round protocol in which each party broadcasts $\varphi(\mathbf{y}_h)$ for a public $\mathbb{Z}_q$-linear map $\varphi$ into an explicit module, everyone forms $\varphi(\mathbf{y}) = \sum_h \varphi(\mathbf{y}_h)$ by module addition, and computes $w_1$ from it by a public trapdoor-free map, with no trusted reconstruction of $\mathbf{y}$ or $\mathbf{w}$, no extra rounds, and no rejection. Hiding requires that $\varphi(\mathbf{y})$ reveal no more about $\mathbf{y}$ than $w_1$ does.
L000357 | 
L000358 | **Theorem 5 (Carry necessity).** Under the model above, with $\mathbf{A}$ injective, no $\varphi$ can compute $w_1 = \text{HighBits}(\mathbf{A}\mathbf{y})$ while hiding $\mathbf{y}$.
L000359 | 
L000360 | **Proof idea (full proof in Appendix E).** The core is a cyclic-invariance lemma: since $q$ is prime, a unit shift generates $\mathbb{Z}_q$, so if HighBits were invariant along a nonzero kernel direction of $\varphi$ it would be constant, contradicting non-constancy. Hence $\ker \varphi \subseteq \ker \mathbf{A} = \{0\}$, so $\varphi$ is injective; being an explicit linear map, an injective $\varphi$ leaks $\mathbf{y}$ information-theoretically, breaking hiding. This argument is unconditional for a wide nonce; for ML-DSA's boxed nonce it holds with overwhelming probability over key generation under a mild expansion hypothesis (Appendix E). The discrete-log map $g^{(\cdot)}$ is not a counterexample: it is not an explicit invertible $\mathbb{Z}_q$-map and cannot expose HighBits, which is exactly why the FROST-Schnorr template does not transfer to ML-DSA. The escape hatches the theorem leaves open (trusted or MPC reconstruction, extra rounds, rejection) are precisely the routes that real schemes, including CEF, take.
L000361 | 
L000362 | 10 Implementation
L000363 | 
L000364 | We implemented TALUS across all three FIPS-204 levels in Rust, together with a hardware core, and validated that every signature is accepted by an unmodified ML-DSA verifier.
L000365 | 
L000366 | **Software.** A Rust implementation covers ML-DSA-44/65/87 with both profiles. Offline nonce preparation sifts $\approx 3.15$ candidates per usable nonce at level 3 and is done ahead of time, so it does not appear in online cost; the online phase is one round (TEE) or two rounds (MPC). The reference MPC implementation reconstructs $w_1$ in the clear (the one-round variant); the two-round commit-then-open of §7.2 adds only a hash commitment and its opening, so the benchmarks below are representative of both.
L000367 | 
L000368 | **Compute microbenchmarks.** We report single-machine cargo bench compute times (one 16-core desktop CPU), which isolate arithmetic cost from network effects. At ML-DSA-65, $T = 3$, the online signing compute is 0.29 ms (TEE) and 0.68 ms (MPC), and the per-attempt preprocessing (including the BCC filter) is 0.39 ms (TEE) and 0.415 ms (MPC). Amortizing the offline
L000369 | <!-- page 0016 end -->
L000370 | 
L000371 | <!-- page 0017 start -->
L000372 | preprocessing over the $\approx 3.15$ trials per usable nonce, a signature costs about $0.29+3.15 \times 0.39 \approx 1.5$ ms (TEE) and $0.68+3.15 \times 0.415 \approx 2.0$ ms (MPC) of arithmetic. These are local compute figures, not a distributed or multi-region latency study; in deployment the online wall-clock is dominated by the one (TEE) or two (MPC) network round-trips, which we do not measure here. The BCC pass rate was additionally confirmed by a Monte-Carlo benchmark.
L000373 | 
L000374 | **Hardware.** A separate silicon core implements the *single-party* ML-DSA datapath that both profiles build on: the same arithmetic (matrix-vector product, Decompose/HighBits, hint) that the preprocessing invokes per candidate nonce. It validates that datapath in hardware; the threshold-specific on-shares carry resolution is realized in the software implementation above, not in this core. The core therefore substantiates the base arithmetic at deployment scale, not the distributed protocol.
L000375 | 
L000376 | **FIPS conformance.** Output signatures are byte-identical in format to FIPS-204 and are accepted by an unmodified ML-DSA verifier. The one place TALUS departs from the FIPS-204 byte layout is the public key, which publishes the full $\mathbf{t} = \mathbf{t}_1 \cdot 2^d + \mathbf{t}_0$ rather than keeping $\mathbf{t}_0$ in the secret key. This leaves the signature untouched, since $(c, \mathbf{z}, \mathbf{h})$ is unchanged and the verifier still reads only $(\rho, \mathbf{t}_1)$; its role is to make hint formation public. Once $\mathbf{z}$ is opened both arguments of $\mathbf{h} = \text{MakeHint}(-c\mathbf{t}_0, \mathbf{A}\mathbf{z} - c\mathbf{t}_1 2^d, \alpha)$ are public, so any party can form the hint locally and the online phase stays two rounds with no $\mathbf{s}_2$- or $\mathbf{t}_0$-dependent step. Publishing $\mathbf{t}_0$ is harmless: it is the low part of the Module-LWE sample $\mathbf{t}$ and so reveals nothing beyond $\mathbf{t}$, leaving the assumptions of Theorem 4 intact and the $\mathbf{s}_2$ wall governed by the range of $r_0$ rather than the secrecy of $\mathbf{t}_0$ (§8). The *signing distribution* differs in the $q_s$-bounded ways quantified in §8: the nonce concentration and the residual $\mathbf{s}_2$ channel. We report conformance as verifier-acceptance (an unmodified verifier accepts the output), not as a modified verifier or a changed format.
L000377 | 
L000378 | # 11 Discussion and Limitations
L000379 | 
L000380 | We state the boundaries of the results plainly.
L000381 | 
L000382 | **Security model.** EUF-CMA unforgeability is proven against malicious adversaries with well-formed (extractable) key-generation outputs under Module-LWE and SelfTargetMSIS and is $q_s$-bounded (Theorems 3, 4; Remark 1); the insider ceiling is $\lambda/m$ for $m$ honest nonce shares. The analytic constant $J(\nu)$ behind the per-session divergence is computed in Appendix D (Theorem 6); a machine-checked write-up is planned. Simulation-based transcript privacy is proven in the semi-honest model (Proposition 3); identifiable abort is provided for preprocessing faults, with online $\mathbf{z}_h$ attribution deferred. The malicious simulation lift requires ZK-extractable inputs; the closure conditions of §7.5 specify the mechanisms, and the complete simulation is deferred to the extended version. Concurrency beyond the sequential/bounded setting is open.
L000383 | 
L000384 | **Round count and profiles.** The online phase is one round for TEE and two rounds for MPC, per accepted nonce, with $\le 1.02$ expected attempts (measured; 1.004 at ML-DSA-65); we do not claim a one-round MPC phase under standard assumptions. Honest majority is required by CEF for $T \ge 2$ committee computation, not by the round count; the MPC profile requires $N \ge 2T - 1$ and offline committee liveness.
L000385 | 
L000386 | **Parameters.** The CEF carry reduction is stated for the level-3/5 modulus ($m = 16$); level 2 ($m = 44$) requires parameterizing the reduction, which we do in Appendix B. Claims tabulated per level are for the profiles as specified there.
L000387 | 
L000388 | **Relationship to [Nio26].** Niot [Nio26] independently identifies two key-recovery attacks on the earlier version of TALUS. The first exploits non-hiding commitments of the form $\mathbf{A}\mathbf{v}$ (both Feldman key-generation commitments $\mathbf{A}\mathbf{s}_{1,h}$ and post-signing blame openings): since $\mathbf{A}$ is left-invertible, such a commitment reveals $\mathbf{v}$ by Gaussian elimination. The present version avoids
L000389 | <!-- page 0017 end -->
L000390 | 
L000391 | <!-- page 0018 start -->
L000392 | this by design: the DKG's only public lattice output is $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ (a hiding MLWE sample), never a per-party $\mathbf{A}\mathbf{s}_{1,h}$; short-share well-formedness is proved in zero knowledge rather than by a Feldman commitment; and Blame attributes faults from authenticated offline transcripts, never opening a post-$\mathbf{z}$ nonce (§7.5). The second attack targets the $\mathbf{s}_2$ channel opened by removing the online rejection check: each emitted signature leaks a noisy observation of $\mathbf{s}_2$. This channel is exactly the one quantified in §8 (the $\approx 2\gamma_2$ wall) and bounded by the mandatory key rotation of §8.3; the cap $Q_{\text{cap}}$ sits $\ge 4$ bits below its wall at every level. We thank Niot for the independent analysis.
L000393 | 
L000394 | **Positioning.** Among FIPS-204-exact threshold schemes, TALUS is distinguished by supporting arbitrary $N$ under standard assumptions with a low online round count; the lower bound of §8.1 is the technical reason schemes that reveal a uniform nonce (e.g. Quorus) pay more interaction, and the reason flooding-based schemes (Raccoon-lineage) are not FIPS-exact. Key generation is by a dealer-free DKG whose only public lattice output is $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ (a hiding MLWE sample), never a per-party $\mathbf{A}\mathbf{s}_{1,h}$ whose left-inversion would expose the share; short-share well-formedness relies on a zero-knowledge proof rather than on a Feldman commitment, and the small secret coefficients are sampled FIPS-exactly on shares. Such a DKG is realizable in the manner of Quorus [BdCE$^{+26}$]; its full instantiation and UC composition with TALUS-signing are developed in the extended version.
L000395 | 
L000396 | 12 Conclusion
L000397 | 
L000398 | TALUS shows that the online, distributed computation of ML-DSA's $\mathbf{s}_2$-dependent rejection check can be moved offline, by selecting nonces that satisfy the Boundary Clearance Condition, leaving only a $q_s$-bounded $\mathbf{s}_2$ residual in the emitted signature. This yields an arbitrary-$N$, FIPS-204-exact threshold ML-DSA under standard assumptions, for a bounded number of signatures per key, with a low online round count. Two profiles realize it: a one-round TEE variant and a two-round honest-majority MPC variant, both built on a Carry Elimination Framework whose necessity we establish (unconditionally for a wide nonce, with overwhelming probability for the boxed one) by an impossibility result for one-round homomorphic shortcuts. The price of exactness is made precise by a lower bound (any FIPS-exact scheme revealing a summed nonce is $q_s$-bounded) and an upper bound whose distance to it is an exact per-level constant, paired with a mandatory key rotation. The construction, its FIPS-exact output, and a hardware-validated single-party core are complete; unforgeability is proven against malicious adversaries (given well-formed key-generation outputs), and the simulation-based malicious-model privacy proof and the DKG instantiation are developed in the extended version.
L000399 | 
L000400 | A Assumptions
L000401 | 
L000402 | We use the two assumptions of the ML-DSA security analysis [DKL$^{+18}$, KLS18, Nat24], at the parameters of the targeted FIPS-204 level.
L000403 | 
L000404 | **Definition 3 (Module-LWE).** For a modulus $q$, rank $k$, and secret bound $\eta$, the (decisional) Module-LWE problem is to distinguish $(\mathbf{A}, \mathbf{t})$ with $\mathbf{A} \leftarrow_s R_q^{k \times \ell}$ and $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ for short $\mathbf{s}_1, \mathbf{s}_2$ ($\|\mathbf{s}_i\|_\infty \le \eta$) from $(\mathbf{A}, \mathbf{u})$ with $\mathbf{u} \leftarrow_s R_q^k$. Key hiding reduces to Module-LWE: the public key $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ is exactly a Module-LWE sample.
L000405 | 
L000406 | **Definition 4 (SelfTargetMSIS).** For a random oracle $\mathcal{H}$ and bound $\gamma$, the SelfTargetMSIS problem is to find $(\mathbf{r}, c, \mu)$ with $\|\mathbf{r}\|_\infty \le \gamma$, $c$ in the challenge space, and $c = \mathcal{H}(\mu \| [\mathbf{A} \mid \mathbf{t} \mid \mathbf{I}] \cdot (\mathbf{r}, -c))$, i.e. a short vector that hashes to its own challenge. This is ML-DSA's own unforgeability assumption; a forgery yields such a tuple directly, and the straight-line extraction of §8.2 produces the short vector.
L000407 | 
L000408 | We do *not* assume any one-more or otherwise non-standard variant; Definitions 3 and 4 are exactly those of single-party ML-DSA.
L000409 | <!-- page 0018 end -->
L000410 | 
L000411 | <!-- page 0019 start -->
L000412 | B Carry Elimination Framework: full protocol
L000413 | 
L000414 | We specify CEF and the honest-majority MPC primitives it uses (secret-shared addition is local; secret-shared multiplication and opening are the standard honest-majority gates).
L000415 | 
L000416 | **Masked broadcast.** Each committee party $h$ holds $\mathbf{y}_h$ and forms $\mathbf{A}\mathbf{y}_h$, decomposed into $(w_{1,h}, r_{0,h})$. It samples a full-stripe mask $\rho_h$ (each coordinate uniform on the whole stripe $[0, \alpha)$, secret-shared so $\sum_h \rho_h$ is jointly known but individually hidden) and a masked high part $\tilde{H}_h$. Both the masked high parts and the masked low parts $r_{0,h} + \rho_h$ are combined by a secure summation under pairwise-zero-sum additive masks, so that only the aggregates $\sum_h \tilde{H}_h$ and $B = \sum_h (r_{0,h} + \rho_h)$ are opened, never an individual $r_{0,h} + \rho_h$. Because at least one honest mask is uniform on a full stripe, $B \bmod \alpha$ is uniform, a one-time pad on the low sum (Lemma 3), and reveals nothing about $r_0$. The aggregate stripe count $\lfloor B/\alpha \rfloor$, now spanning $\lceil \log_2 |C| \rceil + 1$ bits because the summed masks can wrap several stripes, is public. To recover the true aggregate carry the parties subtract the masks' own stripe count $\kappa_j^\rho = \lfloor \sum_h \rho_{h,j} / \alpha \rfloor$, a sub-stripe borrow $b_j$, and the modulus-wrap count $k_j = \lfloor W_j / q \rfloor$ (where $W_j = \sum_h \hat{\mathbf{w}}_{h,j}$ is the integer aggregate; all computed by secure comparison on the shares and never opened), and apply the FIPS round-to-nearest centering correction $\delta_j = [ (\mathbf{w}_j \bmod \alpha) > \gamma_2 ]$ (the Decompose centering bit for $\alpha = 2\gamma_2$, evaluated on the mod-$q$-corrected residue $\mathbf{w}_j \bmod \alpha = (B_j - \sum_h \rho_{h,j} - k_j) \bmod \alpha$, never opened). Then
L000417 | 
L000418 | $$
L000419 | w_{1,j} = (\sum_h \tilde{H}_{h,j} + \lfloor (B_j - k_j)/\alpha \rfloor - \kappa_j^\rho - b_j + \delta_j) \bmod m,
L000420 | $$
L000421 | 
L000422 | which is byte-exact against single-party HighBits by Lemma 2 below (the $\sum_h \tilde{H}_{h,j} \equiv \sum_h w_{1,h,j} \bmod m$ equivalence is the mask-cancellation property of Lemma 3(i); the modulus-wrap carry $k$ is included), as we confirm by an exhaustive numerical check across all levels and committee sizes. The reference implementation of §10 instead reconstructs the aggregate in the clear ($\bmod q$ reduction is then immediate but $\mathbf{w}$ is not hidden); the $\mathbf{w}$-hidden reconstruction specified here, with $k$ recovered on shares, is the secure form. For $T = 2$ the comparison is a distributed comparison function; for $T \ge 3$ a carry-save-adder tree with a short prefix comparison, in $O(\log N)$ offline rounds. The modulus is $m = (q-1)/\alpha = 16$ at levels 3/5 and $m = 44$ at level 2 (the reduction is parameterized in $m$). The committee variant runs this over $\ge 2T - 1$ parties (§7.2); the offline protocol is Algorithm 3, its carry step Algorithm 4.
L000423 | 
L000424 | **Lemma 2 (Carry reconstruction, exact).** Fix a coordinate $j$. Let $W_j = \sum_h \hat{\mathbf{w}}_{h,j}$ be the integer aggregate of the per-party products and $k_j = \lfloor W_j/q \rfloor$ its modulus-wrap count. Write $S_r = \sum_h r_{0,h,j}$, $S_\rho = \sum_h \rho_{h,j}$, $B_j = S_r + S_\rho$, and set the corrected low sum $S_r^* = S_r - k_j$, $x = S_r^* \bmod \alpha$, $y = S_\rho \bmod \alpha$. With $\kappa_j^\rho = \lfloor S_\rho/\alpha \rfloor$ and $b_j = [ ((B_j - k_j) \bmod \alpha) < y ]$, the aggregate stripe carry $\kappa_j = \lfloor S_r^*/\alpha \rfloor$ is recovered as $\kappa_j = \lfloor (B_j - k_j)/\alpha \rfloor - \kappa_j^\rho - b_j$, and $w_{1,j} = (\sum_h w_{1,h,j} + \kappa_j + \delta_j) \bmod m = \text{HighBits}(\mathbf{A}\mathbf{y})_j$, where $\delta_j = [ x > \gamma_2 ] \in \{0,1\}$ is the round-to-nearest centering bit ($\alpha = 2\gamma_2$). Both $k_j$ and $\kappa_j$ are reconstructed on shares by secure comparison and are never opened.
L000425 | 
L000426 | *Proof.* The true coordinate is $\mathbf{w}_j = W_j \bmod q$. Since $q = m\alpha + 1$, $W_j \bmod q = W_j - k_j(m\alpha + 1) = (W_j - k_j) - k_j m\alpha$; the $k_j m\alpha$ term is a multiple of $\alpha$ and $\equiv 0 \bmod m$, so $\text{HighBits}(\mathbf{w}_j) \equiv \text{HighBits}(W_j - k_j) \bmod m$, with common low residue $(W_j - k_j) \bmod \alpha$. Writing $W_j - k_j = (\sum_h w_{1,h,j})\alpha + S_r^*$, the stripe-carry identity applies to the shifted sum: $B_j - k_j = \alpha(\lfloor S_r^*/\alpha \rfloor + \kappa_j^\rho) + (x + y)$ with $x + y \in [0, 2\alpha)$, so $\lfloor (B_j - k_j)/\alpha \rfloor = \kappa_j + \kappa_j^\rho + [x + y \ge \alpha]$; and $(B_j - k_j) \bmod \alpha < y$ iff $x + y \ge \alpha$ (as $x < \alpha$), so $b_j = [x + y \ge \alpha]$ and subtracting gives $\kappa_j$. Then $\sum_h w_{1,h,j} + \kappa_j = \lfloor (W_j - k_j)/\alpha \rfloor$ is the floor high part; FIPS-204 HighBits is its centered variant $\lfloor \cdot/\alpha \rfloor + [x > \gamma_2]$, so adding $\delta_j$ yields it exactly, the value $m$ realizing Decompose's $w_1=m \to 0$ wrap via $\bmod m$. (Without the $-k_j$ correction the formula reconstructs HighBits of the un-reduced integer $W_j$, which differs from $\mathbf{w}_j$ whenever a rounding boundary lies in $(\mathbf{w}_j, \mathbf{w}_j + k_j]$; this is the $q$-wrap the aggregate must clear.) $\square$
L000427 | 
L000428 | **Lemma 3 (Fuzzy-$r_0$ hiding).** Let $\mathcal{A}$ corrupt a minority $C' \subsetneq C$ of the committee, so at least one honest party contributes a mask each of whose coordinates is uniform on $[0, \alpha)$ and unknown to $\mathcal{A}$. Then: (i) each honest party's masked high part $\tilde{H}_{h,j}$ and masked low broadcast $(r_{0,h} + \rho_h + \text{mask}_h^L)_j$
L000429 | <!-- page 0019 end -->
L000430 | 
L000431 | <!-- page 0020 start -->
L000432 | **Algorithm 3 TALUS.Preprocess:** offline nonce preparation (MPC profile).
L000433 | **Input:** committee $C$, $|C| \ge 2T-1$; pairwise seeds; session id. **Output:** $(w_1, \mathbf{com}, \{\hat{\mathbf{y}}_i\}_{i \in [N]})$ or $\perp$.
L000434 | 1: ** Nonce DKG:** each $h \in C$ samples degree-$(T-1)$ $g_h$ with free term $\hat{\mathbf{y}}_h \leftarrow [-\gamma_1/|C|+1, \gamma_1/|C|]^{n_\ell}$ (the restricted range ensures the $|C|$-party sum stays inside $[-\gamma_1+1, \gamma_1]$); sends $g_h(i)$ to every $i \in [N]$ $\triangleright$ each $i$ stores signing share $\hat{\mathbf{y}}_i := \sum_h g_h(i)$; only $C$ runs CEF
L000435 | 2: ** for** $h \in C$ ** do** $\triangleright \hat{\mathbf{y}}_h = g_h(0)$: $h$'s additive contribution to $\mathbf{y}$
L000436 | 3: $\hat{\mathbf{w}}_h \leftarrow \mathbf{A}\hat{\mathbf{y}}_h$; $H_h \leftarrow \lfloor \hat{\mathbf{w}}_h/\alpha \rfloor \bmod m$; $r_{0,h} \leftarrow \hat{\mathbf{w}}_h \bmod \alpha$
L000437 | 4: sample full-stripe $\rho_h \leftarrow [0, \alpha)^{n_\ell}$; derive pairwise-zero-sum $\mathbf{mask}_h^H, \mathbf{mask}_h^L$ from seeds
L000438 | 5: broadcast $\tilde{H}_h \leftarrow (H_h + \mathbf{mask}_h^H) \bmod m$ and $r_{0,h} + \rho_h + \mathbf{mask}_h^L \triangleright$ secure summation: only $\sum_h$ opens
L000439 | 6: ** end for**
L000440 | 7: open $B \leftarrow \sum_h (r_{0,h} + \rho_h)$ $\triangleright B \bmod \alpha$ is a one-time pad (Lem. 3)
L000441 | 8: $(\kappa^\rho, b, \delta, k) \leftarrow \text{CEF}(\{\rho_h\}, \{w_{1,h}\}, B)$ $\triangleright$ Algorithm 4; $k = \bmod-q$ wrap
L000442 | 9: $w_{1,j} \leftarrow (\sum_h \tilde{H}_{h,j} + \lfloor (B_j - k_j)/\alpha \rfloor - \kappa_j^\rho - b_j + \delta_j) \bmod m$ $\triangleright$ exact, Lem. 2
L000443 | 10: $r_0 \leftarrow \mathbf{w} - \alpha w_1$ $\triangleright$ low part on shares; $\mathbf{w} = \sum_h \hat{\mathbf{w}}_h$ in $\mathbb{Z}_q$, never opened
L000444 | 11: $\mathbf{pass} \leftarrow \bigwedge_j [|(r_0)_j| < \gamma_2 - \beta]$ $\triangleright$ secure comparison; open only the key-independent BCC bit
L000445 | 12: ** if** $\neg \mathbf{pass}$ ** then**
L000446 | 13: ** return** $\perp$ $\triangleright$ discard; retry with a fresh nonce DKG
L000447 | 14: ** end if**
L000448 | 15: one designated party forms $\mathbf{com} \leftarrow \text{H}(w_1 \| r)$ for fresh $r$ and broadcasts $\mathbf{com}$; ** return** $(w_1, \mathbf{com}, r, \{\hat{\mathbf{y}}_i\}_{i \in [N]})$
L000449 | 
L000450 | are uniform from $\mathcal{A}$'s view (pairwise one-time pads), so only their aggregates are revealed; (ii) the opened aggregate $B_j = \sum_h (r_{0,h} + \rho_h)_j$ satisfies $B_j \bmod \alpha$ uniform on $[0, \alpha)$ and independent of the true low sum $\sum_h r_{0,h,j}$, a perfect one-time pad. Hence the only information about the low parts that leaks is the coarse quotient $\lfloor B_j/\alpha \rfloor$, independently of $|C|$.
L000451 | 
L000452 | *Proof.* (i) $\tilde{H}_{h,j} = (w_{1,h,j} + \mathbf{mask}_{h,j}^H) \bmod m$ where the additive mask includes a pairwise term keyed on a seed unknown to $\mathcal{A}$ (else $h$ would be corrupt), so it is uniform in $\mathbb{Z}_m$ and one-time-pads $w_{1,h,j}$; the pairwise masks sum to $0 \bmod m$ by antisymmetry, so aggregation is unaffected. The same pairwise construction $(\mathbf{mask}_h^L, \sum_h \mathbf{mask}_h^L = 0)$ one-time-pads each low broadcast and cancels in $B$, so only $B$ is revealed, never an individual $r_{0,h} + \rho_h$. (ii) $B_j \bmod \alpha = (\sum_h r_{0,h,j} + \sum_h \rho_{h,j}) \bmod \alpha$; since at least one honest $\rho_{h,j}$ is uniform on $[0, \alpha)$ and independent of the rest, $\sum_h \rho_{h,j} \bmod \alpha$ is uniform on $\mathbb{Z}_\alpha$, so $B_j \bmod \alpha$ is uniform and independent of $\sum_h r_{0,h,j}$. Only $\lfloor B_j/\alpha \rfloor$ and the boundary corrections (computed on the shared masks, never opened) leave the broadcast. $\square$
L000453 | 
L000454 | Because $B \bmod \alpha$ is a perfect one-time pad, the opening of Proposition 2 leaks nothing about $r_0$ beyond the unmasked coarse quotient $\lfloor B/\alpha \rfloor$, and is *committee-independent*. The residual quotient $\lfloor B/\alpha \rfloor$ is a variance-$\alpha^2/12$ integer observation with no sharp edge to exploit, so only the quadratic moment estimator applies (not the edge-exploiting one of the $\mathbf{s}_2$ channel), at a per-key wall $4(\alpha^2/12)/\tau = \alpha^2/(3\tau)$. This is $\ge 2^{28.2}$ across levels $(2^{28.2}/2^{30.8}/2^{30.5}; \S 8)$, above the $\mathbf{s}_1$ wall and hence non-binding, which we disclose rather than treat as zero.
L000455 | 
L000456 | **From $w_{1,j}$ to the pool.** The formula above reconstructs $w_1$ in the clear, which is the one-round design. For the two-round profile, $w_1$ must instead stay hidden until Round 1: the reference route commits to $w_1$ under an offline hiding-and-binding (ROM-hash) commitment and opens it online; producing a genuinely secret-shared $\llbracket w_1 \rrbracket$ opened in Round 1 is an equivalent refinement. Either keeps $w_1$ hidden until after $\mu$. The low part $r_0 = \mathbf{w} - \alpha w_1$ then gives the BCC bit as the opened conjunction of the per-coefficient comparisons.
L000457 | 
L000458 | **Residuals (stated, not hidden).** The masked broadcast opens a fuzzy $r_0$ that is a one-time pad on the low sum (Lemma 3); the only residual is the coarse quotient $\lfloor B/\alpha \rfloor$ (committee-
L000459 | <!-- page 0020 end -->
L000460 | 
L000461 | <!-- page 0021 start -->
L000462 | **Algorithm 4 CEF:** carry elimination on the shared full-stripe masks (per coordinate).
L000463 | **Input:** shared masks $\{\rho_h\}$, shared high parts $\{w_{1,h} = \lfloor \hat{\mathbf{w}}_h/\alpha \rfloor\}$; public $\mathbf{B}$. **Output:** $(\kappa^\rho, b, \delta, k)$, boolean-shared, never opened.
L000464 | 1: boolean-share each $\rho_h$; derive Beaver triples from pairwise seeds
L000465 | 2: **for** $\ell = 1, \dots, \lceil \log_2 |C| \rceil$ **do** $\triangleright$ carry-save-adder tree
L000466 | 3: apply a 4:2 carry-save compressor via one round of Beaver ANDs
L000467 | 4: **end for**
L000468 | 5: obtain carry-save $(S, C)$ with $S+C = \sum_h \rho_h$ (boolean-shared)
L000469 | 6: $S_r \leftarrow B - (S+C)$; $S_H \leftarrow \sum_h w_{1,h}$ $\triangleright$ low sum, high sum; on shares
L000470 | 7: $k \leftarrow \lfloor (S_H \alpha + S_r)/q \rfloor$ $\triangleright$ modulus-wrap count, secure comparison; never opened
L000471 | 8: $\kappa^\rho \leftarrow \lfloor (S+C)/\alpha \rfloor$ $\triangleright$ mask stripe-count; never opened
L000472 | 9: $x \leftarrow (S_r - k) \bmod \alpha$ $\triangleright$ $= \mathbf{w} \bmod \alpha$, $\bmod-q$ corrected; on shares
L000473 | 10: $b \leftarrow [(B - k) \bmod \alpha] < ((S+C) \bmod \alpha)]$ $\triangleright$ sub-stripe borrow
L000474 | 11: $\delta \leftarrow [x > \gamma_2]$ $\triangleright$ round-to-nearest centering bit $(\alpha = 2\gamma_2)$
L000475 | 12: **return** $(\kappa^\rho, b, \delta, k)$
L000476 | 
L000477 | independent per-key wall $\ge 2^{28.2}$ across levels; non-binding). That residual and the accumulation of BCC-fail bits fold into the $q_s$-bounded accounting of §8, below the cap of §8.3. Realizing the multiplications as authenticated (BGW-style) rather than preprocessing-based triples is what the malicious model of §7.5 requires.
L000478 | 
L000479 | C Lower bound: Fisher information and the estimator
L000480 | 
L000481 | We give the computation behind Theorem 3.
L000482 | 
L000483 | **Fisher information.** Let $f$ be the per-coefficient law of the accepted nonce. It is a truncated discrete Irwin-Hall, the law of a sum of $\nu$ bounded shares, which we treat via its continuous envelope (the discreteness shifts the constant by $\lesssim 10^{-3}$ relatively and is absorbed into it; Remark 2). The share count is set by the profile: it is $\nu \approx T$ signer shares in the TEE profile, and $\nu = |C| = 2T - 1$ committee shares in the MPC profile (§7). The location Fisher information $I = \int (f'/f)^2 f$ is positive for every $\nu \ge 2$ and zero iff $\nu = 1$. We quote the two-summand case $\nu = 2$, a triangular density (the cleanest closed form, realized by the TEE profile at $T = 2$). Three derivations agree on $I = 5.74 \times 10^{-11}$: the closed form $I \approx (2/\gamma_1^2) \ln(\gamma_1/\beta)$, whose $\ln$ comes from the triangular edge, a discrete score computation, and a numerical integral. The Fisher information of $\mathbb{H}(\nu)$ is non-monotonic in $\nu$ (edge-dominated at $\nu = 2$, a minimum near $\nu = 3$, then rising with the Gaussian bulk), and the wall moves inversely, peaking near $\nu = 3$: over the deployed range it varies by up to $\approx 1.4$ bits, the largest committee ($\nu = 2T - 1$, MPC) giving the smallest wall ($\approx 2^{29.6}$ at $T = 5$). All stay $\gg Q_{\text{cap}}$ (§8.3; a margin of well over ten bits at every level and committee size), and the binding $\mathbf{s}_2$ wall does not depend on $\nu$.
L000484 | 
L000485 | **The estimator.** An accepted signature reveals $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$; on the $\tau$ coordinates that $c$ touches, this is a location observation of $\mathbf{s}_1$ through the density $f$, of per-observation information $I$. Challenges across signatures are independent random-oracle outputs, so information accumulates linearly: after $q_s$ signatures the Fisher information matrix is $J = I \tau q_s \cdot \mathbf{Id}$. Two estimators realise this, and they must be distinguished. The linear (moment/least-squares) solve $\hat{\mathbf{s}}_1 = (\sum_i \mathbf{C}_i^\top \mathbf{C}_i)^{-1} \sum_i \mathbf{C}_i^\top \mathbf{z}_i$ has per-coordinate signal gain $g = 1 - 2Bf(B)/Z(0) \approx 0.99925$ at $\nu = 2$ ($B = \gamma_1 - \beta$; $Z(0)$ the normalization of $f$), bounded away from zero for every $\nu \ge 2$ and exactly zero at $\nu = 1$, which is why the plain linear attack works on a summed nonce and provably fails on single-party ML-DSA, where the box truncation cancels the shift ($\mathbb{E}[z \mid u] = 0$). It is a poly-time solve on public signatures and recovers $\mathbf{s}_1$ once its error drops below the coefficient spacing, numerically at $q_s \approx 2^{31.8}$ (the moment solve does not attain the Fisher wall; $g$ is the signal gain, not the efficiency gap). The maximum-likelihood estimator additionally exploits the density's sharp edge, which the moment solve ignores, to lower the wall to the Fisher value
L000486 | <!-- page 0021 end -->
L000487 | 
L000488 | <!-- page 0022 start -->
L000489 | $q_s \approx 2^{30.4} = 4/(I\tau)$ at ML-DSA-65 (the $\nu = 2$ case); across levels $2^{26.8}/2^{30.4}/2^{30.0}$. Both are efficient (there is no computational-statistical gap), so the bound is realised by an actual attack, not merely a converse.
L000490 | 
L000491 | **Attack wall, proof wall, cap.** The wall $4/(J(\nu)\tau)$ is *parameter-specific* (it moves with the nonce provisioning; a scheme that widens its nonce pushes it out). It is the wall of an actual efficient attack. Separately, a security *proof* by change of measure ceases to be informative earlier, at the zero crossing $Q_{\max} = 2\lambda \ln 2/G(\nu)$ of Theorem 6, $\approx 2^{21.8}/2^{23.4}/2^{24.4}$ (ML-DSA-44/65/87, $\nu=3$); the ratio of the two walls is the per-level constant of Corollary 2. The *operational* cap sits below both, at $Q_{\text{cap}} \approx 2^{13}/2^{14.5}/2^{15}$: it is bound not by either $\mathbf{s}_1$ wall but by the $\mathbf{s}_2$ channel, the smallest wall in the accounting of §8 (§8.3). Above the cap no attack is known; up to $Q_{\max}$ the certificate (3) moreover stays positive. The cap is enforced by *key rotation*, not proactive share-refresh: the leak is about the *fixed* $\mathbf{s}_1$ under a fixed public key, so the Fisher clock $J(\nu)\tau q_s$ runs over every signature ever emitted under that key and is reset only by re-running key generation to a fresh $\mathbf{pk}$ (§8.3). The full sweep and the estimator gains are archived with the artifact.
L000492 | 
L000493 | ## D Upper bound: game sequence
L000494 | 
L000495 | We give the game sequence behind Theorem 4. Throughout, the ideal endpoint is the $\mathbf{s}_1$-independent BCC-nonce distribution, *not* a uniform-nonce ML-DSA oracle: the summed nonce is not ML-DSA-distributed, so a black-box reduction to single-party ML-DSA does not apply.
L000496 | 
L000497 | **Game 0.** The real EUF-CMA game.
L000498 | 
L000499 | **Game 1 (key hiding).** Replace the public key $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ by uniform. Indistinguishable under Module-LWE (Def. 3); advantage loss $\text{Adv}^{\text{MLWE}}$.
L000500 | 
L000501 | **Game 2 (HVZK simulation).** Simulate each accepted response without $\mathbf{s}_1$. The response $\mathbf{z} = (\mathbf{y} + c\mathbf{s}_1)|_{\text{box}}$ is not exactly $\mathbf{s}_1$-independent, but the first-order dependence vanishes because $\|c\mathbf{s}_1\|_{\infty} \le \beta$ fits inside the acceptance window (the “window-fits-support” identity), leaving a soft second-order gap. We charge it by a box-restricted change of measure (Kullback–Leibler and chi-squared, not statistical distance, which saturates once the outputs are distinguishable): on the acceptance box the accepted-nonce density is bounded below, so the per-query divergence is $\frac{1}{2}I\tau \|\mathbf{s}_1\|_2^2$ to second order, with $I$ the boundary Fisher information of §3. Accumulated over $q_s$ sessions the resulting security loss is $\delta_{\text{IH}}(q_s) := \lambda - \lambda_{\text{prov}}(q_s)$ (Theorem 6 below), $q_s$-bounded and informative up to $q_s \le Q_{\max}$. BCC is a public key-independent predicate applied identically in both worlds, so it adds no term.
L000502 | 
L000503 | **Game 3 (extraction).** A forgery is itself a SelfTargetMSIS witness (Def. 4): the forged $(c, \mathbf{z}, \mathbf{h})$ on a fresh message gives, through the verification relation, a short vector for the random-oracle-programmed target, the norm bound following from the Dilithium accounting $(\mathbf{z}, c\mathbf{s}_1)$ bounded). Extraction is straight-line: no rewinding or forking, so the reduction keeps the full $\lambda$ bits rather than a $\sqrt{\cdot}$ fraction. This uses *only* Module-LWE and SelfTargetMSIS, with no one-more assumption; the two-round ordering ($w_1$ committed before $\mu$, opened after) is what removes the adaptive-$c$ obstruction that would otherwise force a rewind.
L000504 | 
L000505 | **The Game 2 transition: mechanism and ordering.** Game 2 is a distributional change, not a separate simulator: the signing oracle's code is *unchanged*, and only the underlying probability measure shifts. In every session the oracle executes exactly the same protocol (sample $\mathbf{y}$ from $\text{IH}(\nu)$, BCC-filter, commit $w_1 = \text{HighBits}(\mathbf{Ay})$, wait for $\mu$, compute $c$, form $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$, check norms, compute hint, verify, emit $\sigma$). Let $P_0$ denote the joint distribution of the $q_s$-session transcript in Game 1 (the real signing key $\mathbf{s}_1$) and $P_2$ the same protocol run with each response replaced by $\mathbf{z}' = \mathbf{y}$ (the shift $c\mathbf{s}_1$ removed). The adversary is never “told” which world it inhabits; rather, Rényi probability preservation
L000506 | 
L000507 | $$
L000508 | \Pr_{P_0}[E] \le e^{(\alpha-1)D_\alpha/\alpha} \cdot \Pr_{P_2}[E]^{(\alpha-1)/\alpha}, \quad D_\alpha = q_s \cdot R_\alpha^{\text{sess}},
L000509 | $$
L000510 | <!-- page 0022 end -->
L000511 | 
L000512 | <!-- page 0023 start -->
L000513 | bounds the probability of any event $E$ (in particular, a forgery) across the two measures, with the per-session divergence $R_{\alpha}^{\text{sess}}$ computed below (Lemma 4).
L000514 | 
L000515 | Three features of this step deserve emphasis.
L000516 | 
L000517 | 1. *No reduction to single-party ML-DSA.* Both $P_0$ and $P_2$ use the $\text{IH}(\nu)$ nonce law, not a uniform-nonce ML-DSA oracle. The IH-to-uniform divergence is therefore *never needed*: the ideal endpoint is already $\mathbf{s}_1$-independent under the summed-nonce law, and the forgery is extracted as a SelfTargetMSIS witness directly in Game 3.
L000518 | 2. *Ordering preserved.* $P_0$ and $P_2$ share the same protocol ordering: $w_1$ is committed (offline, before $\mu$) and opened (online, after $\mu$) in both measures. No random-oracle programming is needed at this step; the distributional change affects only the conditional law of $\mathbf{z}$ given $(\mathbf{y}, c)$, not the sequencing or the RO. Definition 1 explicitly grants the adversary the pre-message $w_1$, and both measures provide it identically.
L000519 | 3. *Rejected responses.* A coordinator who observes a rejected $\mathbf{z}$ sees the same $\mathbf{y} + c\mathbf{s}_1$ observation that an accepted $\mathbf{z}$ carries, and rejected sessions are counted toward $q_s$. Hint-weight rejections satisfy $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, lie inside the acceptance box, and are covered by the same $R_{\alpha}^{\text{sess}}$ bound (empirically they are the only rejections observed; Appendix H). Responses in the $\mathbf{z}$-norm region are *not*: a coordinate can land beyond the box, re-exposing the support edge the box cuts. We split them off as a bad event of per-session probability $2^{-32.5}/2^{-34.7}/2^{-36.6}$ (ML-DSA-44/65/87, $\nu=3$; computed exactly, Appendix H), i.e. an expected $2^{-19.5}/2^{-20.2}/2^{-21.6}$ occurrences over a full $Q_{\text{cap}}$ key lifetime. The full certificate of (3) therefore holds for observers of the accepted transcript and for the TEE profile (the enclave never emits a rejected $\mathbf{z}$); the MPC-coordinator view is certified to $\approx 19.5-21.6$ bits (no attack on it is known; an on-shares $\mathbf{z}$-norm check before the Round-2 reveal would restore the full certificate at the cost of one online secure comparison, a construction option we do not take up here).
L000520 | 
L000521 | We now make Game 2 precise. The load-bearing quantity is the change of measure between the real ($\mathbf{s}_1$-shifted) accepted response and the $\mathbf{s}_1$-independent simulation, restricted to the acceptance box. Throughout this subsection $\alpha > 1$ denotes the Rényi order, unrelated to the stripe width $\alpha = 2\gamma_2$ of §5; $\sigma^2 = \eta(\eta+1)/3$ is the per-coordinate variance of a secret entry, so $\mathbb{E}\|\mathbf{s}_1\|_2^2 = n_\ell\sigma^2$.
L000522 | 
L000523 | **Definition 5 (Box-restricted shift divergence).** Let $f$ be the accepted-nonce density on the acceptance box $\mathcal{B} = [-\gamma_1+\beta, \gamma_1-\beta]$ and $\delta$ a per-coordinate shift with $|\delta| \le \beta$. The per-coordinate Rényi-$\alpha$ divergence of the shifted density from $f$ is
L000524 | 
L000525 | $$
L000526 | R_{\alpha}(\delta) = \frac{1}{\alpha - 1} \log \sum_{x \in \mathcal{B}} \frac{f(x - \delta)^{\alpha}}{f(x)^{\alpha-1}}, \quad \alpha > 1.
L000527 | $$
L000528 | 
L000529 | The box restriction (cutting $\beta$ from each end) keeps $f(x)$ and $f(x - \delta)$ both bounded below, so $R_{\alpha}(\delta)$ is finite for every $\alpha > 1$. The $\alpha < 3/2$ divergence of the unrestricted Irwin-Hall envelope is a support-edge artifact of the continuous approximation, absent here.
L000530 | 
L000531 | **Lemma 4 (The shift divergence is soft).** On $\mathcal{B}$ the density is bounded below (the support overhangs the box by $\beta$) and piecewise polynomial, so to second order in the shift
L000532 | 
L000533 | $$
L000534 | R_{\alpha}(\delta) = \frac{\alpha}{2} J(\nu) \delta^2 (1 + O(\delta/a)), \quad a = \gamma_1/\nu,
L000535 | $$
L000536 | 
L000537 | where $J(\nu) = \int_{\mathcal{B}} (f'/f)^2 f$ is the box-truncated Fisher information of the summed-nonce law $\text{IH}(\nu)$: at $\nu=2$ it is the closed form $J(2) = I = \frac{2}{\gamma_1^2} \ln \frac{\gamma_1}{\beta}$ that powers Theorem 3; at $\nu=3$ the Fisher integrand $(f'/f)^2 f$ is $x^2/(2a^3(3a^2-x^2))$ on $|x| \le a$ and the constant $1/(4a^3)$ on $a < |x| \le B$ (the tail's score is $-2/(3a-|x|)$), giving $J(3) = (-1 + \sqrt{3}\text{arctanh}(1/\sqrt{3}))/a^2 + (B-a)/(2a^3)$, i.e. $J(3)\gamma_1^2 \approx 10.3$; $J(5)\gamma_1^2 \approx 15.3$ (the same non-monotonicity in $\nu$ as Appendix C). Summing the $n_\ell$ independent coordinates and taking the challenge expectation ($\mathbb{E}_c\|c\mathbf{s}_1\|_2^2 = \tau\|\mathbf{s}_1\|_2^2$), the per-session divergence is
L000538 | 
L000539 | $$
L000540 | R_{\alpha}^{\text{sess}} = \frac{\alpha}{2} G(\nu), \quad G(\nu) := J(\nu) \tau n_{\ell} \sigma^2,
L000541 | $$
L000542 | 
L000543 | with $G(3) = 1.56 \times 10^{-5}$ nats at ML-DSA-65 ($\tau = 49$, $n_\ell\sigma^2 = 8533$; $G(2) = 2.40 \times 10^{-5}$ from $I = 5.74 \times 10^{-11}$). For the realistic shift $\delta = \text{RMS}(c\mathbf{s}_1) \approx 18 \ll a$ the correction is negligible and
L000544 | <!-- page 0023 end -->
L000545 | 
L000546 | <!-- page 0024 start -->
L000547 | every order is available to the optimizer below; the continuous-envelope constants are cross-checked against an exact discrete-score sum and a direct integral, all three agreeing (code archived with the artifact).
L000548 | 
L000549 | *Proof.* $\mathrm{IH}(\nu)$ has a piecewise-polynomial density on $[-\gamma_1, \gamma_1]$; at $\nu=3$ it is $f(x) = (3a^2 - x^2)/(8a^3)$ for $|x| \le a$ and $f(x) = (3a - |x|)^2/(16a^3)$ for $a < |x| \le 3a$ ($a = \gamma_1/\nu$). On $\mathcal{B}$ the density is bounded below, so its score $f'/f$ has finite variance $J(\nu) = \int_{\mathcal{B}} (f'/f)^2 f$, the $\beta$-truncated Fisher integral, whose $\nu=2$ case is the closed-form $I$ of the lower bound; the second-order expansion of $R_\alpha$ in the shift is $\frac{\alpha}{2} J(\nu) \delta^2$ per coordinate. A weight-$\tau$ challenge maps $\|\mathbf{s}_1\|_2^2$ to $\mathbb{E}_c \|c\mathbf{s}_1\|_2^2 = \tau \|\mathbf{s}_1\|_2^2$; independence across the $n_\ell$ coordinates sums the per-coordinate divergences. Boundedness below on $\mathcal{B}$ gives finiteness for all $\alpha > 1$, so no $\alpha < 3/2$ restriction applies to the box. $\square$
L000550 | 
L000551 | **Key dependence of $G(\nu)$**. $G(\nu)$ evaluates the per-session cost at the key-generation mean $\mathbb{E}[\|\mathbf{s}_1\|_2^2] = n_\ell \sigma^2$; for a fixed key, $n_\ell \sigma^2$ is replaced by $\|\mathbf{s}_1\|_2^2$. By concentration over the $n_\ell$ iid coordinates, $\|\mathbf{s}_1\|_2^2$ deviates from its mean by less than 8% at the $3\sigma$ level across all FIPS levels, shifting $Q_{\max}$ by $< 0.12$ bits for all but a negligible fraction of keys; the table evaluates at the mean. Even the maximal key ($\mathbf{s}_1 = \pm \eta$ throughout, an exponentially unlikely draw) shifts $Q_{\max}$ by only $\log_2(\eta^2/\sigma^2) \le 1.3$ bits, retaining $\ge 110$ bits at each level's cap at $\nu=3$ ($\approx 106$ in the $\nu=2$ corner).
L000552 | 
L000553 | **Theorem 6** (Optimized change-of-measure bound). Let the ideal-world forging advantage be at most $2^{-\lambda}$ ($\lambda = 128$, used at every level as the conservative common target). Game 3 extracts a SelfTargetMSIS witness directly from a forgery (the KLS/Dilithium route: the forgery is the witness, no rewinding), so the reduction keeps the full $\lambda$ base, inheriting the standard non-tightness of SelfTargetMSIS relative to MSIS as in Dilithium [KLS18, Nat24]. By Rényi probability preservation, for every $\alpha > 1$ the certified security after $q_s$ independent sessions is
L000554 | 
L000555 | $$
L000556 | \lambda_{\text{prov}}(q_s) \ge \frac{\alpha - 1}{\alpha} \lambda - \frac{\alpha - 1}{2 \ln 2} q_s G(\nu), \quad G(\nu) = J(\nu) \tau n_\ell \sigma^2, \quad (2)
L000557 | $$
L000558 | 
L000559 | where $J(\nu)$ is the box-truncated Fisher information of the summed-nonce law $\mathrm{IH}(\nu)$, so $R_\alpha^{\text{sess}} = \frac{\alpha}{2} G(\nu)$ (Lemma 4). Optimizing $\alpha = \sqrt{\lambda/C'}$ with $C' = q_s G(\nu)/(2 \ln 2)$ gives the closed form
L000560 | 
L000561 | $$
L000562 | \lambda_{\text{prov}}(q_s) = (\sqrt{\lambda} - \sqrt{C'})^2 = \lambda \left(1 - \sqrt{q_s/Q_{\max}}\right)^2, \quad Q_{\max} = \frac{2\lambda \ln 2}{G(\nu)}. \quad (3)
L000563 | $$
L000564 | 
L000565 | The bound approaches $\lambda$ at $q_s=1$ (the box keeps every order finite, so the optimizer is free to take $\alpha$ large) and vacates ($\alpha \to 1$) at $Q_{\max}$.
L000566 | 
L000567 | *Proof.* Rényi probability preservation gives $\mathrm{Pr}_{\text{real}}[E] \le e^{(\alpha-1)D_\alpha/\alpha} \mathrm{Pr}_{\text{ideal}}[E]^{(\alpha-1)/\alpha}$ with $D_\alpha = q_s R_\alpha^{\text{sess}}$ the total divergence (Rényi divergences of independent sessions add). With $E$ the forgery event, $\mathrm{Pr}_{\text{ideal}}[E] \le 2^{-\lambda}$ and $R_\alpha^{\text{sess}} = \frac{\alpha}{2} G(\nu)$ (Lemma 4) this is (2); its stationary point in $\alpha$ is $\sqrt{\lambda/C'}$, giving (3). The per-session cost is the cumulant form $\frac{1}{\alpha-1} \log \mathbb{E}_c[e^{(\alpha-1)S}]$, $S = \sum_j R_\alpha((c\mathbf{s}_1)_j)$; since $(\alpha-1)S \ll 1$ throughout the operating range $q_s \gtrsim 2^{10}$ it collapses there to $\mathbb{E}_c[S] = \frac{\alpha}{2} G(\nu)$ up to a $q_s$-independent $O(0.1)$-bit correction (the key-conditioned tilt is likewise linear; verified numerically); the small-$q_s$ endpoint of Table 3 is evaluated with the exact cumulant. $\square$
L000568 | 
L000569 | **Where the bound applies: the box must overhang.** Lemma 4, and with it (3), needs the summed-nonce support to overhang the acceptance box by $\beta$, so the box cuts off the support edge and every Rényi order stays finite. This holds exactly when the adversary knows no nonce shares: the revealed nonce is then $\mathrm{IH}(\nu)$ on the full $[-\gamma_1, \gamma_1]$. Two regimes follow.
L000570 | 
L000571 | * The external view (both profiles). An adversary holding no nonce shares – an outside observer of either profile – sees the accepted signatures, carrying the full $\nu$-share sum, in the overhang regime. Then (3) governs and (Table 3) certifies $\approx 116-118$ bits at each level's operational cap at the table's $\nu=3$ ($\approx 114-116$ at $\nu=2$; $\approx 112-121$ at the table's reference $q_s=2^{14}$).
L000572 | <!-- page 0024 end -->
L000573 | 
L000574 | <!-- page 0025 start -->
L000575 | * *Insiders* (MPC committee members, TEE signer coalitions). A party knowing $t$ of the $\nu$ shares subtracts its own contributions from the response, leaving the conditional nonce $\text{IH}(m)$, $m = \nu - t$, whose support $\pm m\gamma_1/\nu$ retracts strictly inside the box. The edge is re-exposed, $R_\alpha$ diverges for $\alpha \ge 1 + \frac{1}{m-1}$, and the same optimization caps the certificate at $\frac{\alpha-1}{\alpha}\lambda \le \lambda/m$. For a corrupt minority of a $\nu = 2T-1$ committee, $t = T-1$ and $m = T$, a ceiling of $\lambda/T$: $\lambda/2 = 64$ bits at $T=2$ ($\nu=3$), about 42.7 bits at $T=3$ ($\nu=5$); the honest majority keeps $m \ge 2$, so the insider ceiling stays positive. In the TEE profile a coalition of $T-1$ of the $T$ signers leaves $m=1$, a shifted *uniform* residual whose support edge no Rényi order survives: there the box argument certifies nothing. These are limits of the box argument, not known attacks: an MPC minority insider's own informative event (a residual coordinate beyond its $\text{IH}(m)$ support, its excess attributable to the honest secret; computed exactly at the $m=2$ worst case) has expected count $\approx 2^{-4.4}/2^{-4.6}/2^{-5.0}$ over a full key lifetime (Appendix H), no insider attack below the operational cap is known at any of these views, and a tight insider bound (nonce smoothing, or an adaptive box) is left open.
L000576 | 
L000577 | *Remark 1 (Extension to malicious adversaries).* The game sequence above applies unchanged when the corrupt parties deviate arbitrarily from the protocol (Definition 1 already permits this). At each transition the corrupt parties' contributions are known to the adversary and factor out:
L000578 | 
L000579 | * *Game 0 $\to$ 1.* The public key decomposes as $\mathbf{t} = \mathbf{A}(\mathbf{s}_{1,\text{hon}}+\mathbf{s}_{1,\text{cor}}) + (\mathbf{s}_{2,\text{hon}}+\mathbf{s}_{2,\text{cor}})$; the adversary subtracts the known $\mathbf{s}_{1,\text{cor}}, \mathbf{s}_{2,\text{cor}}$, reducing key hiding to M-LWE on the honest (short) secrets.
L000580 | * *Game 1 $\to$ 2.* In each signing session the adversary subtracts its known nonce and key contributions, observing $\mathbf{z}-\mathbf{y}_{\text{cor}}-c\mathbf{s}_{1,\text{cor}} = \mathbf{y}_{\text{hon}} + c\mathbf{s}_{1,\text{hon}}$, a shifted observation of $\mathbf{y}_{\text{hon}} \sim \text{IH}(m)$. The corrupt contribution is the same constant in both measures and does not enter the Rényi divergence; the insider ceiling $\lambda/m$ above applies directly.
L000581 | * *Game 2 $\to$ 3.* SelfTargetMSIS extraction is straight-line and adversary-behaviour-independent. In the MPC profile no zero-knowledge proofs are needed for this: well-formedness of the corrupt contributions is extractable by honest-majority interpolation ($N \ge 2T-1$: the honest parties hold $\ge T$ evaluations of every corrupt degree-($T-1$) sharing), with the DKG instantiation itself deferred; in the TEE profile that extraction role falls to the key-generation proofs of §7.5. ZK-extractable inputs are otherwise required only for simulation-based transcript privacy (§G) and for identifiable abort. The certificate covers the accepted-transcript view; the MPC coordinator's rejected-response view is bounded separately (item 3 of the Game 2 mechanism above).
L000582 | 
L000583 | **Corollary 2 (The $\lambda$-versus-$H(\mathbf{s}_1)$ gap).** In the overhang regime the proof wall $Q_{\max}$ and the attack wall $4/(J(\nu)\tau)$ of Theorem 3 satisfy
L000584 | 
L000585 | $$
L000586 | \frac{4/(J(\nu)\tau)}{Q_{\max}} = \frac{2 n_{\ell} \sigma^2}{\lambda \ln 2},
L000587 | $$
L000588 | 
L000589 | independent of $J(\nu)$ and of the committee count: a per-level constant $2^{5.5}/2^{7.6}/2^{6.3}$ (ML-DSA-44/65/87, evaluated at the key-generation mean $n_\ell\sigma^2$). The two walls measure different things. Distinguishing the transcript from its simulation costs $O(\lambda)$ bits of accumulated leakage; recovering $\mathbf{s}_1$, hence forging, costs $\Theta(n_\ell\sigma^2) \gg \lambda$ bits of accumulated information. Between the walls the transcript already fails the box closeness the simulation needs while no key recovery is yet possible; certifying to the attack wall would require asserting that the accumulated leakage is not forging-useful until $\mathbf{s}_1$ is recovered, which is exactly the attack's hardness.
L000590 | 
L000591 | We therefore argue that no black-box reduction to Module-LWE and SelfTargetMSIS closes the gap: a barrier argument for the natural reduction class, short of a meta-reduction (Remark 2).
L000592 | 
L000593 | *Remark 2 (Scope and open constants).* The Fisher information $J(\nu)$ is computed from the continuous $\text{IH}(\nu)$ envelope (closed-form at $\nu=2, 3$; Lemma 4) and cross-checked against a discrete-score sum and a direct integral, agreeing to within the discreteness gap: $\lesssim 10^{-3}$ relative at $\nu=2$ and $\approx 4 \times 10^{-6}$ at $\nu=3$ (edge-dominated), shifting the table's entries by $< 0.01$ bits and absorbed in its rounding. And (3) charges all accumulated leakage as potentially forging-useful; a non-black-box argument that only $\mathbf{s}_1$-recovery enables a forgery would move the certified wall toward the attack wall, but is unproven and would itself be the assumption named in
L000594 | <!-- page 0025 end -->
L000595 | 
L000596 | <!-- page 0026 start -->
L000597 | **Table 3:** The upper bound in the overhang regime (the external view), by level, at the committee share count $\nu=3$ with its matched $J(3)$. $\lambda_{\text{prov}}$ is the certificate of (3) at the reference $q_s = 2^{14}$; the proof wall is its zero crossing; the attack wall is the $\nu$-matched $4/(J(3)\tau)$ of Theorem 3 (§8.1 quotes the two-share case $\nu=2$, 0.6–0.7 bits lower); the gap is their $J$-independent ratio. Insider views fall in the retracted regime (ceiling $\lambda/m$ for $m \ge 2$; nothing at $m=1$), treated above.
L000598 | 
L000599 | ![](figures/picture_p0026_02.png)
L000600 | 
L000601 | Exact box $R_\alpha$, $\alpha$ optimized on an integer grid; code archived with the artifact.
L000602 | 
L000603 | The gap is the $J$-independent ratio $2n_\ell\sigma^2/(\lambda \ln 2)$, computed exactly; individual walls are rounded to one decimal.
L000604 | 
L000605 | Corollary 2. The machine-checked write-up, the insider tightening (the MPC committee and TEE signer-coalition views), and the full-concurrency treatment (open, as for FROST without its binding factor) accompany the extended version.
L000606 | 
L000607 | E Carry-necessity: full proof
L000608 | 
L000609 | We prove Theorem 5. Identify $R_q \cong \mathbb{Z}_q^{256}$ coordinate-wise, so $\text{HighBits} = h^{\times nk}$ for the scalar map $h: \mathbb{Z}_q \to \{0, \dots, m-1\}$ ($m = (q-1)/\alpha \ge 16$), and $h$ is non-constant (property (P)). Model assumptions: (A1) $\mathbf{A}$ injective; (A2) $\varphi$ an explicit $\mathbb{Z}_q$-linear map given by a known matrix $\Phi \in \mathbb{Z}_q^{d \times n\ell}$; (A4) a public trapdoor-free $\psi$ with $w_1(\mathbf{y}) = \psi(\varphi(\mathbf{y}))$ for all $\mathbf{y}$; (A5) hiding, i.e. a simulator $S$ with $S(w_1(\mathbf{y})) \approx \varphi(\mathbf{y})$.
L000610 | 
L000611 | **Lemma 5 (Cyclic invariance).** Let $V \le \mathbb{Z}_q^{nk}$ be a subspace and $u \in V$. If $\text{HighBits}(v + u) = \text{HighBits}(v)$ for all $v \in V$, then $u = 0$.
L000612 | 
L000613 | *Proof.* Suppose $u \ne 0$ and pick a coordinate $j$ with $a := u_j \ne 0$. Since $V$ is a subspace, $tu \in V$ for all $t \in \mathbb{Z}_q$; evaluating the hypothesis at $v = tu$ and reading coordinate $j$ gives $h((t+1)a) = h(ta)$ for all $t$. As $q$ is prime and $a \ne 0$, $a$ is a unit, so $x \mapsto x+a$ is a single $q$-cycle on $\mathbb{Z}_q$; chaining over $t = 0, \dots, q-1$ makes $h$ constant on $\{0, a, \dots, (q-1)a\} = \mathbb{Z}_q$, contradicting (P). Hence $u = 0$. $\square$
L000614 | 
L000615 | The line $\{tu\}$ lies entirely in $V = \text{Im}(\mathbf{A})$, and on it coordinate $j$ already runs through all of $\mathbb{Z}_q$; so injectivity of $\mathbf{A}$ suffices and surjectivity of $\mathbf{A}\mathbf{y}$ is not needed.
L000616 | 
L000617 | **Lemma 6.** $\ker \varphi \subseteq \ker \mathbf{A}$.
L000618 | 
L000619 | *Proof.* Let $k \in \ker \varphi$. For every $\mathbf{y}$, $\varphi(\mathbf{y} + k) = \varphi(\mathbf{y})$, so by (A4) $w_1(\mathbf{y} + k) = w_1(\mathbf{y})$, i.e. $\text{HighBits}(\mathbf{A}\mathbf{y} + \mathbf{A}k) = \text{HighBits}(\mathbf{A}\mathbf{y})$. Putting $v = \mathbf{A}\mathbf{y} \in V = \text{Im}(\mathbf{A})$ and $u = \mathbf{A}k \in V$, Lemma 5 gives $\mathbf{A}k = 0$, i.e. $k \in \ker \mathbf{A}$. $\square$
L000620 | 
L000621 | *Injectivity forces a leak.* By (A1) $\ker \mathbf{A} = \{0\}$, so $\ker \varphi = \{0\}$ and $\varphi$ is injective; $\Phi$ then has full column rank and an explicit left inverse $\Phi^+$, so from the broadcast $z = \Phi\mathbf{y}$ anyone recovers $\mathbf{y} = \Phi^+z$. Since $w_1 = \text{HighBits} \circ \mathbf{A}$ is massively non-injective (range $\le m^{nk} \ll q^{n\ell}$ = domain), pick $\mathbf{y}_0 \ne \mathbf{y}_1$ with $w_1(\mathbf{y}_0) = w_1(\mathbf{y}_1) =: \omega$; the real broadcasts $\varphi(\mathbf{y}_0) \ne \varphi(\mathbf{y}_1)$ are two distinct points, and no simulator $S(\omega)$ can be statistically close to both (they are at distance 1; the distinguisher “output 1 iff $\Phi^+z = \mathbf{y}_0$” separates them). So (A5) fails even against an unbounded simulator: the broadcast leaks strictly more about $\mathbf{y}$ than $w_1$ does. This proves Theorem 5.
L000622 | 
L000623 | **Boxed-nonce regime.** The argument above is unconditional for a wide (coset-covering) nonce. For the ML-DSA boxed nonce $\mathbf{y} \in B = \{\|\mathbf{y}\|_\infty < \gamma_1\}$ the cyclic sweep leaves $B$, and the result holds with high probability over key generation under a mild expansion hypothesis on $\mathbf{A}$: for every $0 \ne k \in \ker \varphi$ with a box pair, some coordinate of $\mathbf{A}k$ has magnitude $\ge 2\gamma_2$, giving a single-step boundary crossing (for pseudorandom $\mathbf{A}$ this fails only with probability $\le (2/m)^{nk}$).
L000624 | 
L000625 | Picture OCR: [picture_p0026_02](figures/picture_p0026_02_ocr.md)
L000626 | <!-- page 0026 end -->
L000627 | 
L000628 | <!-- page 0027 start -->
L000629 | **Why $g^{(\cdot)}$ is not a counterexample.** The discrete-log map is excluded on two independent grounds: it is not an explicit invertible $\mathbb{Z}_q$-map (its inverse is the discrete log), so (A2) and the left-inverse leak do not apply; and there is no efficient $\psi$ that exposes HighBits from $g^x$ (extracting high bits of a discrete log is as hard as the discrete log). This is exactly why the FROST template ports to Schnorr (whose challenge reads off the opaque group element) but not to ML-DSA, whose challenge needs the rounded pre-image.
L000630 | 
L000631 | ## F Semi-honest simulation
L000632 | 
L000633 | The emitted signature $\sigma = (c, \mathbf{z}, \mathbf{h})$ already carries the $\mathbf{s}_1$ channel (through $\mathbf{z}$) and the $\mathbf{s}_2$ channel (through $\mathbf{h}$), so both are available to any simulator given $\sigma$. The only value a semi-honest party opens beyond $\sigma$ is the fuzzy $r_0$ of CEF, and by Lemma 3 that reduces to the coarse quotient $\lfloor B/\alpha \rfloor$. This makes the semi-honest view simulatable up to that residual (and the online rejected-attempt observations, the same $\mathbf{s}_1$ channel).
L000634 | 
L000635 | **Proposition 3 (Semi-honest simulation).** Let $\mathcal{A}$ semi-honestly corrupt at most $T-1$ parties (of which those in $C$ form a minority $|C'| < |C|/2$). There is a PPT simulator that, given $(\mathbf{pk}, \sigma)$ and the corrupted parties' inputs and randomness, outputs a view computationally indistinguishable from $\mathcal{A}$'s real view in a signing session, up to the $q_s$-bounded MPC residuals of §8: the coarse quotient $\lfloor B/\alpha \rfloor$ of the CEF opening (one per run, $\approx 3.15$ per emitted signature; per-key wall $\ge 2^{28.2}$, non-binding) together with the rejected-attempt response observations. In the TEE profile $B$ is never opened and the simulation is exact from $(\mathbf{pk}, \sigma)$.
L000636 | 
L000637 | *Proof.* $\mathcal{A}$'s view is (i) the CEF secure-multiplication and comparison intermediates; (ii) the masked broadcasts $r_{0,h} + \rho_h, \tilde{H}_h$ and the opened $B$; (iii) the opened BCC bit and the commitment com; (iv) the online reveals $w_1, \{\mathbf{z}_h\}, \mathbf{z}, \sigma$. We simulate each. (i) The secret-shared multiplication and comparison gates are semi-honest secure, so their intermediates come from the standard honest-majority gate simulator, revealing nothing beyond the gate outputs handled below. (ii) By Lemma 3, the individual masked broadcasts $\tilde{H}_h$ and $r_{0,h} + \rho_h + \mathbf{mask}_h^L$ are pairwise one-time pads and $B \bmod \alpha$ is a full-stripe one-time pad, even given the corrupt parties' own masks, so the simulator draws them uniformly; the only real information not so reproduced is the coarse quotient $\lfloor B/\alpha \rfloor$, the charged residual. (iii) The BCC bit is key- and message-independent (§4), hence a public function of the accepted nonce, and com is a hiding commitment to the public $w_1$, simulated by committing to the $w_1$ read from $\sigma$. (iv) $w_1 = \text{UseHint}(\mathbf{h}, \mathbf{Az} - c\mathbf{t}_1 2^d, \alpha)$ is recovered from $\sigma$. The online sharing $\mathbf{z}_i = \mathbf{y}_i + c\mathbf{s}_{1,i}$ is degree-$(T-1)$, and the corrupt minority sees all $T$ broadcasts; but the polynomial's non-constant coefficients are the nonce-sharing randomness, fresh each session and a one-time pad on the $\mathbf{s}_1$-sharing coefficients, so the whole polynomial reveals only $\mathbf{z} = \sum_i \lambda_i \mathbf{z}_i$ about $\mathbf{s}_1$, which $\sigma$ already carries. The simulator samples the honest openings from this residual randomness subject to $\mathbf{z}$ and the corrupt evaluation points, matching the real joint law. Corrupt parties outside $C$ additionally hold, for each honest committee member $h$, the evaluation $g_h(j)$ at their index $j$ (sent during the nonce DKG). The corrupt parties hold at most $T-1$ evaluations of each honest $g_h$ in total; since $g_h$ has degree $T-1$, its non-constant coefficients are fresh uniform randomness that one-time-pads any $T-1$ evaluations (a Vandermonde bijection at distinct nonzero integer points, whose pairwise differences are units in $\mathbb{R}_q$), making them jointly uniform and independent of the free term $\hat{y}_h$ and of everything else in the view. The simulator draws them uniformly at random. Composing, the view is reproduced from $(\mathbf{pk}, \sigma)$ and the corrupt inputs except for the coarse quotient $\lfloor B/\alpha \rfloor$ and the rejected-attempt observations, both $q_s$-bounded (§8) and non-binding (wall $\ge 2^{28.2}$, resp. the same $\mathbf{s}_1$ channel already charged), so semi-honest security holds for $q_s \le Q_{\text{cap}}$. In the TEE profile the enclave runs CEF internally and never opens $B$, so step (ii) is vacuous and the simulation is exact. $\square$
L000638 | 
L000639 | ## G Malicious-model security
L000640 | 
L000641 | **Unforgeability.** EUF-CMA against a malicious adversary is established by Remark 1: the game sequence of Theorem 4 extends directly because each transition operates on honest-party
L000642 | <!-- page 0027 end -->
L000643 | 
L000644 | <!-- page 0028 start -->
L000645 | randomness, from which the corrupt contributions factor out as known shifts. The operative bound is the insider ceiling $\lambda/m$ ($m$ honest nonce shares) from the overhang analysis of §D, with the MPC coordinator's rejected-response view bounded separately (item 3 there). The required well-formedness of corrupt contributions is extractable by honest-majority interpolation in the MPC profile, and falls to the key-generation proofs of §7.5 in the TEE profile; no assumptions beyond Module-LWE and SelfTargetMSIS are used.
L000646 | 
L000647 | **Simulation-based transcript privacy.** The malicious lift of Proposition 3 requires additionally that the simulator *extract* each corrupt party's effective input despite arbitrary deviations. This is the standard *extract-then-simulate* paradigm: run ZK extractors on the corrupt parties' DKG and nonce-generation messages; if extraction succeeds and the inputs are well-formed, invoke the semi-honest simulator with the extracted inputs; if not, abort with blame from the authenticated offline transcript (before the online round, so Blame never opens a post-$\mathbf{z}$ nonce). The closure conditions of §7.5 specify the mechanisms:
L000648 | 
L000649 | * authenticated offline transcripts and pre-online fault attribution;
L000650 | * an offline hiding-and-binding commitment to the $w_1$-shares (binding the Round-1 reveal);
L000651 | * authenticated multiplication in CEF;
L000652 | * proof-of-possession and range/well-formedness proofs in key generation (for extractability). Each severs one of a pair of revealed values whose join would determine the key. The one residual gap is online $\mathbf{z}_h$ attribution: a corrupt party sending a malformed $\mathbf{z}_h$ causes abort (self-verification blocks a forged output) but per-party culprit identification requires a verifiable-$\mathbf{z}_h$ proof, which we defer. The complete simulation-based proof accompanies the extended version.
L000653 | 
L000654 | H Empirical measurements
L000655 | 
L000656 | The offline BCC pass rate and the online first-attempt success rate were measured by running the reference implementation (the talus-tee crate) end to end: for each level we generated a batch of nonces through the nonce DKG, applied the BCC filter, and ran one distributed online signing attempt per BCC-passing nonce, on a distinct message, classifying each outcome ($T = 3, N = 5$, fixed seeds; the harness is archived with the artifact).
L000657 | 
L000658 | **Table 4:** Measured offline BCC pass rate and online first-attempt success rate. Online failures are *entirely* hint-weight rejections: the $\mathbf{z}$-norm check did not fire in any of the $\approx 33,000$ online attempts, because the summed (Irwin-Hall) nonce is concentrated well inside the $\gamma_1 - \beta$ bound.
L000659 | 
L000660 | ![](figures/picture_p0028_07.png)
L000661 | 
L000662 | The BCC rates match the analytic $p_{\text{BCC}} = (1 - \beta/\gamma_2)^{n_k}$ of Proposition 1 to within 0.3%. That the online residual is purely hint-weight (never $\mathbf{z}$-norm) is a by-product of the same nonce concentration that Theorem 3 charges *against* security: the concentration that lightens the $\mathbf{z}$-norm tail is exactly the non-flatness that yields $I > 0$.
L000663 | 
L000664 | **Exact rejected-response exposure.** Complementing the measurement, we compute *exactly* (not by sampling) the tail masses of $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ under the committee share model ($\nu=3$ shares uniform on $[-\gamma_1/\nu+1, \gamma_1/\nu]$, average-case key): the closed-form $\text{IH}(3)$ edge tails combined with the exact PMF of $(c\mathbf{s}_1)_j$ give, per session, a $\mathbf{z}$-norm-band probability of $2^{-22.1}/2^{-23.7}/2^{-25.4}$ (band $\gamma_1-\beta < |z_j| \le \gamma_1$; the $\ge$ convention shifts entries by $< 0.1$ bit) and an over-$\gamma_1$ probability of $2^{-32.5}/2^{-34.7}/2^{-36.6}$ (ML-DSA-44/65/87), i.e. expected $< 2^{-9}$ resp. $< 2^{-19.4}$ occurrences over a full $Q_{\text{cap}}$ key lifetime; the analogous insider-residual overhang mass ($\text{IH}(2)$, exact support $[-2a+2, 2a]$) is $\approx 2^{-4.4}/2^{-4.6}/2^{-5.0}$ per key lifetime. These are closed-form combinatorial computations with no statistical error; the script is archived with the artifact. The measured
L000665 | 
L000666 | Picture OCR: [picture_p0028_07](figures/picture_p0028_07_ocr.md)
L000667 | <!-- page 0028 end -->
L000668 | 
L000669 | <!-- page 0029 start -->
L000670 | 0/33,000 z-norm firings above match the predicted expectation ($\approx 2^{-8.1}$ for that mixed batch), and the hint-weight-only failure profile is exactly what the computation predicts. A larger implementation-level probe, $10^8$ signing sessions run end to end through the talus-tee crate over twelve independent keys (harness archived), observed 12 z-norm rejections against $\approx 7$ predicted by the key-averaged model, Poisson-consistent ($p \approx 0.07$); the implementation thus reproduces a $2^{-24}$-per-session tail at the predicted rate. We stress the scope of this table: it is evidence for the construction's round count and acceptance rates, not for the upper bound of §8.2. That bound's load-bearing constant $J(\nu)$ (through the per-session divergence of Lemma 4) is analytic, not empirical: it is computed in Appendix D (a machine-checked write-up is planned), and no amount of signing-rate measurement bounds a forger's advantage.
L000671 | 
L000672 | References
L000673 | 
L000674 | [BCK$^{+22}$] Mihir Bellare, Elizabeth Crites, Chelsea Komlo, Mary Maller, Stefano Tessaro, and Chenzhi Zhu. Better than advertised security for non-interactive threshold signatures. In *Advances in Cryptology — CRYPTO 2022*, volume 13510 of *Lecture Notes in Computer Science*, pages 517–550. Springer, 2022. https://eprint.iacr.org/2022/833.
L000675 | 
L000676 | [BdCE$^{+26}$] Alexander Bienstock, Leo de Castro, Daniel Escudero, Antigoni Polychroniadou, and Akira Takahashi. Quorus: Efficient, scalable threshold ML-DSA signatures from MPC. Cryptology ePrint Archive, Paper 2025/1163 (revised 2026-01-28), 2026. Available from World Wide Web: https://eprint.iacr.org/2025/1163.
L000677 | 
L000678 | [BDE$^{+18}$] Jonathan Bootle, Claire Delaplace, Thomas Espitau, Pierre-Alain Fouque, and Mehdi Tibouchi. LWE without modular reduction and improved side-channel attacks against BLISS. In *Advances in Cryptology — ASIACRYPT 2018*, volume 11272 of *Lecture Notes in Computer Science*. Springer, 2018. https://eprint.iacr.org/2018/822.
L000679 | 
L000680 | [BLL$^{+21}$] Fabrice Benhamouda, Tancrède Lepoint, Julian Loss, Michele Orrù, and Mariana Raykova. On the (in)security of ROS. In *Advances in Cryptology — EUROCRYPT 2021*, volume 12696 of *LNCS*, pages 33–53, 2021.
L000681 | 
L000682 | [CdPE$^{+26}$] Sofía Celi, Rafaël del Pino, Thomas Espitau, Guilhem Niot, and Thomas Prest. Efficient threshold ML-DSA. Cryptology ePrint Archive, Paper 2026/013, 2026. Available from World Wide Web: https://eprint.iacr.org/2026/013. To appear at USENIX Security '26.
L000683 | 
L000684 | [CS19] Daniele Cozzo and Nigel P. Smart. Sharing the LUOV: Threshold post-quantum signatures. In *Cryptography and Coding (IMACC 2019)*, volume 11929 of *LNCS*, pages 128–153, 2019.
L000685 | 
L000686 | [DEF$^{+19}$] Manu Drijvers, Kasra Edalatnejad, Bryan Ford, Eike Kiltz, Julian Loss, Gregory Neven, and Igors Stepanovs. On the security of two-round multi-signatures. In *IEEE Symposium on Security and Privacy (S&P)*, pages 1084–1101, 2019. https://eprint.iacr.org/2018/417.
L000687 | 
L000688 | [DKL$^{+18}$] Léo Lucas, Eike Kiltz, Tancrède Lepoint, Vadim Lyubashevsky, Peter Schwabe, Gregor Seiler, and Damien Stehlé. CRYSTALS-Dilithium: A lattice-based digital signature scheme. *IACR Transactions on Cryptographic Hardware and Embedded Systems*, 2018(1):238–268, 2018.
L000689 | 
L000690 | [DKLS25] Antonín Dufka, Semjon Kravtšenko, Peeter Laud, and Nikita Snetkov. Trilithium: Efficient and universally composable distributed ML-DSA signing. Cryptology ePrint Archive, Paper 2025/675, 2025. Available from World Wide Web: https://eprint.iacr.org/2025/675. 2-party protocol; requires trusted Correlated Randomness Provider.
L000691 | <!-- page 0029 end -->
L000692 | 
L000693 | <!-- page 0030 start -->
L000694 | [dPKPR24] Rafaël del Pino, Shuichi Katsumata, Thomas Prest, and Mélissa Rossi. Raccoon: A masking-friendly signature proven in the probing model. In *Advances in Cryptology – CRYPTO 2024*, volume 14920 of *Lecture Notes in Computer Science*, pages 409–444. Springer, 2024.
L000695 | 
L000696 | [KG21] Chelsea Komlo and Ian Goldberg. FROST: Flexible round-optimized Schnorr threshold signatures. In *Selected Areas in Cryptography (SAC 2020)*, volume 12804 of *Lecture Notes in Computer Science*, pages 34–65. Springer, 2021.
L000697 | 
L000698 | [KLS18] Eike Kiltz, Vadim Lyubashevsky, and Christian Schaffner. A concrete treatment of Fiat–Shamir signatures in the quantum random-oracle model. In *Advances in Cryptology – EUROCRYPT 2018*, volume 10822 of *Lecture Notes in Computer Science*, pages 552–586. Springer, 2018.
L000699 | 
L000700 | [Nat24] National Institute of Standards and Technology. FIPS PUB 204: Module-Lattice-Based Digital Signature Standard. Federal Information Processing Standards Publication FIPS PUB 204, National Institute of Standards and Technology (NIST), 2024. Available from World Wide Web: https://csrc.nist.gov/pubs/fips/204/final.
L000701 | 
L000702 | [Nio26] Guilhem Niot. P045 reference paper. IACR Cryptology ePrint Archive, Paper 2026/1386, 2026. https://eprint.iacr.org/2026/1386.
L000703 | 
L000704 | [PMS26] Alice Pellet-Mary and Michel Seck. On the properties of HighBits and LowBits functions and their applications. IACR Cryptology ePrint Archive, Paper 2026/895, 2026. https://eprint.iacr.org/2026/895.
L000705 | 
L000706 | [Sha79] Adi Shamir. How to share a secret. *Commun. ACM*, 22(11):612–613, 1979.
L000707 | 
L000708 | [Wag02] David Wagner. A generalized birthday problem. In *Advances in Cryptology – CRYPTO 2002*, volume 2442 of *Lecture Notes in Computer Science*, pages 288–304. Springer, 2002.
L000709 | 
L000710 | [YLW25] Lianglin Yan, Ming Luo, and Mingsheng Wang. Speedup signing: pre-rejection sampling towards Dilithium. *Cybersecurity*, 8(1):10, 2025.
L000711 | <!-- page 0030 end -->
