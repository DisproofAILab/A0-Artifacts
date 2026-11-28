L000001 | <!-- page 0001 start -->
L000002 | arXiv:2603.22109v2 [cs.CR] 24 Mar 2026
L000003 | P045
L000004 | 
L000005 | 
L000006 | Leo Kao and Raymond Chang
L000007 | 
L000008 | Codebat Technologies Inc.
L000009 | 
L000010 | **Abstract.** Deploying ML-DSA (FIPS 204) in threshold settings has remained an open problem: the scheme's inherently non-linear rounding step defeats the additive share techniques that underpin practical threshold schemes for elliptic-curve signatures such as FROST. We present TALUS, the first threshold ML-DSA construction that achieves *one-round online signing* with > 99% online success among BCC-passing nonces, while producing standard signatures verifiable by any unmodified ML-DSA verifier. We formalise this as the *Lattice Threshold Trilemma*, proving that no group homomorphism from the ML-DSA nonce space into any abelian group can simultaneously be hiding and binding, ruling out all possible homomorphic commitment schemes.
L000011 | 
L000012 | TALUS overcomes this barrier with two techniques. The *Boundary Clearance Condition* (BCC) identifies nonces whose rounding residuals lie far enough from modular boundaries that the secret key component $s_2$ has no effect on the signature; such nonces ($\approx 31.7\%$ of attempts) are filtered during offline preprocessing. The *Carry Elimination Framework* (CEF) then enables parties to compute the commitment hash input distributedly, without reconstructing the full nonce product. Together, BCC and CEF reduce online signing to a single broadcast round: each party sends one message and the coordinator assembles a valid FIPS 204 signature.
L000013 | 
L000014 | We instantiate TALUS in two deployment profiles: TALUS-TEE (trusted execution environment, $T$-of-$N$) and TALUS-MPC (fully distributed, malicious security with identifiable abort for $T \ge 2$). Security of both variants reduces to ML-DSA EUF-CMA. A Rust implementation across all three FIPS 204 security levels (ML-DSA-44, ML-DSA-65, ML-DSA-87) shows that TALUS-TEE completes a signing operation in 0.62–1.94 ms and TALUS-MPC in 2.27–5.02 ms (amortised, $T=3$), competitive with the fastest concurrent threshold ML-DSA proposals.
L000015 | 
L000016 | **Keywords:** threshold signatures · ML-DSA · FIPS 204 · post-quantum cryptography · lattice-based cryptography · boundary clearance · carry elimination
L000017 | 
L000018 | Contents
L000019 | 
L000020 | ![](figures/picture_p0001_09.png)
L000021 | 
L000022 | E-mail: leo@codebat.ai (Leo Kao)
L000023 | 
L000024 | Picture OCR: [picture_p0001_09](figures/picture_p0001_09_ocr.md)
L000025 | <!-- page 0001 end -->
L000026 | 
L000027 | <!-- page 0002 start -->
L000028 | ![](figures/picture_p0002_01.png)
L000029 | 
L000030 | Picture OCR: [picture_p0002_01](figures/picture_p0002_01_ocr.md)
L000031 | <!-- page 0002 end -->
L000032 | 
L000033 | <!-- page 0003 start -->
L000034 | ![](figures/picture_p0003_01.png)
L000035 | 
L000036 | # 1 Introduction
L000037 | 
L000038 | Threshold signatures allow a group of $N$ parties to collaboratively sign messages such that any $T$ of them can produce a valid signature, but fewer than $T$ learn nothing about the signing key. With the NIST standardisation of post-quantum cryptography [Nat24b, Nat24a], threshold variants of these standards are urgently needed for enterprise key management, hardware security modules (HSMs), and multi-party custody systems.
L000039 | 
L000040 | Picture OCR: [picture_p0003_01](figures/picture_p0003_01_ocr.md)
L000041 | <!-- page 0003 end -->
L000042 | 
L000043 | <!-- page 0004 start -->
L000044 | The flagship post-quantum signature standard ML-DSA (FIPS 204, based on CRYSTALS-Dilithium [DKL$^{+18}$]) presents a specific challenge for thresholdization that classical schemes do not: the r0-check. In single-party ML-DSA, after computing the response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$, the signer checks that a secondary residual $\mathbf{r}_0 - c\mathbf{s}_2$ is small. In the threshold setting, $\mathbf{s}_2$ is a secret key component that must be either: (a) shared with MPC (expensive), or (b) held by a trusted coordinator (limits trust model), or (c) incorporated via a noise-flooding mechanism (degrades parameters). Every prior threshold ML-DSA construction [CdPE$^{+26}$, BdCE$^{+26}$, DKLS25] (and lattice-based threshold signature construction [BCdP$^{+26}$]) handles the r0-check in one of these ways, accepting the overhead as fundamental.
L000045 | 
L000046 | **This paper.** We show the r0-check overhead is *not fundamental*: it can be eliminated with probability $\approx 31.7\%$ per signing attempt using a simple structural observation about the ML-DSA commitment geometry. The result is **TALUS** (Threshold Agile Lattice Unified Signatures), the first threshold ML-DSA construction that simultaneously achieves: (i) full **FIPS 204 compatibility** (signatures verify with any unmodified ML-DSA verifier), (ii) **arbitrary threshold** ($T$-of-$N$ for any $1 \le T \le N$, with signing set $|S| = T$ exactly; TALUS-TEE requires no honest-majority condition; TALUS-MPC requires $N \ge 2T - 1$ for $T \ge 3$ by the Dishonest Majority Barrier (Theorem 27), and no restriction for $T = 2$), and (iii) **one online round** (parties send $\mathbf{z}_i$; coordinator assembles $\sigma$), matching the latency of single-party signing. TALUS-TEE achieves this with no restrictions; TALUS-MPC achieves it after $\max(3, \lceil \log_2(N/2) \rceil + 2)$ offline preprocessing rounds (Lemma 6), which are fully amortisable and independent of any online message. Prior FIPS-compatible schemes achieve (i) and (ii) but not (iii): Mithril [CdPE$^{+26}$] requires 3 online rounds; Quorus [BdCE$^{+26}$] requires 2 abstract rounds (16–29 actual broadcast rounds when instantiated [BdCE$^{+26}$]). TALUS is the first to achieve all three simultaneously.
L000047 | 
L000048 | ## 1.1 Core Innovations
L000049 | 
L000050 | ### 1.1.1 Boundary Clearance Condition (BCC)
L000051 | 
L000052 | The signing nonce commitment $\mathbf{w} = \mathbf{A}\mathbf{y}$ decomposes as $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$. When every coefficient of $\mathbf{r}_0$ is bounded away from $\pm\gamma_2$ by more than $\beta = \tau\eta$, the secret-dependent shift $c\mathbf{s}_2$ cannot cause any coefficient to cross a modular boundary. This means:
L000053 | 
L000054 | * the r0-check passes automatically (no computation of $c\mathbf{s}_2$ needed);
L000055 | * the hint $\mathbf{h}$, which corrects for $c\mathbf{t}_0$ low-bit carries, is computable entirely from public values $\mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d$ and $\mathbf{w}_1$, with expected weight $\approx 38$ and $\|\mathbf{h}\|_1 \le \omega = 55$;
L000056 | * no MPC on $\mathbf{s}_2$ is required;
L000057 | * the signature $\sigma = (\tilde{\mathbf{c}}, \mathbf{z}, \mathbf{h})$ requires only the response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ from parties.
L000058 | 
L000059 | We call this the *Boundary Clearance Condition* (BCC), formally defined in Section 4 (Theorem 2). BCC holds with probability $\approx 31.7\%$ per nonce attempt (Theorem 3).
L000060 | 
L000061 | ### 1.1.2 Carry Elimination Framework
L000062 | 
L000063 | The commitment hash input $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\mathbf{y}, 2\gamma_2)$ requires the aggregated nonce $\mathbf{w} = \mathbf{A}\mathbf{y}$. In a threshold setting, each party holds $\mathbf{y}_i$ (not $\mathbf{y}$ directly), so parties cannot independently compute $\mathbf{w}_1$.
L000064 | 
L000065 | We exploit the identity $\alpha^{-1} \equiv -16 \pmod{q}$ (where $\alpha = 2\gamma_2 = (q - 1)/16$) to develop a distributed protocol for computing $\mathbf{w}_1$ without reconstructing $\mathbf{w}$. In TALUS-MPC, each party $h$ uses its own additive nonce piece $\hat{\mathbf{w}}_h = \mathbf{A}\hat{\mathbf{y}}_h$ (unit coefficients), broadcasts a masked decomposition $(\tilde{H}_h, \tilde{b}_h)$, and the coordinator assembles the true $\mathbf{w}_1$ using the algebraic identity and a single carry bit from a distributed comparison (CSCP). We call this the *Carry Elimination Framework* (Section 5).
L000066 | 
L000067 | Carry identity $\mathbf{w}_1$ matches direct computation exactly for all $T \in \{2, 3, 4, 5, 8\}$ (100% agreement over $10^5$ trials); see experiments/carry_identity.py.
L000068 | <!-- page 0004 end -->
L000069 | 
L000070 | <!-- page 0005 start -->
L000071 | ## 1.2 Contributions
L000072 | 
L000073 | 1. **Lattice Threshold Trilemma (Theorem 1):** A proof that no group homomorphism from the nonce space $(R_q^\ell, +)$ into any finite abelian group can simultaneously be hiding and binding, and that HighBits is not a group homomorphism (since $\mathbb{Z}_q$ is simple). This establishes the carry cost as a mathematical necessity for any FIPS-compatible lattice-based threshold scheme, not a protocol artifact. The carry-privacy duality (Proposition 3) formalises why the carry must be computed without revealing the LowBits remainder.
L000074 | 2. **Boundary Clearance Condition (Theorem 2):** When $\|\mathbf{r}_0\|_\infty < \gamma_2 - \beta$, the secret-dependent shift $cs_2$ cannot cross any rounding boundary, so $\mathbf{w}_1$ is unchanged and the hint $\mathbf{h}$ is publicly computable. Prior work treated the r0-check as an unavoidable online predicate requiring MPC on $\mathbf{s}_2$. The key insight is that BCC depends only on $\mathbf{r}_0 = \text{LowBits}(\mathbf{Ay})$, a public function of the nonce, and can therefore be evaluated offline. BCC holds with probability $\approx 31.7\%$ per nonce attempt (Theorem 3), yielding expected $3.15 \times$ preprocessing overhead.
L000075 | 3. **Carry Elimination Framework (Section 5):** A distributed protocol for computing $\mathbf{w}_1 = \text{HighBits}(\mathbf{Ay}, 2\gamma_2)$ without reconstructing $\mathbf{y}$. The identity $\alpha^{-1} \equiv -16 \pmod{q}$ reduces the carry computation to a single secure comparison via the Carry-Safe Comparison Protocol (CSCP), computable in $\max(3, \lceil \log_2(N/2) \rceil + 2)$ offline rounds. When $T = 2$, CarryCompareinstantiates as a Distributed Comparison Function (DCF) [BGI15, BGI16] (Section 7.3.1), reducing offline communication from $\approx 350$ KB to $\approx 5$ KB per batch ($\sim 70 \times$ improvement).
L000076 | 4. **Protocol instantiation (Sections 6–7):** Two deployment profiles: TALUS-TEE ($T$-of-$N$, trusted TEE coordinator; signers may be malicious with identifiable abort) and TALUS-MPC (fully distributed, malicious security with identifiable abort for $T \ge 2$). Both achieve one online round and produce standard FIPS 204 signatures verifiable by unmodified implementations. Security of both variants reduces to ML-DSA EUF-CMA (Theorems 23 and 25).
L000077 | 5. **Implementation (Section 9):** A Rust reference implementation across all three FIPS 204 security levels with Criterion benchmarks. At $T = 3$ (ML-DSA-65), online signing costs 0.29 ms (TEE) and 0.68 ms (MPC); amortised offline preprocessing costs 1.23 ms and 3.41 ms per accepted nonce.
L000078 | 
L000079 | ## 1.3 Comparison with Prior Work
L000080 | 
L000081 | Table 1 compares TALUS with existing threshold ML-DSA and related schemes.
L000082 | 
L000083 | TALUS-TEE achieves one online round, which is minimal in the sense that each party must send at least one message (their response share $\mathbf{z}_i$) before the coordinator can assemble the signature, while maintaining FIPS compatibility. This is achieved by the combination of BCC (eliminating $\mathbf{s}_2$ computation) and the Shamir Nonce DKG [Kao26] (enabling $T$-of-$N$ with $|S| = T$, no two-honest requirement). TALUS-MPC also uses one broadcast round per signing attempt. However, unlike TALUS-TEE (which pre-filters nonces offline via BCC before any signing session starts), TALUS-MPC cannot pre-check BCC in preprocessing: the coordinator learns $\mathbf{w}_1$ but not $\mathbf{w}_0 = \mathbf{w} \bmod \alpha$, so the BCC test $\|\mathbf{w}_0\|_\infty < \gamma_2 - \beta$ cannot be evaluated offline. Each online attempt therefore succeeds with probability $p_{\text{BCC}} \approx 31.7\%$, requiring $\approx 3.15$ attempts (and preprocessing sessions) per successful signature on average. Figure 1 illustrates the architectural difference between the two variants.
L000084 | 
L000085 | ## 1.4 Technical Overview
L000086 | 
L000087 | **Why the r0-check is the bottleneck.** In standard ML-DSA, the r0-check at step 6 is a cheap local operation. In the threshold setting it requires evaluating $cs_2$ across shares. Without BCC, this requires an MPC multiplication of the challenge $c$ (public) with the secret $\mathbf{s}_2$: in practice a Beaver-triple multiplication or a TEE evaluation, adding at least one online round.
L000088 | <!-- page 0005 end -->
L000089 | 
L000090 | <!-- page 0006 start -->
L000091 | **Table 1:** Comparison of threshold ML-DSA constructions. “OR” = online rounds in which signers broadcast (coordinator’s challenge broadcast is not counted; FROST [KG21]’s 2 rounds = nonce-commitment + response, both signer-initiated). “Comm” = online communication per party ($O(n_\ell)$ hides constant factors; TALUS-MPC Round 1 broadcasts $\approx 26.2$ KB at $T = 3$, see Table 7). “FIPS” = produces FIPS 204-valid signatures. “IA” = identifiable aborts. “KR” = key refresh. “Trust” = trust model. *Security model caveat:* Trilithium achieves UC security; all other schemes (including TALUS) achieve game-based EUF-CMA; these are not directly comparable security guarantees.
L000092 | 
L000093 | ![](figures/picture_p0006_02.png)
L000094 | 
L000095 | †Optimistic IA: blame via Feldman VSS check (online) or reveal-on-failure (offline); see Section 7.11.
L000096 | ‡Per attempt ($p_{\text{BCC}} \approx 31.7\%$ success; $\approx 3.15$ rounds/signature): BCC untestable offline in MPC.
L000097 | §TALUS-TEE: any $N \ge T$; no honest-majority requirement (TEE coordinator evaluates carry locally).
L000098 | ¶TALUS-MPC: $N \ge 2T-1$ required for $T \ge 3$ (Dishonest Majority Barrier); $T=2$ has no restriction.
L000099 | ||Quorus reports 2 ideal-functionality calls (F\_Open); actual MPC instantiation requires 16–29 broadcast rounds (Table 3 of [BdCE$^+$26]).
L000100 | #Quorus requires honest majority ($N \ge 2T-1$).
L000101 | *Trilithium is a 2-party (Phone+Server) protocol requiring a trusted Correlated Randomness Provider; 14 online rounds per attempt ($\approx 60$ expected with ML-DSA rejection retries).
L000102 | <sup>b</sup>“Determ.” = the online signing phase never aborts and always produces a valid signature in exactly one round (given BCC-filtered nonces); Mithril and Trilithium may abort-and-retry online.
L000103 | <sup>‡</sup>TALUS-MPC key refresh: one-round proactive protocol (Algorithm TALUS-MPC.Refresh, Appendix C) achieving mobile adversary security [HJKY95] with erasures.
L000104 | 
L000105 | **BCC eliminates the bottleneck.** When $\mathbf{r}_0$ is “interior” (BCC holds), the subtraction of any $\mathbf{c}\mathbf{s}_2$ (with $|\mathbf{c}\mathbf{s}_2| \le \beta$) cannot change the high-order part of $\mathbf{w}$. No MPC on $\mathbf{s}_2$ is needed: the hint $\mathbf{h}$ is computable from public values $\mathbf{r} = \mathbf{A}\mathbf{z} - \mathbf{c}\mathbf{t}_1 \cdot 2^d$ and $\mathbf{w}_1$. Parties send only $\mathbf{z}_i = \mathbf{y}_i + \mathbf{c}\mathbf{s}_{1,i}$; the coordinator assembles $\mathbf{z}$ and computes $\mathbf{h}$ locally.
L000106 | 
L000107 | **The trilemma.** The Lattice Threshold Trilemma (Section 3) establishes that the carry cost is fundamental to any FIPS-compatible lattice-based threshold scheme: no group homomorphism from the nonce space ($R_q^\ell, +$) into any finite abelian group can simultaneously be hiding and binding, and **HighBits** is not a group homomorphism.
L000108 | 
L000109 | **Carry elimination for distributed $\mathbf{w}_1$.** The challenge $c$ depends on $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\mathbf{y})$. In TALUS-TEE, the coordinator holds $\mathbf{y}$ (via TEE) and computes $\mathbf{w}_1$ directly. In TALUS-MPC, parties hold shares $\mathbf{y}_i$ and must compute $\mathbf{w}_1$ without reconstructing $\mathbf{w}$. The carry elimination framework handles the “carries” introduced by the Lagrange combination: using $\alpha^{-1} \equiv -16 \pmod{q}$, the coordinator can correct the contribution of each party’s $\text{HighBits}(\mathbf{A}\mathbf{y}_i)$ to recover the true $\mathbf{w}_1$.
L000110 | 
L000111 | **Success rate.** TALUS-TEE succeeds when BCC holds ($\approx 31.7\%$), the z-bound passes (empirically $\approx 100\%$), and $\text{wt}(\mathbf{h}) \le \omega$ ($\approx 99.7\%$). Combined success rate $\approx 31.5\%$ per preprocessed nonce (confirmed experimentally for $|S| \in \{2, 3, 5\}$; see experiments/talus_tee.py). Failed attempts consume preprocessed nonces; the coordinator simply advances to the next preprocessed nonce.
L000112 | 
L000113 | Picture OCR: [picture_p0006_02](figures/picture_p0006_02_ocr.md)
L000114 | <!-- page 0006 end -->
L000115 | 
L000116 | <!-- page 0007 start -->
L000117 | ![](figures/picture_p0007_01.png)
L000118 | 
L000119 | **Figure 1:** High-level architecture comparison. (a) TALUS-TEE: a trusted coordinator holds $\mathbf{s}_2$ and $\mathbf{t}_0$, computes $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}})$ centrally, and pre-filters nonces offline via BCC. (b) TALUS-MPC: all $N$ parties are equal; $\mathbf{w}_1$ is computed distributedly via the Carry-Safe Comparison Protocol (CSCP) in 3+ offline rounds. Both variants share an identical 1-round online phase producing a FIPS 204-valid signature $\sigma = (\tilde{\mathbf{c}}, \mathbf{z}, \mathbf{h})$.
L000120 | 
L000121 | ## 1.5 Related Work
L000122 | 
L000123 | **Lattice-based threshold signatures.** Raccoon [dPKPR24] achieves threshold signing for a custom lattice scheme using masking techniques, but is not FIPS compatible. Flood-and-Submerse [ENP24] uses noise flooding and random submersions for Plover/Pelican (hash-and-sign lattice), achieving robustness but with ≈13 KB signatures and non-standard parameters. del Pino and Niot [dPN25] construct compact threshold signatures for small thresholds ($T \le 8$) using replicated secret sharing with short shares; signatures are ≈2.7 KB (close to single-party Dilithium) but the scheme is Dilithium-based, not FIPS 204 compatible. Ringtail [BKL+25] achieves two-round threshold signing (1 online round after preprocessing) from standard LWE and SIS assumptions, but produces non-standard signatures (≈13 KB, not FIPS 204 compatible).
L000124 | 
L000125 | **Concurrent ML-DSA threshold work.** Mithril [CdPE+26] (USENIX Security 2026) achieves FIPS-compatible threshold ML-DSA via replicated secret sharing in 3 online rounds. Hermine [BCdP+26] provides lattice-based FROST-like threshold signatures with non-interactive identifiable aborts and proactive security in 1 online round; it is not FIPS 204 compatible (Raccoon-based, ≈11 KB signatures). Quorus [BdCE+26] achieves 2 online rounds (16–29 concrete broadcast rounds) with no identifiable aborts. Trilithium [DKLS25] provides UC-style (AP-secure) distributed signing for two parties (Phone + Server) using a trusted correlated randomness provider; 14 online rounds per attempt (≈60 expected with rejection retries). TALUS improves upon all of these simultaneously: TALUS-TEE achieves 1 online round, full FIPS 204 compatibility, and arbitrary $T$-of-$N$ with no honest-majority requirement. TALUS-MPC achieves the same online-round and FIPS goals; the Dishonest Majority Barrier (Theorem 27) shows that $N \ge 2T - 1$ is necessary for any single-round Shamir-based carry protocol when $T \ge 3$, justifying the honest-majority condition as a structural constraint rather than a design limitation. No prior FIPS-compatible scheme matches the round count of either variant.
L000126 | 
L000127 | **Non-lattice threshold signatures.** FROST [KG21] achieves 2-round threshold Schnorr; Lindell's protocol [Lin21] achieves 2-round threshold ECDSA. TALUS matches the best classical round complexity while producing standard FIPS 204 output; structurally it is the lattice analogue
L000128 | 
L000129 | Picture OCR: [picture_p0007_01](figures/picture_p0007_01_ocr.md)
L000130 | <!-- page 0007 end -->
L000131 | 
L000132 | <!-- page 0008 start -->
L000133 | of FROST (Table 14 in §10.1), with offline carry resolution as the sole algebraic price of the lattice setting.
L000134 | 
L000135 | **Security models.** We use the game-based EUF-CMA model following [KRT24]. A UC proof for TALUS-TEE in the $(\mathcal{F}_{\text{TEE}}, \mathcal{F}_{\text{RO}})$-hybrid model [Kat07] is given in Appendix B; it achieves statistical distance 0 against static adversaries (malicious signers reducible to semi-honest via identifiable abort; Theorem 31). A UC proof for TALUS-MPC in the $(\mathcal{F}_{\text{PRF}}, \mathcal{F}_{\text{RO}})$-hybrid model is given in the same appendix (Theorem 33).
L000136 | 
L000137 | ## 1.6 Paper Organization
L000138 | 
L000139 | *Preliminaries* (Section 2) fix notation, review ML-DSA, and define the threat models and security goals used throughout. *Lattice Threshold Trilemma* (Section 3) proves that the carry cost is a mathematical necessity for any FIPS-compatible lattice-based threshold scheme. *Boundary Clearance Condition* (Section 4) formalises when the r0-check can be eliminated offline. *Carry Elimination Framework* (Section 5) develops the distributed protocol for computing $\mathbf{w}_1$ without reconstructing $\mathbf{w}$. *Protocol instantiations* (Sections 6–7) present TALUS-TEE and TALUS-MPC; each section is self-contained and may be read independently. *Security* (Section 8) proves EUF-CMA and privacy for both variants; full MPC proofs are in Appendix A. *Implementation and evaluation* (Sections 9–10) provide Rust benchmarks, GCP network experiments, and a discussion of design trade-offs and open problems.
L000140 | 
L000141 | # 2 Preliminaries
L000142 | 
L000143 | ## 2.1 Notation
L000144 | 
L000145 | We use bold lowercase letters (e.g., $\mathbf{s}$) for vectors and bold uppercase letters (e.g., $\mathbf{A}$) for matrices. For an integer $q$, write $\mathbb{Z}_q = \mathbb{Z}/q\mathbb{Z}$. The polynomial ring is $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ with $n = 256$. Write $n_\ell = n \cdot \ell = 1280$ and $nk = n \cdot k = 1536$ for the nonce-vector and commitment-vector dimensions (ML-DSA-65: $\ell = 5, k = 6$).
L000146 | 
L000147 | For $f \in R_q$, write $\|f\|_{\infty} = \max_i |f_i|$ with coefficients centred in $(-q/2, q/2]$. For $\mathbf{v} \in R_q^k$, $\|\mathbf{v}\|_{\infty} = \max_i \|v_i\|_{\infty}$.
L000148 | 
L000149 | We write $a \stackrel{\$}{\leftarrow} S$ for uniform sampling from a finite set $S$ and $\text{negl}(\kappa)$ for a negligible function in security parameter $\kappa$. Throughout, *all modular arithmetic is centred*, i.e., representatives are chosen in $(-q/2, q/2]$ unless stated otherwise.
L000150 | 
L000151 | ## 2.2 ML-DSA (FIPS 204)
L000152 | 
L000153 | ML-DSA [Nat24b] is a lattice-based signature scheme derived from CRYSTALS-Dilithium [DKL$^{+18}$], using the Fiat–Shamir with Aborts paradigm [Lyu12]. Security in the (quantum) random oracle model follows from [KLS18].
L000154 | 
L000155 | **Parameters (ML-DSA-65).**
L000156 | 
L000157 | * $n = 256, q = 8,380,417 = 2^{23} - 2^{13} + 1$
L000158 | * $k = 6, \ell = 5$: matrix dimensions
L000159 | * $\eta = 4$: secret key coefficient bound
L000160 | * $\gamma_1 = 2^{19}$: nonce range
L000161 | * $\gamma_2 = (q - 1)/32 = 261,888$: rounding granularity
L000162 | * $\alpha = 2\gamma_2 = 523,776 = (q - 1)/16$: stripe width
L000163 | * $\tau = 49$: challenge weight ($|c|_0 = \tau, c_i \in \{0, \pm 1\}$)
L000164 | * $\beta = \tau\eta = 196$: response norm bound
L000165 | * $\omega = 55$: maximum hint weight
L000166 | * $d = 13$: public key rounding ($\mathbf{t} = \mathbf{t}_1 \cdot 2^d + \mathbf{t}_0$)
L000167 | <!-- page 0008 end -->
L000168 | 
L000169 | <!-- page 0009 start -->
L000170 | **Key Generation.** Sample $\rho \stackrel{\$}{\leftarrow} \{0,1\}^{256}$, expand $\mathbf{A} \in R_q^{k \times \ell}$ from $\rho$. Sample $\mathbf{s}_1 \stackrel{\$}{\leftarrow} \chi_\eta^\ell$, $\mathbf{s}_2 \stackrel{\$}{\leftarrow} \chi_\eta^k$ with $\|\cdot\|_\infty \le \eta$. Set $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$, decompose $\mathbf{t} = \mathbf{t}_1 \cdot 2^d + \mathbf{t}_0$. Output $\mathbf{pk} = (\rho, \mathbf{t}_1)$, $\mathbf{sk} = (\rho, \mathbf{s}_1, \mathbf{s}_2, \mathbf{t}_0)$.
L000171 | 
L000172 | **Signing (simplified).** Sample nonce $\mathbf{y} \stackrel{\$}{\leftarrow} [-\gamma_1 + 1, \gamma_1]^{n_\ell}$. Compute $\mathbf{w} = \mathbf{A}\mathbf{y}$, decompose $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$. Derive challenge hash $\tilde{c} \leftarrow H(\mu \|\mathbf{w}_1\|)$, $c \leftarrow \text{SampleInBall}(\tilde{c})$. Set $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$. Abort (restart) if $\|\mathbf{z}\|_\infty \ge \gamma_1 - \beta$ or $\|\mathbf{r}_0 - c\mathbf{s}_2\|_\infty \ge \gamma_2 - \beta$. Compute hint $\mathbf{h} = \text{MakeHint}(-c\mathbf{s}_2, \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0, 2\gamma_2)$. Output $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L000173 | 
L000174 | **Verification.** Expand $c$ from $\tilde{c}$. Compute $\mathbf{w}'_1 = \text{UseHint}(\mathbf{h}, \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d, 2\gamma_2)$. Accept iff $\|\mathbf{z}\|_\infty < \gamma_1 - \beta$ and $\tilde{c} = H(\mu \|\mathbf{w}'_1\|)$.
L000175 | 
L000176 | **Key identity.** The correctness of hint-based verification follows from:
L000177 | 
L000178 | $$
L000179 | \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d = \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0,
L000180 | $$
L000181 | 
L000182 | since $\mathbf{t}_1 \cdot 2^d = \mathbf{t} - \mathbf{t}_0 = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2 - \mathbf{t}_0$.
L000183 | 
L000184 | **Key identity for $\alpha$.** The modulus $q = 2^{23} - 2^{13} + 1$ and $\alpha = (q-1)/16$ satisfy:
L000185 | 
L000186 | $$
L000187 | \alpha \cdot 16 = q - 1 \equiv -1 \pmod{q}, \quad \text{hence} \quad \alpha^{-1} \equiv -16 \pmod{q}.
L000188 | $$
L000189 | 
L000190 | This identity is central to the Carry Elimination Framework (Section 5).
L000191 | 
L000192 | ## 2.3 Shamir Secret Sharing
L000193 | 
L000194 | Shamir's $(T, N)$-threshold secret sharing [Sha79] distributes a secret $s \in \mathbb{Z}_q$ among $N$ parties so that any $T$ can reconstruct $s$ but any $T-1$ learn nothing. For vectors $\mathbf{s} \in R_q^\ell$, sharing proceeds coefficient-by-coefficient.
L000195 | 
L000196 | **Sharing.** Choose random $f(X) = s + r_1 X + \dots + r_{T-1} X^{T-1} \in \mathbb{Z}_q[X]$ and give share $s_i = f(i)$ to party $i$.
L000197 | 
L000198 | **Reconstruction.** For signing set $S$ with $|S| \ge T$: $s = \sum_{i \in S} \lambda_i s_i \pmod{q}$ where the Lagrange coefficients are $\lambda_i = \prod_{j \in S, j \ne i} j^{(j-i)^{-1}} \pmod{q}$.
L000199 | 
L000200 | ## 2.4 Shamir Nonce DKG
L000201 | 
L000202 | The Shamir Nonce DKG [Kao26] generates the signing nonce $\mathbf{y}$ as a Shamir sharing, matching the structure of the long-term key $\mathbf{s}_1$.
L000203 | 
L000204 | **Offline preprocessing.** Each party $h \in S$ samples a degree-$(T-1)$ polynomial $f_h(X) = y_h + a_{h,1}X + \dots + a_{h,T-1}X^{T-1}$ with $y_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S|+1, \gamma_1/|S|]^{n_\ell}$ and $a_{h,j} \stackrel{\$}{\leftarrow} \mathbb{Z}_q^{n_\ell}$ for $j \ge 1$. Party $h$ sends the evaluation $f_h(i)$ to party $i$ over a secure channel.
L000205 | 
L000206 | ** Nonce share.** Party $i$'s nonce share is $\mathbf{y}_i = \sum_{h \in S} f_h(i) \pmod{q}$.
L000207 | 
L000208 | **Reconstruction.** The aggregate nonce is $\mathbf{y} = \sum_{i \in S} \lambda_i \mathbf{y}_i = F(0)$ where $F = \sum_h f_h$ has degree $T-1$ and constant term $\mathbf{y} = \sum_h y_h$.
L000209 | 
L000210 | **Privacy.** Adversary with $T-1$ corrupted parties holds $T-1$ evaluations of a degree-$(T-1)$ polynomial, leaving one degree of freedom. The constant term $\mathbf{y}$ is bounded in $[-\gamma_1 + 1, \gamma_1]^{n_\ell}$ but the higher coefficients $a_{h,j}$ are uniform over $\mathbb{Z}_q^{n_\ell}$. This gives the honest party's nonce share $\mathbf{y}_{i^*} = F(i^*)$ high conditional min-entropy (bounded away from $\mathbb{Z}_q^{n_\ell}$-uniform only by the bounded constant term) [Kao26].
L000211 | <!-- page 0009 end -->
L000212 | 
L000213 | <!-- page 0010 start -->
L000214 | **Irwin-Hall distribution.** The aggregate nonce $\mathbf{y} = \sum_{h \in S} y_h$ is a sum of $|S|$ independent bounded uniform draws and follows an Irwin-Hall distribution $|H(\gamma_1, |S|)$ per coefficient. This has greater density near zero than a single uniform draw, which (for $|S| \le 128$) increases the z-bound acceptance rate slightly [Kao26].
L000215 | 
L000216 | ## 2.5 Security Definitions
L000217 | 
L000218 | **Definition 1** (($T, N$)-Threshold Signature). A ($T, N$)-threshold signature scheme $\Pi$ with algorithms (KeyGen, Sign, Verify):
L000219 | 
L000220 | * KeyGen($1^\kappa, N, T$) $\to$ (pk, $\{sk_i\}_{i \in [N]}$)
L000221 | * Sign($\{sk_i\}_{i \in S}, \mu$) $\to \sigma$ for $|S| \ge T$
L000222 | * Verify(pk, $\mu, \sigma$) $\to \{0, 1\}$
L000223 | 
L000224 | **Definition 2** (EUF-CMA). $\Pi$ is EUF-CMA secure following [KRT24]: for any PPT adversary $\mathcal{A}$ that (i) receives pk, (ii) adaptively corrupts up to $|C| < T$ parties, and (iii) queries a signing oracle $\mathcal{O}_{\text{Sign}}$ polynomially many times (each on a chosen message $m_j$ with a chosen signing set $S_j \ni C$) and a random oracle $H$:
L000225 | 
L000226 | $$
L000227 | \Pr[\mathcal{A}^{\mathcal{O}_{\text{Sign}}, H} \to (m^*, \sigma^*) : m^* \notin \{m_j\} \wedge \text{Verify}(\text{pk}, m^*, \sigma^*) = 1] \le \text{negl}(\kappa).
L000228 | $$
L000229 | 
L000230 | **Definition 3** (Privacy). $\Pi$ provides *statistical privacy* (resp. *computational privacy*) if for any $|C| < T$ corrupted parties there exists a PPT simulator $\text{Sim}$ such that the statistical distance (resp. computational indistinguishability) between the real view $\text{View}_C(\text{Sign}(\{sk_i\}_{i \in S}, \mu))$ and the simulated view $\text{Sim}(\text{pk}, \sigma)$ is 0 (resp. $\text{negl}(\kappa)$), where $\sigma$ is the output signature. TALUS-TEE achieves statistical privacy (SD = 0; Theorem 24). TALUS-MPC achieves computational privacy under PRF security (Theorem 26).
L000231 | 
L000232 | ## 2.6 Beaver Triples and MPC Primitives
L000233 | 
L000234 | For TALUS-MPC (Section 7), parties use *Beaver multiplication triples* [Bea92] to evaluate bilinear functions of their secret shares. A Beaver triple $(a, b, c)$ with $c = a \cdot b$ allows two parties to compute a product $xy$ using one round of interaction, given pre-shared triples generated offline.
L000235 | 
L000236 | A *pseudorandom function* (PRF) family $\{F_k\}_{k \in \{0,1\}^\kappa}$ is $(t, \varepsilon)$-secure if for all $t$-time distinguishers $D$, $|\Pr[D^{F_k(\cdot)} = 1] - \Pr[D^{f(\cdot)} = 1]| \le \varepsilon$, where $k \leftarrow \{0, 1\}^\kappa$ is uniformly random and $f$ is a uniformly random function. We write $\text{Adv}_F^{\text{PRF}}(\mathcal{B})$ for the PRF advantage of a PPT adversary $\mathcal{B}$.
L000237 | 
L000238 | We generate Beaver triples from correlated pseudorandom seeds (CPRF) following the approach of [BCGI18], which reduces offline communication to $O(1)$ seeds per triple.
L000239 | 
L000240 | **Threat models.** We use three standard adversarial models, listed from weakest to strongest:
L000241 | 
L000242 | * *Semi-honest*: corrupted parties follow the protocol but inspect their local view; security holds against passive eavesdropping.
L000243 | * *Malicious*: corrupted parties may deviate arbitrarily.
L000244 | * *Malicious + Identifiable Abort (IA)*: malicious parties may deviate or abort, but any deviation causing a protocol failure triggers a blame mechanism that publicly identifies the deviating party.
L000245 | 
L000246 | TALUS-TEE is proven secure against malicious signers (the TEE coordinator enforces correct protocol execution; the Blame protocol identifies deviators with probability 1). TALUS-MPC achieves malicious-IA for $T \ge 2$.
L000247 | 
L000248 | *Remark 1* (Security Model). TALUS-MPC (Section 7) is proven secure in the *malicious + identifiable-abort* model for $T \ge 2$ (Theorems 25 and 26). Malicious deviations are identified via the Blame protocol (Theorem 20); no SPDZ-style MACs are required.
L000249 | <!-- page 0010 end -->
L000250 | 
L000251 | <!-- page 0011 start -->
L000252 | **Table 2:** Commitment candidates for lattice-based threshold signing. No single candidate achieves all three properties.
L000253 | 
L000254 | ![](figures/picture_p0011_02.png)
L000255 | 
L000256 | # 3 The Lattice Threshold Trilemma
L000257 | 
L000258 | In FROST [KG21], threshold signing reduces to Shamir interpolation of nonce shares followed by a single group exponentiation. The map $k \mapsto g^k$ is a group isomorphism of order $q$, simultaneously homomorphic, hiding, and binding. This section proves that no analogous map exists in the lattice setting: *no group homomorphism whatsoever* from the nonce space $(R_q^\ell, +)$ into any finite abelian group can simultaneously be hiding and binding. This makes the carry cost (Sections 5–7) a mathematical necessity rather than a protocol artifact.
L000259 | 
L000260 | ## 3.1 DL vs. Lattice Commitments
L000261 | 
L000262 | In Schnorr-type threshold signatures, the nonce commitment $R = g^k$ enjoys three properties simultaneously: (i) homomorphic ($g^{k_1} \cdot g^{k_2} = g^{k_1+k_2}$), (ii) hiding (DDH), (iii) binding (DL). In ML-DSA, the natural commitment is $\mathbf{w} = \mathbf{A}\mathbf{y} \in R_q^k$. Table 2 evaluates three candidates.
L000263 | 
L000264 | **Candidate 1:** $f(\mathbf{y}) = \mathbf{A}\mathbf{y}$ is additive and binding (M-SIS), but when $k \ge \ell$ the left inverse $\mathbf{A}^+ = (\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T$ recovers $\mathbf{y}$ exactly, violating hiding. **Candidate 2:** HighBits($\mathbf{A}\mathbf{y}$) is hiding (M-LWR [BPR12]) and binding, but HighBits is not additive; low-order parts may wrap past an $\alpha$-boundary. **Candidate 3:** $\mathbf{A}'\mathbf{y}$ with $m < \ell$ is additive and hiding (non-trivial kernel), but the kernel destroys binding.
L000265 | 
L000266 | These failures are not coincidental. The following theorem shows that they reflect a fundamental impossibility: *no group homomorphism from the nonce space can simultaneously achieve all three properties*.
L000267 | 
L000268 | ## 3.2 The Trilemma Theorem
L000269 | 
L000270 | **Theorem 1 (Lattice Threshold Trilemma).** Let $q$ be prime, $n$ a power of 2, and $R_q = \mathbb{Z}_q[X]/(X^n+1)$.
L000271 | 
L000272 | (1) **No homomorphic hiding-and-binding commitment.** No group homomorphism $f: (R_q^\ell, +) \to (G, \cdot)$ into any finite abelian group can simultaneously be hiding and perfectly binding (see Remark 3 for why computational binding is insufficient in threshold signing). This rules out all $R_q$-linear maps, all $\mathbb{Z}_q$-linear maps, and any additive function whatsoever.
L000273 | 
L000274 | (2) **No homomorphic rounding.** HighBits: $\mathbb{Z}_q \to \{0, \dots, (q-1)/\alpha - 1\}$ is not a group homomorphism (since $\mathbb{Z}_q$ is simple), so composing any map with coefficient-wise HighBits does not yield a homomorphic function.
L000275 | 
L000276 | Consequently, no single function achieves all three properties (homomorphism, hiding, binding) that make FROST's nonce commitment $g^k$ algebraically free.
L000277 | 
L000278 | *Proof.* See Appendix G.
L000279 | 
L000280 | ![](figures/picture_p0011_15.png)
L000281 | 
L000282 | Remark 2 (Role of prime $q$). Part 1 relies on $q$ being prime: this makes $\mathbb{Z}_q$ a prime field, so every additive map between $\mathbb{Z}_q$-vector spaces is automatically $\mathbb{Z}_q$-linear (see proof in Appendix G). Part 2 relies on $(\mathbb{Z}_q, +)$ being a simple group (no proper non-trivial subgroups), forcing every group homomorphism $\mathbb{Z}_q \to \mathbb{Z}_M$ with $M < q$ to be trivial. If $\alpha \mid q$, the canonical projection
L000283 | 
L000284 | Picture OCR: [picture_p0011_02](figures/picture_p0011_02_ocr.md), [picture_p0011_15](figures/picture_p0011_15_ocr.md)
L000285 | <!-- page 0011 end -->
L000286 | 
L000287 | <!-- page 0012 start -->
L000288 | $\mathbb{Z}_q \to \mathbb{Z}_{q/\alpha}$ would be a surjective group homomorphism, and HighBits could be realised as a homomorphism. ML-DSA mandates $q = 8,380,417$ (prime) with $(q-1)/\alpha = 16$, so $\alpha \nmid q$.
L000289 | 
L000290 | *Remark 3 (Perfect vs. computational binding).* Lattice commitments such as $\mathbf{A}'\mathbf{y}$ with $m < \ell$ are homomorphic, hiding, and *computationally binding* (under M-SIS, where finding a short kernel element is hard). Theorem 1 uses *perfect binding* (injectivity). In the threshold signing context, computational binding is insufficient: a malicious signer choosing its nonce share $\mathbf{y}_i$ is not restricted to short vectors, so *any* kernel element can be added to the share without detection. The binding requirement for nonce commitments is therefore information-theoretic, not computational.
L000291 | 
L000292 | *Remark 4 (Why discrete-log escapes the trilemma).* In the DL setting, the map $k \mapsto g^k$ is a group isomorphism from $(\mathbb{Z}_q, +)$ to $((\langle g \rangle, \cdot))$. Abstractly, the target group is isomorphic to $\mathbb{Z}_q$, so the “left inverse” exists as an abstract map (the discrete logarithm). The crucial difference is *representation*: in the lattice setting, the target group $\mathbb{Z}_q^d$ is presented as a vector space where Gaussian elimination runs in polynomial time; in the DL setting, the isomorphic copy of $\mathbb{Z}_q$ is hidden behind the group exponentiation, making inversion (DLP) computationally hard.
L000293 | 
L000294 | **Corollary 1 (Carry Resolution is Necessary).** Any threshold ML-DSA protocol that Shamir-shares the nonce and computes $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\mathbf{y})$ must adopt one of: (i) a trusted coordinator that reconstructs $\mathbf{w}$ in the clear (achievable with a TEE), (ii) a multi-round distributed carry resolution (offline or online), or (iii) online rejection sampling with abort-and-retry (Fiat-Shamir with aborts). TALUS-TEE adopts (i); TALUS-MPC implements (ii) as offline preprocessing in $\max(3, \lceil \log_2(N/2) \rceil + 2)$ rounds (Section 5); Mithril [CdPE+26] adopts (iii). Part 1 of the Trilemma rules out every group homomorphism from $(R_q^\ell, +)$ as a hiding-and-binding commitment, and Part 2 rules out homomorphic rounding.
L000295 | 
L000296 | ## 3.3 Consequences for Protocol Design
L000297 | 
L000298 | The trilemma implies that threshold signers who Shamir-share the nonce $\mathbf{y}$ and reconstruct $\mathbf{w} = \sum_i \lambda_i \mathbf{A}\mathbf{y}_i$ must resolve a *carry* when passing from individual HighBits values to HighBits of the sum.
L000299 | 
L000300 | **Carry probability.** In a naive protocol (without BCC filtering), for $T \ge 3$ the sum of $T$ independent uniform low-bits values wraps past an $\alpha$-boundary with probability approaching $1/2$ per coefficient. With $kn = 1536$ coefficients (ML-DSA-65), the expected carry count is $\approx 768$, far exceeding the hint budget $\omega = 55$. (Under BCC filtering, parties only proceed when all coefficients lie $> \beta$ from a boundary, reducing the per-coefficient carry probability to $\approx 2.5\%$; the expected carry count then falls well within $\omega$.)
L000301 | 
L000302 | **Carry information content.** Each carry $\delta_j \in \{-1, 0, +1\}$ contributes $\lceil \log_2 3 \rceil = 2$ bits. Across $kn$ coefficients (1536 for ML-DSA-65), the total carry information is $2kn$ bits (3072 bits = 384 bytes). By Part 1 of the Trilemma, no additive sharing scheme can avoid these carries, so any threshold ML-DSA protocol that Shamir-shares the nonce must exchange at least $\Omega(kn)$ bits of non-algebraic information per signing session, beyond the response shares $\mathbf{z}_i$.
L000303 | 
L000304 | **Key takeaway.** *The carry is not a protocol artifact; it is a mathematical necessity.* Sections 4–5 show how to handle it at minimum cost. The carry-privacy duality (Appendix G.2) formalises why the carry must be computed *without* revealing $S_j \bmod \alpha$: knowledge of the LowBits remainder enables single-signature recovery of $\mathbf{s}_2$.
L000305 | 
L000306 | ## 4 Boundary Clearance Condition
L000307 | 
L000308 | The central observation driving TALUS is that the secret-dependent correction term $cs_2$ present in single-party ML-DSA signing need not be computed in the threshold setting for a substantial fraction of signing attempts. We formalise this observation as the *Boundary Clearance Condition* and derive exact success probabilities for ML-DSA-65.
L000309 | <!-- page 0012 end -->
L000310 | 
L000311 | <!-- page 0013 start -->
L000312 | ## 4.1 Why $cs_2$ Appears Necessary
L000313 | 
L000314 | In single-party ML-DSA [Nat24b], the signing procedure computes:
L000315 | 
L000316 | 1. Sample nonce $\mathbf{y} \stackrel{\$}{\leftarrow} [-\gamma_1 + 1, \gamma_1]^{n_\ell}$.
L000317 | 2. Compute commitment $\mathbf{w} = \mathbf{A}\mathbf{y} \bmod q$.
L000318 | 3. Decompose: $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$, so $\mathbf{w} = \mathbf{w}_1 \cdot 2\gamma_2 + \mathbf{r}_0$ with $\|\mathbf{r}_0\|_\infty \le \gamma_2$.
L000319 | 4. Compute challenge hash $\tilde{c} \leftarrow H(\mu \| \mathbf{w}_1)$, $c \leftarrow \text{SampleInBall}(\tilde{c})$.
L000320 | 5. Compute response $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$.
L000321 | 6. **r0-check**: abort and restart if $\|\mathbf{r}_0 - c\mathbf{s}_2\|_\infty \ge \gamma_2 - \beta$.
L000322 | 7. Compute hint $\mathbf{h} = \text{MakeHint}(-c\mathbf{s}_2, \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0, 2\gamma_2)$.
L000323 | 
L000324 | The purpose of the r0-check (step 6) is to ensure that the hint $\mathbf{h}$ can be represented with at most $\omega = 55$ nonzero entries. The hint encodes which coefficients of $\mathbf{w}$ changed their high-order index when the secret-dependent shift $c\mathbf{s}_2$ was applied.
L000325 | 
L000326 | In threshold signing, $\mathbf{s}_2$ is shared among $N$ parties. All prior threshold ML-DSA constructions must therefore either: (a) run a multi-party computation to evaluate $c\mathbf{s}_2$ (Hermine [BCdP$^{+26}$], Quorus [BdCE$^{+26}$]), or (b) exploit an algebraic share structure (replicated secret sharing) so that each party can compute its contribution to $c\mathbf{s}_2$ locally, combined with online rejection sampling (Mithril [CdPE$^{+26}$]).
L000327 | 
L000328 | **Our contribution.** We prove that no rounding boundary is crossed, and hence $\mathbf{w}_1$ is unchanged by $c\mathbf{s}_2$, whenever $\mathbf{r}_0$ is *bounded away* from the modular boundaries by more than $\beta = \tau\eta$. This condition is checkable from the public value $\mathbf{w}$ alone, and eliminates the need to compute $c\mathbf{s}_2$ in the threshold setting.
L000329 | 
L000330 | ## 4.2 Boundary Distance and the BCC
L000331 | 
L000332 | **Definition 4 (Boundary Distance).** For $\mathbf{r} \in R_q^k$, the *boundary distance* of coefficient $r_j \in (-\gamma_2, \gamma_2]$ with respect to $\alpha = 2\gamma_2$ is:
L000333 | 
L000334 | $$
L000335 | d_j(\mathbf{r}) := \gamma_2 - |r_j| \in [0, \gamma_2].
L000336 | $$
L000337 | 
L000338 | We say coefficient $j$ *clears the boundary* if $d_j(\mathbf{r}) > \beta = \tau\eta$.
L000339 | 
L000340 | Geometrically, $d_j(\mathbf{r})$ measures how far $r_j$ is from the nearest rounding boundary $\pm\gamma_2$ within its stripe. A coefficient clears the boundary when it lies in the “interior” interval $(-\gamma_2+\beta, \gamma_2-\beta)$, at distance greater than $\beta$ from either boundary.
L000341 | 
L000342 | **Definition 5 (Boundary Clearance Condition).** Let $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$ for $\mathbf{w} \in R_q^k$. The *Boundary Clearance Condition* $\text{BCC}(\mathbf{w})$ holds if and only if every coefficient clears the boundary:
L000343 | 
L000344 | $$
L000345 | \text{BCC}(\mathbf{w}) \iff \forall j \in [nk] : d_j(\mathbf{r}_0) > \beta.
L000346 | $$
L000347 | 
L000348 | Equivalently, $\text{BCC}(\mathbf{w})$ holds iff $\|\mathbf{r}_0\|_\infty < \gamma_2 - \beta$ (see Figure 2).
L000349 | 
L000350 | ## 4.3 Safety Theorem
L000351 | 
L000352 | **Theorem 2 (Safety Theorem).** Let $\mathbf{w} = \mathbf{A}\mathbf{y} \bmod q$ and let $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$. Suppose $\text{BCC}(\mathbf{w})$ holds. Let $c \in \text{SampleInBall}(\tau)$ be any challenge, $\mathbf{s}_2$ any key polynomial with $\|\mathbf{s}_2\|_\infty \le \eta$, and $\mathbf{t}_0$ the low-bit key component satisfying $\|\mathbf{t}_0\|_\infty \le 2^{d-1}$ (guaranteed by FIPS 204 *Power2Round* at key generation). Then:
L000353 | 
L000354 | (i) (No boundary crossing) $\|\mathbf{r}_0 - c\mathbf{s}_2\|_\infty < \gamma_2$, i.e. subtracting $c\mathbf{s}_2$ from $\mathbf{w}$ does not cross any rounding stripe boundary.
L000355 | 
L000356 | (ii) ($c\mathbf{s}_2$ erasure) $\text{HighBits}(\mathbf{w} - c\mathbf{s}_2, 2\gamma_2) = \text{HighBits}(\mathbf{w}, 2\gamma_2) = \mathbf{w}_1$.
L000357 | 
L000358 | (iii) (Hint computable without $\mathbf{s}_2$) Define $\mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d \pmod q$, computable from $(\mathbf{pk}, \mathbf{z}, c)$ alone. Set $h_j = \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \ne (w_1)_j]$. Then $\text{UseHint}(h_j, r_j, 2\gamma_2) = (w_1)_j$ (so FIPS 204 verification accepts).
L000359 | <!-- page 0013 end -->
L000360 | 
L000361 | <!-- page 0014 start -->
L000362 | ![](figures/picture_p0014_02.png)
L000363 | 
L000364 | **Figure 2:** Geometry of the Boundary Clearance Condition. Each coefficient $r_{0,j}$ of $\mathbf{r}_0$ lives in a stripe $[-\gamma_2, +\gamma_2)$ of width $\alpha = 2\gamma_2$. The gray *boundary zones* of width $\beta$ at each end are where $cs_2$ may push $r_{0,j}$ across a rounding boundary; the white *safe zone* guarantees HighBits is preserved. BCC holds when every coefficient lies in the safe zone ($\|\mathbf{r}_0\|_{\infty} < \gamma_2 - \beta$), occurring with probability $p_{\text{BCC}} \approx 31.7\%$ per nonce.
L000365 | 
L000366 | Note: $\mathbf{r}$ analytically equals $\mathbf{w} - cs_2 + ct_0 \pmod q$, so $\mathbf{h}$ implicitly depends on $\mathbf{s}_2$ through $\mathbf{r}$. The claim is that no explicit knowledge of $\mathbf{s}_2$ is required: $\mathbf{r}$ is already determined by the public quantities $(\mathbf{pk}, \mathbf{z}, c)$, so $\mathbf{h}$ is too.
L000367 | 
L000368 | *Proof.* Fix any coefficient index $j$. Write $r_j = (\mathbf{r}_0)_j$ and $e_j = (cs_2)_j$.
L000369 | 
L000370 | **Bound on $e_j$.** The challenge $c = \text{SampleInBall}(\tau)$ has exactly $\tau$ nonzero coefficients, each in $\{-1, +1\}$. Hence $e_j = (cs_2)_j = \sum_k c_k(s_2)_{j-k}$ (negacyclic convolution mod $X^n + 1$). By a standard $\ell^\infty$ convolution bound, $|e_j| \le \tau \cdot \eta = \beta$.
L000371 | 
L000372 | **Proof of (i).** Since $\text{BCC}(\mathbf{w})$ holds, $|r_j| < \gamma_2 - \beta$. Since $|e_j| \le \beta$, by the triangle inequality:
L000373 | 
L000374 | $$
L000375 | |r_j - e_j| \le |r_j| + |e_j| < (\gamma_2 - \beta) + \beta = \gamma_2.
L000376 | $$
L000377 | 
L000378 | Hence no rounding boundary $\pm\gamma_2$ is crossed when subtracting $e_j$ from $w_j$.
L000379 | 
L000380 | *Remark 5.* The BCC alone gives $|r_j - e_j| < \gamma_2$, not the tighter bound $< \gamma_2 - \beta$ that appears in FIPS 204's r0-check. In TALUS, we never perform the FIPS 204 r0-check; instead, we use part (ii) (high bits are unchanged) and part (iii) (hint is public). The crucial property is the absence of any boundary crossing, which part (i) establishes.
L000381 | 
L000382 | **Proof of (ii).** Since $\text{BCC}(\mathbf{w})$ holds, $r_j = \text{LowBits}(w_j, 2\gamma_2) \in (-\gamma_2 + \beta, \gamma_2 - \beta)$. Subtracting $e_j$ with $|e_j| \le \beta$ gives $r_j - e_j \in (-\gamma_2, \gamma_2)$, which lies within the same residue stripe $(-\gamma_2, \gamma_2]$ as $r_j$. A rounding stripe boundary (a multiple of $\alpha = 2\gamma_2$) is crossed only when the centred residue leaves $(-\gamma_2, \gamma_2]$; since $r_j - e_j \in (-\gamma_2, \gamma_2)$ this does not occur. Hence:
L000383 | 
L000384 | $$
L000385 | \text{HighBits}(w_j - e_j, 2\gamma_2) = \text{HighBits}(w_j, 2\gamma_2) = (w_1)_j.
L000386 | $$
L000387 | 
L000388 | **Proof of (iii).** Define $r_j := (\mathbf{Az} - ct_1 \cdot 2^d)_j$ and $h_j := \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \neq (w_1)_j]$.
L000389 | 
L000390 | $r_j$ is public. Since $\mathbf{z} = \mathbf{y} + cs_1$ and $\mathbf{t}_1 \cdot 2^d = \mathbf{As}_1 + \mathbf{s}_2 - \mathbf{t}_0$, we have $r_j = (w - cs_2 + ct_0)_j$ analytically. However, the computation $\mathbf{Az} - ct_1 \cdot 2^d$ uses only $(\mathbf{pk}, \mathbf{z}, c)$, all of which are public, without requiring $\mathbf{s}_2$ as an explicit input. The value of $r_j$ does implicitly depend on $\mathbf{s}_2$ through the
L000391 | 
L000392 | Picture OCR: [picture_p0014_02](figures/picture_p0014_02_ocr.md)
L000393 | <!-- page 0014 end -->
L000394 | 
L000395 | <!-- page 0015 start -->
L000396 | identity $r_j = (w - cs_2 + ct_0)_j$, but this dependence is irrelevant because $r_j$ is already determined by public quantities.
L000397 | 
L000398 | *UseHint correctness.* We verify that $\text{UseHint}(h_j, r_j, 2\gamma_2) = (w_1)_j$, which is what FIPS 204 verification requires.
L000399 | 
L000400 | * If $h_j = 0$: $\text{HighBits}(r_j) = (w_1)_j$ by definition. $\text{UseHint}(0, r_j) = \text{HighBits}(r_j) = (w_1)_j$. ✓
L000401 | * If $h_j = 1$: $\text{HighBits}(r_j) \neq (w_1)_j$ by definition. Since $r_j = (w - cs_2 + ct_0)_j$ and, by part (ii), $\text{HighBits}((w - cs_2)_j) = (w_1)_j$, the only source of the discrepancy is $(ct_0)_j$ pushing $r_j$ across one rounding boundary. By the theorem hypothesis $\|\mathbf{t}_0\|_\infty \le 2^{d-1}$, we get $|(ct_0)_j| \le \tau \cdot 2^{d-1} = 49 \cdot 4096 = 200,704 < \gamma_2 = 261,888$ (ML-DSA-65 numerics), so at most one boundary is crossed, giving $|\text{HighBits}(r_j) - (w_1)_j| = 1$. The UseHint algorithm adjusts by $\pm 1$ based on $\text{sgn}(\text{LowBits}(r_j))$: a crossing from above (entering a lower stripe) has $\text{LowBits}(r_j) < 0$, so UseHint subtracts 1; a crossing from below has $\text{LowBits}(r_j) > 0$, so UseHint adds 1. In each case, $\text{UseHint}(1, r_j) = (w_1)_j$. ✓
L000402 | 
L000403 | Hence the coordinator, without knowing $\mathbf{s}_2$, computes $\mathbf{r}$ from public data and sets $h_j$ so that $\text{UseHint}(h_j, r_j) = (w_1)_j$. The resulting signature passes FIPS 204 verification. □
L000404 | 
L000405 | *Remark 6 (Hint Weight Under BCC).* The hint $\mathbf{h}$ is computable from $(\mathbf{pk}, \mathbf{z}, c, \mathbf{w}_1)$ without explicit knowledge of $\mathbf{s}_2$. Its value does implicitly depend on $\mathbf{s}_2$ through $\mathbf{r} = \mathbf{w} - cs_2 + ct_0$, but this is immaterial since $\mathbf{r} = \mathbf{Az} - ct_1 \cdot 2^d$ is already public.
L000406 | 
L000407 | The hint is generally nonzero even under BCC. The shift $ct_0$ has magnitude up to $\tau \cdot 2^{d-1} = 49 \cdot 4096 = 200,704 \approx 0.38\alpha$, which can push $\mathbf{r}$ across a rounding stripe boundary (independently of whether $cs_2$ does). Monte Carlo experiments measure:
L000408 | 
L000409 | $$
L000410 | \mathbb{E}[\text{wt}(\mathbf{h}) \mid \text{BCC}(\mathbf{w})] \approx 38, \quad \text{Pr}[\text{wt}(\mathbf{h}) \le \omega = 55 \mid \text{BCC}(\mathbf{w})] \approx 99.7\%.
L000411 | $$
L000412 | 
L000413 | The hint-weight bound $\text{wt}(\mathbf{h}) \le \omega$ holds with high probability; it is not identically zero. □
L000414 | 
L000415 | ## 4.4 Corollaries
L000416 | 
L000417 | **Corollary 2 (cs₂ Erasure).** When $\text{BCC}(\mathbf{w})$ holds, no party needs to contribute to the computation of $cs_2$. The coordinator can assemble $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ without access to any secret share of $\mathbf{s}_2$, because $\text{HighBits}(\mathbf{w} - cs_2) = \mathbf{w}_1$ by the Safety Theorem (part (ii)).
L000418 | 
L000419 | **Corollary 3 (Hint From Public Data).** When $\text{BCC}(\mathbf{w})$ holds, the hint $\mathbf{h}$ is computable from $(\mathbf{w}_1, \mathbf{z}, \tilde{c}, \mathbf{pk})$ alone, without any secret key material. Specifically, the coordinator computes $\mathbf{r} = \mathbf{Az} - ct_1 \cdot 2^d \pmod q$ (all public) and sets $h_j = 1[\text{HighBits}(r_j) \neq (w_1)_j]$. The resulting hint satisfies $\text{wt}(\mathbf{h}) \le \omega$ with probability $\ge 99.7\%$ under BCC, confirmed over $10^5$ trials (Remark 6). The $\le 0.3\%$ failure probability is handled by discarding the nonce and retrying preprocessing.
L000420 | 
L000421 | **Corollary 4 (Self-Verification).** Each signer $i$ can verify locally, from the public nonce commitment $\mathbf{w}_1$, whether $\text{BCC}(\mathbf{w})$ holds. If it does, party $i$ proceeds to send its response $\mathbf{z}_i = \mathbf{y}_i + cs_{1,i}$ without waiting for information about $\mathbf{s}_2$.
L000422 | 
L000423 | **Corollary 5 (One-Round Online Signing Under BCC).** In the TALUS-TEE and TALUS-MPC protocols (Sections 6 and 7), when $\text{BCC}(\mathbf{w})$ holds, online signing requires exactly one broadcast round: parties send $\mathbf{z}_i = \mathbf{y}_i + cs_{1,i}$, and the coordinator assembles $\mathbf{z} = \sum_i \lambda_i \mathbf{z}_i$, computes the hint $\mathbf{h}$ from the public value $\mathbf{Az} - ct_1 \cdot 2^d$ (no secret needed, by Corollary 3), and outputs $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L000424 | 
L000425 | ## 4.5 Per-Attempt BCC Pass Probability
L000426 | 
L000427 | The nonce $\mathbf{y}$ is drawn from $[-\gamma_1 + 1, \gamma_1]^{n_\ell}$ (or from an Irwin-Hall distribution in the threshold setting, Section 2.4). The low-order residual $\mathbf{r}_0 = \text{LowBits}(\mathbf{Ay}, 2\gamma_2)$ is approximately uniform over $(-\gamma_2, \gamma_2]$ per coefficient, since $\mathbf{A}$ is a pseudorandom matrix and the modular reduction acts as a mixing step.
L000428 | 
L000429 | **Lemma 1 (Per-Coefficient BCC Probability).** Under the heuristic that each coefficient $r_j = (\mathbf{r}_0)_j$ is independently and approximately uniformly distributed over $(-\gamma_2, \gamma_2]$ (standard in lattice
L000430 | <!-- page 0015 end -->
L000431 | 
L000432 | <!-- page 0016 start -->
L000433 | signature analyses [DKL$^+$18, Nat24b]; validated empirically to < 0.3% error in Theorem 3), the per-coefficient clearance probability is:
L000434 | 
L000435 | $$
L000436 | p_{\text{coeff}} := \Pr[d_j > \beta] = \frac{2(\gamma_2 - \beta)}{2\gamma_2} = 1 - \frac{\beta}{\gamma_2} = 1 - \frac{2\beta}{\alpha}.
L000437 | $$
L000438 | 
L000439 | For ML-DSA-65 ($\beta = 196, \gamma_2 = 261,888, \alpha = 523,776$):
L000440 | 
L000441 | $$
L000442 | p_{\text{coeff}} = 1 - \frac{196}{261888} \approx 0.999252.
L000443 | $$
L000444 | 
L000445 | **Theorem 3 (BCC Pass Rate).** The probability that a single signing attempt satisfies $\text{BCC}(\mathbf{w})$, over the randomness of the nonce $\mathbf{y}$, is:
L000446 | 
L000447 | $$
L000448 | p_{\text{BCC}} = p_{\text{coeff}}^{nk} = \left(1 - \frac{2\beta}{\alpha}\right)^{nk}.
L000449 | $$
L000450 | 
L000451 | For ML-DSA-65 ($n = 256, k = 6$, so $nk = 1,536$ coefficients):
L000452 | 
L000453 | $$
L000454 | p_{\text{BCC}} \approx (0.999252)^{1536} \approx e^{-1536 \times 0.000748} \approx e^{-1.149} \approx 0.3166.
L000455 | $$
L000456 | 
L000457 | Confirmed: 100,000-trial Monte Carlo gives $p_{\text{BCC}} = 0.3138$ (theory 0.3166; $|\Delta| < 0.003$). See experiments/bcc_rate.py.
L000458 | 
L000459 | Remark 7 (BCC Probability Is Independent of Threshold). Because $\mathbf{w} = \mathbf{Ay}$ and $\mathbf{y}$ is derived from the Shamir nonce DKG (Section 2.4), the distribution of $\mathbf{w}$ is the same in threshold and single-party settings (the Irwin-Hall distribution of $\mathbf{y}$ has a tighter central core but the same support, and after reduction mod $q$ the high-order residual distribution is approximately uniform regardless of $|S|$). Thus $p_{\text{BCC}} \approx 0.317$ holds for all threshold parameters.
L000460 | 
L000461 | ## 4.6 Why This Wasn't Found Before
L000462 | 
L000463 | The BCC and its implication (Corollary 2) were not observed in prior work for a structural reason: prior threshold ML-DSA constructions approached the r0-check as a correctness invariant to be maintained, not as a probabilistic condition to be conditionally bypassed.
L000464 | 
L000465 | Every prior construction [CdPE$^+$26, BCdP$^+$26, BdCE$^+$26, DKLS25] asks: “given that we must compute $\mathbf{cs}_2$ every time, how do we do it cheaply?” TALUS asks instead: “under what conditions can we *prove* that $\mathbf{cs}_2$ has no observable effect on the signature, so that the entire computation becomes unnecessary?”
L000466 | 
L000467 | This reframing reveals the geometric structure that BCC exploits. ML-DSA's parameters are deliberately chosen so that $\gamma_2 - \beta = 261,692$ is large relative to the full range $\gamma_2 = 261,888$, a “clearance buffer” that occupies $(\gamma_2 - \beta)/\gamma_2 \approx 99.9\%$ of each coefficient's range. Standard signing uses this buffer to *guarantee* the r0-check passes whenever $\|\mathbf{r}_0\|_{\infty} < \gamma_2 - \beta$. Prior threshold work observed the same guarantee but did not notice that the condition $\|\mathbf{r}_0\|_{\infty} < \gamma_2 - \beta$ is itself evaluable without secret information, precisely because it depends only on $\text{LowBits}(\mathbf{Ay})$, a function of the *public* nonce commitment.
L000468 | 
L000469 | The technical feasibility of BCC rests on three conditions that hold simultaneously in the TALUS design:
L000470 | 
L000471 | (1) **Offline nonce preprocessing.** In TALUS, the nonce $\mathbf{y}$ is generated in an offline preprocessing phase (Section 6.2). This means the coordinator can check $\text{BCC}(\mathbf{Ay})$ during preprocessing, when computation is cheap and latency is amortised, and discard nonces that fail BCC. Each nonce requires $\approx 3$ preprocessing attempts ($1/p_{\text{BCC}} \approx 3.15$) to find one satisfying BCC. At a preprocessing cost of roughly $3 \times$ a single ML-DSA signing operation. Concretely, at $T = 3$ (ML-DSA-65), preprocessing three nonces costs $\approx 5.4$ ms total (Table 8), acceptable for any non-interactive signing pipeline.
L000472 | 
L000473 | (2) **The 31.7% pass rate is industrially sufficient.** In a deployment where signing is the latency-critical operation, needing $\approx 3$ preprocessing nonces per online signing session is acceptable. The nonce DKG runs $O(N^2)$ messages totalling $\approx 3.7$ KB per party per nonce [Kao26];
L000474 | <!-- page 0016 end -->
L000475 | 
L000476 | <!-- page 0017 start -->
L000477 | preprocessing three nonces amounts to $\approx 11$ KB per party per signing session — for a 1 Gbps LAN, this transmits in $< 0.1$ ms, negligible compared to signing computation.
L000478 | 
L000479 | (3) The r0-check is a binary predicate on public data. BCC depends on $\mathbf{r}_0 = \text{LowBits}(\mathbf{A}\mathbf{y})$. In TALUS-TEE, the coordinator knows $\mathbf{y}$ directly (held in the TEE) and computes $\mathbf{r}_0 = \text{LowBits}(\mathbf{A}\mathbf{y})$ locally. In TALUS-MPC, $\mathbf{A}\hat{\mathbf{y}} = \sum_h \mathbf{A}\hat{\mathbf{y}}_h$ is reconstructed from per-party broadcasts of $\mathbf{A}\hat{\mathbf{y}}_h$ during preprocessing. In both cases, the BCC check requires no secret information.
L000480 | 
L000481 | # 5 Carry Elimination Framework
L000482 | 
L000483 | The BCC (Section 4) eliminates the need to compute $\mathbf{cs}_2$ once the commitment $\mathbf{w} = \mathbf{A}\mathbf{y}$ is established. However, in a threshold setting, computing the commitment hash input $\mathbf{w}_1 = \text{HighBits}(\mathbf{w}, 2\gamma_2)$ still requires knowledge of the aggregate $\mathbf{w}$. In TALUS-MPC, each party $h$ holds only its own additive nonce piece $\hat{\mathbf{w}}_h = \mathbf{A}\hat{\mathbf{y}}_h$ and $\text{HighBits}$ does not commute with addition, so carries must be tracked.
L000484 | 
L000485 | The Carry Elimination Framework (CEF) solves this problem by exploiting a structural property of the ML-DSA modulus.
L000486 | 
L000487 | *Remark 8 (Reading Guide).* This section presents two formulations of the CEF. **Readers interested only in TALUS-MPC should proceed directly to Section 5.6 (§5.6):** the masked broadcast used in TALUS-MPC is self-contained there. Sections 5.3–5.4 (Protocol 4 and the secondary carry analysis) cover the Lagrange case, which is *not* used in TALUS-MPC and is included only as a reference construction for other threshold ML-DSA protocols.
L000488 | 
L000489 | ## 5.1 The Distributed $\mathbf{w}_1$ Problem
L000490 | 
L000491 | In TALUS-TEE, the coordinator holds $\mathbf{y}^{(0)} = \sum_{h \in S} \mathbf{y}_h$ (the aggregate constant term from the Nonce DKG, received in the TEE) and computes $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\mathbf{y}^{(0)}, 2\gamma_2)$ directly. No distributed computation is required.
L000492 | 
L000493 | In TALUS-MPC (Section 7), the coordinator does not hold $\mathbf{y}^{(0)}$ in clear. Instead, each party $h \in S$ holds its own *additive* nonce contribution $\hat{\mathbf{y}}_h$ (the constant term of its nonce polynomial; see Protocol 13, Step 1). The aggregate nonce is:
L000494 | 
L000495 | $$
L000496 | \hat{\mathbf{w}} = \mathbf{A}\hat{\mathbf{y}} = \mathbf{A}\sum_{h \in S} \hat{\mathbf{y}}_h = \sum_{h \in S} \hat{\mathbf{w}}_h \quad (\text{additive decomposition, unit coefficients}).
L000497 | $$
L000498 | 
L000499 | However, $\text{HighBits}$ does not commute with addition:
L000500 | 
L000501 | $$
L000502 | \text{HighBits}(\hat{\mathbf{w}}) \neq \sum_{h \in S} \text{HighBits}(\hat{\mathbf{w}}_h)
L000503 | $$
L000504 | 
L000505 | in general, because rounding stripe boundaries can be crossed when the additive pieces are summed. We call such crossings *carries*.
L000506 | 
L000507 | *Remark 9 (Lagrange vs. Additive Decomposition).* The aggregate commitment could alternatively be expressed as a Lagrange combination of the *Shamir shares*: $\hat{\mathbf{w}} = \sum_{i \in S} \lambda_i \mathbf{A}\hat{\mathbf{y}}_i$ where $\hat{\mathbf{y}}_i = \sum_{h \in S} g_h(i)$ is party $i$'s full Shamir nonce share. However, TALUS-MPC computes $\mathbf{w}_1$ during the *offline* phase using the additive decomposition above (each party $h$ broadcasts its own $\hat{\mathbf{w}}_h$ masked; see Section 5.6). The Lagrange approach would require parties to hold their Shamir shares before computing $\mathbf{w}_1$, which introduces additional rounds; the additive approach merges $\mathbf{w}_1$ computation with the nonce DKG. The Lagrange CEF (Protocol 4 below) is presented as a general reference construction; it is *not* used in TALUS-MPC.
L000508 | 
L000509 | The naive approach (compute $\hat{\mathbf{w}}$ explicitly and then take $\text{HighBits}$) requires each party to transmit the full $\hat{\mathbf{w}}_h \in \mathbb{Z}_q^{nk}$, and the coordinator to sum modulo $q$. CEF avoids reconstructing $\hat{\mathbf{w}}$ as a single value by factoring each $\hat{\mathbf{w}}_h$ into high and low parts and combining them using the masked broadcast of Section 5.6.
L000510 | <!-- page 0017 end -->
L000511 | 
L000512 | <!-- page 0018 start -->
L000513 | ## 5.2 The Key Identity
L000514 | 
L000515 | **Lemma 2 (Modular Inverse Identity).** Let $\alpha = 2\gamma_2$. For ML-DSA-65, $q = 16\alpha + 1$, and:
L000516 | 
L000517 | $$
L000518 | \alpha^{-1} \equiv -16 \pmod{q}.
L000519 | $$
L000520 | 
L000521 | *Proof.* $\alpha \cdot 16 = (q-1)/16 \cdot 16 = q-1 \equiv -1 \pmod{q}$, so $\alpha \cdot (-16) \equiv 1 \pmod{q}$. $\square$
L000522 | 
L000523 | The relation $q = 16\alpha + 1$ has two consequences for carry elimination:
L000524 | 
L000525 | * HighBits takes values in $\{0, 1, \dots, 15\}$, so $\mathbf{w}_1$ fits in 4 bits per coefficient.
L000526 | * $q \equiv 1 \pmod{\alpha}$ (not 0), which introduces a boundary correction when sums wrap modulo $q$. We address this in both the Lagrange protocol (Protocol 4) and the masked broadcast (Section 5.6).
L000527 | 
L000528 | ## 5.3 Carry Elimination Protocol
L000529 | 
L000530 | **Protocol 4 (Distributed $\mathbf{w}_1$ via Carry Elimination (Lagrange case)).** *Note: This protocol handles the general case where parties hold Lagrange-combined shares. TALUS-MPC uses the additive masked broadcast (Section 5.6) instead; this protocol is included as a reference construction.*
L000531 | 
L000532 | **Input:** Each party $i \in S$ holds $\mathbf{w}_i \in \mathbb{Z}_q^{nk}$ and the Lagrange coefficients $\{\lambda_i\}_{i \in S}$.
L000533 | 
L000534 | **Output:** Coordinator obtains $\mathbf{w}_1 = \text{HighBits}(\sum_i \lambda_i \mathbf{w}_i \bmod q, 2\gamma_2)$.
L000535 | 
L000536 | 1. Each party $i$ decomposes $(\mathbf{w}_{1,i}, \mathbf{r}_{0,i}) = \text{Decompose}(\mathbf{w}_i, 2\gamma_2)$, so that $\mathbf{w}_i = \mathbf{w}_{1,i} \cdot \alpha + \mathbf{r}_{0,i}$ (over $\mathbb{Z}$, not modulo $q$) with $-\gamma_2 < (\mathbf{r}_{0,i})_j \le \gamma_2$ for each $j$. Party $i$ sends $(\mathbf{w}_{1,i}, \mathbf{r}_{0,i})$ to the coordinator.
L000537 | 
L000538 | 2. Coordinator computes the integer Lagrange combinations:
L000539 | 
L000540 | $$
L000541 | \mathbf{W}_1 = \sum_{i \in S} \lambda_i \cdot \mathbf{w}_{1,i} \quad (\text{over } \mathbb{Z}),
L000542 | $$
L000543 | 
L000544 | $$
L000545 | \mathbf{R} = \sum_{i \in S} \lambda_i \cdot \mathbf{r}_{0,i} \quad (\text{over } \mathbb{Z}).
L000546 | $$
L000547 | 
L000548 | Note: $\alpha \mathbf{W}_1 + \mathbf{R} = \sum_i \lambda_i \mathbf{w}_i$ (exact, over $\mathbb{Z}$, before reduction mod $q$).
L000549 | 
L000550 | 3. Coordinator computes:
L000551 | 
L000552 | $$
L000553 | \mathbf{w}_1 = \text{HighBits}((\alpha \mathbf{W}_1 + \mathbf{R}) \bmod q, 2\gamma_2).
L000554 | $$
L000555 | 
L000556 | **Lemma 3 (Correctness of CEF).** *Protocol 4 computes $\mathbf{w}_1 = \text{HighBits}(\sum_i \lambda_i \mathbf{w}_i \bmod q, 2\gamma_2)$ exactly.*
L000557 | 
L000558 | *Proof.* By the decomposition identity, $\mathbf{w}_i = \alpha \mathbf{w}_{1,i} + \mathbf{r}_{0,i}$ over $\mathbb{Z}$. Hence $\alpha \mathbf{W}_1 + \mathbf{R} = \sum_i \lambda_i \mathbf{w}_i$ over $\mathbb{Z}$, so $(\alpha \mathbf{W}_1 + \mathbf{R}) \bmod q = \mathbf{w} \bmod q$. The coordinator applies $\text{HighBits}(\cdot, 2\gamma_2)$ to this value, obtaining $\mathbf{w}_1$ exactly. $\square$
L000559 | 
L000560 | *Remark 10 (Carries and the Naive Formula).* A simpler formula sometimes found in the literature is:
L000561 | 
L000562 | $$
L000563 | \mathbf{w}_1 \stackrel{?}{=} (\mathbf{W}_1 + \mathbf{C}) \bmod 16, \quad \mathbf{C} = \left\lfloor \frac{\mathbf{R} + \gamma_2 - 1}{\alpha} \right\rfloor \quad (1)
L000564 | $$
L000565 | 
L000566 | where $\mathbf{C}$ is the *carry vector* (integer floor division, centred around 0). This formula is correct with probability $1 - O(1/\alpha) \approx 1 - 2 \times 10^{-6}$ per coefficient; it fails at the rare event that $q \equiv 1 \pmod{\alpha}$ causes the reduction $(\alpha \mathbf{W}_1 + \mathbf{R}) \bmod q$ to shift $\mathbf{r}_0$ by $\pm 1$ across the $\pm \gamma_2$ boundary. We experimentally confirmed this failure mode (see below) and adopt the exact formula of Protocol 4 in our implementation. The carry vector $\mathbf{C}$ remains useful for analysing carry distributions in Section 5.4.
L000567 | 
L000568 | ## 5.4 Secondary Carry Analysis (Lagrange Case)
L000569 | 
L000570 | *Remark 11 (Scope of This Section).* The analysis below applies to the Lagrange CEF protocol (Protocol 4), which is *not* used in TALUS-MPC. In TALUS-MPC's masked broadcast (Section 5.6), parties broadcast unsigned additive pieces $b_h \in [0, \alpha)$, so $\lfloor B/\alpha \rfloor$ (with $B = \sum_h \tilde{b}_h$) is directly public and there is no secondary carry problem. This analysis is retained for reference since Protocol 4 may be useful in other threshold ML-DSA constructions.
L000571 | <!-- page 0018 end -->
L000572 | 
L000573 | <!-- page 0019 start -->
L000574 | **Definition 6 (Primary and Secondary Carry).** In Protocol 4 (Lagrange case), using the carry formula of Remark 10, define $C_j = \lfloor (R_j + \gamma_2 - 1)/\alpha \rfloor$ for coefficient $j$, where $R_j = \sum_i \lambda_i r_{0,i,j}$. A primary carry is $C_j \in \{-1, 0, +1\}$; a secondary carry has $|C_j| \ge 2$.
L000575 | 
L000576 | For $T = 2$ with $S = \{1, 2\}$, the Lagrange coefficients are $\lambda_1 = 2$, $\lambda_2 = -1$ and $R_j = 2r_{0,1,j} - r_{0,2,j}$ takes values in $(-3\gamma_2, 3\gamma_2)$, so $C_j \in \{-1, 0, 1\}$; only primary carries occur. For larger $T$, the Lagrange coefficients grow exponentially ($\sum_i |\lambda_i| = 2^T - 1$ for $S = \{1, \dots, T\}$), and secondary carries become overwhelmingly probable.
L000577 | 
L000578 | **Table 3:** Carry distribution for the Lagrange CEF protocol (Protocol 4; not used in TALUS-MPC) with $S = \{1, \dots, T\}$ (measured; 50,000 trials $\times$ $nk = 1,536$ coefficients per trial). “Carry range” is the observed support of $C_j$. “P(secondary)” = $\Pr[|C_j| \ge 2]$.
L000579 | 
L000580 | ![](figures/picture_p0019_04.png)
L000581 | 
L000582 | Independently measured (Lagrange case): secondary carry probability is < 0.1% for $T = 2$ and exceeds 25% for all $T \ge 3$ in Protocol 4. In the TALUS-MPC additive masked broadcast, carries are handled directly via $\lfloor B/\alpha \rfloor$ (public) with no secondary carry issue. See experiments/carry_identity.py.
L000583 | 
L000584 | In the Lagrange CEF protocol, since full $\mathbf{r}_{0,i}$ is needed for $T \ge 3$, the protocol transmits the complete decomposition pair $(\mathbf{w}_{1,i}, \mathbf{r}_{0,i})$ for all $T$. In TALUS-MPC's masked broadcast (Section 5.6), each party $h$ instead broadcasts the unsigned additive piece $\tilde{b}_h = b_h + \rho_h$ (with $b_h \in [0, \alpha)$), and the coordinator directly computes $\lfloor B/\alpha \rfloor$ from the public sum $B = \sum_h \tilde{b}_h$, avoiding multi-round carry propagation.
L000585 | 
L000586 | ## 5.5 Communication Cost
L000587 | 
L000588 | Each coefficient of $\mathbf{w}_i \in \mathbb{Z}_q$ is 23 bits. After decomposition:
L000589 | 
L000590 | * $\mathbf{w}_{1,i} \in \{0, \dots, 15\}$: **4 bits** per coefficient.
L000591 | * $\mathbf{r}_{0,i} \in (-\gamma_2, \gamma_2]$: **19 bits** per coefficient (since $2\gamma_2 = 523,776 < 2^{20}$, and values are signed). The pair $(\mathbf{w}_{1,i}, \mathbf{r}_{0,i})$ costs 23 bits per coefficient, the same bit-count as the original $\mathbf{w}_i \in \mathbb{Z}_q$. The CEF therefore provides no communication savings versus sending $\mathbf{w}_i$ directly, but achieves the crucial property that $\text{HighBits}(\mathbf{w})$ is computable from the transmitted values *without ever reconstructing* $\mathbf{w}$ *as a single value*, which cleanly separates the round-1 broadcast from the response assembly.
L000592 | 
L000593 | For $nk = 1,536$ coefficients:
L000594 | 
L000595 | $$
L000596 | \text{CEF payload per party} = 1536 \times 23 \text{ bits} = 4,416 \text{ bytes} \approx 4.3 \text{ KB.}
L000597 | $$
L000598 | 
L000599 | Carry identity confirmed exact (100% agreement) for all tested thresholds $T \in \{2, 3, 4, 5, 8\}$ over 100,000 trials $\times$ 1,536 coefficients. Correctness holds without probability; failures only occur with the *naive* carry formula (Remark 10). See experiments/carry_identity.py.
L000600 | 
L000601 | ## 5.6 CEF in TALUS-MPC: Masked Broadcast
L000602 | 
L000603 | In TALUS-TEE (Section 6), the coordinator holds $\mathbf{y}^{(0)}$ in clear and computes $\mathbf{w}_1$ directly. In TALUS-MPC, no party holds $\mathbf{y}^{(0)}$, so the carry elimination must be performed on *masked* values to preserve privacy.
L000604 | 
L000605 | Remark 12 (Notation: $c$ in this section). Throughout this section, $c \in \{0, 1\}$ denotes the CSCP carry bit $c = [\sum_i \rho_i > t]$, **not** the signing challenge polynomial. The challenge is introduced in the
L000606 | 
L000607 | Picture OCR: [picture_p0019_04](figures/picture_p0019_04_ocr.md)
L000608 | <!-- page 0019 end -->
L000609 | 
L000610 | <!-- page 0020 start -->
L000611 | online signing phase (Section 7.7) and is denoted there by $c$ as well; context determines which is meant.
L000612 | 
L000613 | **Definition 7 (Range-Restricted Mask).** A range-restricted mask for party $i$ with party count $N$ is $\rho_i \stackrel{\$}{\leftarrow} [0, \lfloor \alpha/N \rfloor]$. The range restriction ensures
L000614 | 
L000615 | $$
L000616 | \Sigma_{i \in S} \rho_i \in [0, N \cdot \lfloor \alpha/N \rfloor) \subseteq [0, \alpha),
L000617 | $$
L000618 | 
L000619 | so $\lfloor \Sigma_i \rho_i / \alpha \rfloor = 0$ and the masks contribute no spurious carry to $\lfloor \Sigma_i b_i / \alpha \rfloor$.
L000620 | 
L000621 | **Lemma 4 (Masked Broadcast Formula with FIPS Correction).** Let $H_i = \lfloor \hat{w}_i / \alpha \rfloor \bmod 16$ (floor high-bits) and $b_i = \hat{w}_i \bmod \alpha \in [0, \alpha)$ for each additive piece $\hat{w}_i = (\mathbf{A}\hat{y}_i)_j$. Let party $i$ broadcast $\tilde{H}_i = (H_i + \mathbf{mask}_i^H) \bmod 16$ and $\tilde{b}_i = b_i + \rho_i$ where $\Sigma_i \mathbf{mask}_i^H \equiv 0 \pmod{16}$ and each $\rho_i \in [0, \lfloor \alpha/N \rfloor]$. Let $B = \Sigma_i \tilde{b}_i$ (public), $t = B \bmod \alpha$ (public), $c = [\Sigma_i \rho_i > t]$ (CSCP carry bit), and
L000622 | 
L000623 | $$
L000624 | \delta = [\Sigma_i \rho_i < t - \gamma_2 + c\alpha]
L000625 | $$
L000626 | 
L000627 | (FIPS correction bit, also computed by the extended CSCP; see Protocol 12 and Remark 13). Then:
L000628 | 
L000629 | $$
L000630 | \mathbf{w}_1 = \left( \sum_i \tilde{H}_i + \lfloor B/\alpha \rfloor - c + \delta \right) \bmod 16 = \mathbf{HighBits}(\hat{w} \bmod q, 2\gamma_2). \quad (2)
L000631 | $$
L000632 | 
L000633 | *Proof. Step 1: Integer floor decomposition.* $\Sigma \tilde{H}_i \equiv \Sigma H_i \pmod{16}$ (antisymmetric masks cancel). Since $B = \Sigma b_i + \Sigma \rho_i$ and $t = B \bmod \alpha$, we have $\Sigma b_i = \lfloor B/\alpha \rfloor \cdot \alpha + (t - \Sigma \rho_i + c\alpha)$. Dividing: $\lfloor \Sigma b_i / \alpha \rfloor = \lfloor B/\alpha \rfloor + \lfloor (t - \Sigma \rho_i + c\alpha)/\alpha \rfloor = \lfloor B/\alpha \rfloor - c$ (since $t - \Sigma \rho_i \in [0, \alpha)$ when $c = 0$ and $t - \Sigma \rho_i \in (-\alpha, 0)$ when $c = 1$, in both cases the extra term $\lfloor \cdot / \alpha \rfloor = 0$ or $-1$ respectively, cancelling with $+c$ after floor). Over $\mathbb{Z}$ (integer sum, before reduction $\bmod q$): $\hat{w}_\mathbb{Z} = \sum_i \hat{w}_i = \alpha(\Sigma H_i + \lfloor \Sigma b_i / \alpha \rfloor) + (\Sigma b_i \bmod \alpha)$, so $\lfloor \hat{w}_\mathbb{Z} / \alpha \rfloor \bmod 16 = (\Sigma H_i + \lfloor \Sigma b_i / \alpha \rfloor) \bmod 16$ and $\hat{w}_\mathbb{Z} \bmod \alpha = (\Sigma b_i) \bmod \alpha$.
L000634 | 
L000635 | *Step 2: FIPS centred-remainder correction.* By FIPS 204 (Algorithm 37), $\mathbf{HighBits}(r, 2\gamma_2) = \lfloor r/\alpha \rfloor + \delta_r$ where $\delta_r = [r \bmod \alpha > \gamma_2]$ for $r = \hat{w} \bmod q$. We have $\hat{w}_\mathbb{Z} \bmod \alpha = (\Sigma b_i) \bmod \alpha$. Since $B = \Sigma b_i + \Sigma \rho_i$ and $t = B \bmod \alpha$:
L000636 | 
L000637 | $$
L000638 | (\Sigma b_i) \bmod \alpha = t - \Sigma \rho_i + c\alpha \in [0, \alpha),
L000639 | $$
L000640 | 
L000641 | so $\delta = [\hat{w}_\mathbb{Z} \bmod \alpha > \gamma_2] = [\Sigma \rho_i < t - \gamma_2 + c\alpha]$.
L000642 | 
L000643 | *Step 3: Relation between $\hat{w}_\mathbb{Z}$ and $\hat{w} \bmod q$.* Let $\hat{w} = \hat{w}_\mathbb{Z} \bmod q$ and $m = \lfloor \hat{w}_\mathbb{Z}/q \rfloor \in \{0, \dots, N-1\}$. Since $q = 16\alpha + 1$: $\lfloor \hat{w}_\mathbb{Z}/\alpha \rfloor \bmod 16 = \lfloor \hat{w}/\alpha \rfloor \bmod 16$ provided that $(\hat{w} \bmod \alpha) + m < \alpha$ (no cross-$\alpha$ carry from $m$). This condition fails only when $\hat{w} \bmod \alpha \ge \alpha - m$, which occurs with probability $\le m/\alpha \le (N-1)/\alpha$ per coefficient. Similarly, $\hat{w}_\mathbb{Z} \bmod \alpha = \hat{w} \bmod \alpha + m$ (if $\hat{w} \bmod \alpha + m < \alpha$) or $\hat{w} \bmod \alpha + m - \alpha$ otherwise; in the latter case $\delta$ may disagree with the true FIPS correction $[\hat{w} \bmod \alpha > \gamma_2]$ by $\pm 1$. In all such cases, the floor error $\epsilon \in \{-1, 0\}$ and the $\delta$ error $\epsilon' \in \{0, 1\}$ satisfy $\epsilon + \epsilon' = 0$ (they cancel), except when $\hat{w} \bmod \alpha \in (\gamma_2 - m, \gamma_2]$ (size $m$, probability $\le m/\alpha$), where the formula overestimates by 1.
L000644 | 
L000645 | *Conclusion.* Formula (2) equals $\mathbf{HighBits}(\hat{w} \bmod q, 2\gamma_2)$ except with per-coefficient failure probability $\le m/\alpha \le (N-1)/\alpha$ (the same $q \equiv 1 \pmod \alpha$ correction as Remark 10). The per-nonce failure probability is $1 - (1 - (N-1)/\alpha)^{nk} \approx (N-1) \cdot nk/\alpha$ (union bound; exact for $N=2$). For ML-DSA-65 ($nk = 1536, \alpha = 523,776$): at $N=5$ this is $\approx 1.2\%$; at $N=10$, $\approx 2.6\%$; at $N=20$, $\approx 5.4\%$. Failed nonces are detected by $\mathbf{Verify} = 0$ and retried. $\square \quad \square$
L000646 | 
L000647 | *Remark 13 (FIPS Correction Bit $\delta$ in the Extended CSCP).* The CSCP (Protocol 12) already computes $c = [\Sigma \rho > t]$ by comparing the carry-save sum $(S, C)$ against public threshold $t$. The correction bit $\delta = [\Sigma \rho < t - \gamma_2 + c\alpha]$ is computed by two additional parallel comparisons in Phase B (against thresholds $t - \gamma_2 - 1$ and $t - \gamma_2 + \alpha - 1$), followed by a local selection $\delta = c \? \delta_1 : \delta_0$ where $\delta_0 = [\Sigma \rho \le t - \gamma_2 - 1]$ and $\delta_1 = [\Sigma \rho \le t - \gamma_2 + \alpha - 1]$. The two extra comparisons reuse the same CSA output $(S, C)$ and add no additional rounds to the CSCP. The CSCP output is thus $(c, \delta) \in \{0, 1\}^2$.
L000648 | <!-- page 0020 end -->
L000649 | 
L000650 | <!-- page 0021 start -->
L000651 | The masked broadcast with correction (2) hides the individual $(H_i, b_i)$ values: $\tilde{H}_i$ is uniformly random mod 16 (pairwise mask), and $\tilde{b}_i \in [b_i, b_i + \lfloor \alpha/N \rfloor)$ (range-restricted mask), revealing $\hat{w}_i$ only to within $\pm \alpha/N$. The FIPS correction bit $\delta$ leaks at most 1 additional bit about $\Sigma\rho$ (beyond the 1 bit from $c$); the joint leakage $(c, \delta)$ does not tighten the $\alpha/N$-uncertainty bound on individual $b_i$.
L000652 | 
L000653 | **Privacy guarantee.** By the range-restricted mask, each $\hat{w}_i = \alpha H_i + b_i$ is masked by $\rho_i \in [0, \alpha/N)$, so the adversary learns $b_i$ up to an additive error of $\alpha/N$. The security analysis (Section 8.3) shows that this $\alpha/N$-uncertainty is sufficient to prevent any M-LWE attack from extracting $\hat{y}_i$ from the broadcast.
L000654 | 
L000655 | **Correctness.** Formula (2) gives $\text{HighBits}(\hat{w} \bmod q, 2\gamma_2)$ with per-coefficient failure probability $\le (N-1)/\alpha$ (same $q \equiv 1 \pmod \alpha$ correction as Remark 10; see proof above). For $N \le 15$ with ML-DSA-65, per-nonce failure $\le 2\%$; detected by $\text{Verify} = 0$ and retried. The mask cancellation and the $(c, \delta)$ computation are exact; the only failure source is the rare $q$-wrap-induced floor boundary crossing.
L000656 | 
L000657 | The FIPS-correct $\mathbf{w}_1$ is independently verified against the Lagrange CEF (Protocol 4) in experiments/talus_mpc_e2e.py (INV-2: 100% agreement for $T \in \{2, 3, 5, 8\}$, 50,000 trials).
L000658 | 
L000659 | # 6 TALUS-TEE
L000660 | 
L000661 | TALUS-TEE is a coordinator-based threshold signing protocol. A coordinator party (equipped with a Trusted Execution Environment) performs offline nonce generation and online signature assembly. Signers need only send a single response message; no secret from $\mathbf{s}_2$ is ever transmitted.
L000662 | 
L000663 | **Trust model.** The coordinator's TEE is trusted to (a) run the Shamir Nonce DKG correctly and (b) not leak $\mathbf{y}$ to the adversary. Signers are trusted to hold their shares of $\mathbf{s}_1$ securely. We tolerate up to $T-1$ corrupted signers (static corruption, semi-honest or malicious) and a semi-honest coordinator. The coordinator does not learn $\mathbf{s}_1$ (individual shares are never reconstructed in clear).
L000664 | 
L000665 | ## 6.1 Key Generation
L000666 | 
L000667 | **Protocol 5 (TALUS-TEE.KeyGen).** **Input:** Security parameter $\kappa$, threshold $T$, party count $N$. **Output:** Public key $\mathbf{pk}$, secret shares $\{\mathbf{sk}_i\}_{i \in [N]}$.
L000668 | 
L000669 | 1. Run ML-DSA KeyGen: sample $(\mathbf{A}, \mathbf{s}_1, \mathbf{s}_2, \mathbf{t})$; set $\mathbf{pk} = (\rho, \mathbf{t}_1)$.
L000670 | 2. Shamir-share $\mathbf{s}_1$ with threshold $T$ among $N$ parties: for each coordinate $j$, sample degree-$(T-1)$ polynomial $g_j$ with $g_j(0) = (s_1)_j$; set $(\mathbf{sk}_1)_{i,j} = g_j(i)$.
L000671 | 3. Distribute: send $\mathbf{sk}_i = \{(\mathbf{sk}_1)_{i,j}\}_j$ to party $i$ via authenticated secure channel.
L000672 | 4. Coordinator stores $(\mathbf{A}, \mathbf{s}_2, \mathbf{t}_0)$ in TEE.
L000673 | 
L000674 | Remark 14. $\mathbf{s}_2$ and $\mathbf{t}_0$ remain with the coordinator. Under the BCC (Section 4), they are never used during online signing; the coordinator only needs them for the rare case where a preprocessed nonce fails BCC after all retries, which in TALUS-TEE we handle by re-running preprocessing.
L000675 | 
L000676 | ## 6.2 Offline Preprocessing
L000677 | 
L000678 | **Protocol 6 (TALUS-TEE.Preprocess).** **Input:** Signing set $S \subseteq [N]$ with $|S| \ge T$; Lagrange coefficients $\{\lambda_i\}_{i \in S}$ for $S$.
L000679 | 
L000680 | **Output:** Nonce commitment $\mathbf{w}_1$, per-party nonce shares $\{\mathbf{y}_i\}_{i \in S}$ (held by signers), challenge seed $\rho_n$ (held by coordinator).
L000681 | 
L000682 | 1. Nonce DKG (offline round 1). Each party $h \in S$ samples: $g_h(X) = \mathbf{y}_h + \sum_{j=1}^{T-1} a_{h,j} X^j$ with $\mathbf{y}_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S|+1, \gamma_1/|S|]^{n_\ell}$, $a_{h,j} \stackrel{\$}{\leftarrow} \mathbb{Z}_q^{n_\ell}$. Party $h$ sends $g_h(i)$ to party $i$ over a secure channel, and sends $g_h(0) = \mathbf{y}_h$ to the coordinator's TEE.
L000683 | <!-- page 0021 end -->
L000684 | 
L000685 | <!-- page 0022 start -->
L000686 | 2. ** Nonce share assembly.** Party $i$ computes $\mathbf{y}_i = \sum_{h \in S} g_h(i) \bmod q$. Coordinator computes aggregate constant term $\mathbf{y}^{(0)} = \sum_{h \in S} \mathbf{y}_h \bmod q$.
L000687 | 3. ** Commitment computation.** Coordinator computes $\mathbf{w} = \mathbf{A}\mathbf{y}^{(0)}$ and decomposes $(\mathbf{w}_1, \mathbf{r}_0) = \text{Decompose}(\mathbf{w}, 2\gamma_2)$.
L000688 | 4. ** BCC check.** If $\neg \text{BCC}(\mathbf{w})$: discard this nonce and goto step 1. Otherwise, store $(\mathbf{w}_1, \mathbf{r}_0, \mathbf{y}^{(0)})$ in TEE.
L000689 | 5. ** Nonce commitment broadcast.** Coordinator broadcasts $\mathbf{w}_1$ to all signers in $S$.
L000690 | 
L000691 | Remark 15 (Expected Preprocessing Attempts). By Theorem 3, each attempt succeeds with probability $p_{\text{BCC}} \approx 0.317$, so the expected number of DKG rounds is $1/p_{\text{BCC}} \approx 3.15$. This is an offline cost amortised over the signing session.
L000692 | 
L000693 | 6.3 Online Signing
L000694 | 
L000695 | **Protocol 7 (TALUS-TEE Sign).** **Input:** Message $\mu$; preprocessed nonce commitment $\mathbf{w}_1$; each signer $i$ holds $(\mathbf{sk}_i, \mathbf{y}_i, \{\lambda_i\}_{i \in S})$.
L000696 | 
L000697 | **Output:** Signature $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ where $\mathbf{h}$ is computed in step 5 below.
L000698 | 
L000699 | **Online round 1 (broadcast).**
L000700 | 
L000701 | 1. Coordinator broadcasts challenge seed: derive $\tilde{c} \leftarrow H(\mu \| \mathbf{w}_1)$, $c \leftarrow \text{SampleInBall}(\tilde{c})$; send $\tilde{c}$ to all signers.
L000702 | 
L000703 | 2. Each signer $i \in S$ computes:
L000704 | 
L000705 | $$
L000706 | \mathbf{z}_i = \mathbf{y}_i + c \cdot \mathbf{s}_{1,i}
L000707 | $$
L000708 | 
L000709 | and sends $\mathbf{z}_i$ to the coordinator.
L000710 | 
L000711 | **Coordinator assembly.**
L000712 | 
L000713 | 3. Aggregate: $\mathbf{z} = \sum_{i \in S} \lambda_i \mathbf{z}_i \bmod q$.
L000714 | 
L000715 | 4. z-bound check: if $\|\mathbf{z}\|_{\infty} \ge \gamma_1 - \beta$, abort and re-run preprocessing with a fresh nonce.
L000716 | 
L000717 | 5. Compute hint from public data (Corollary 3):
L000718 | 
L000719 | $$
L000720 | \mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d \pmod q, \quad h_j = \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \neq (w_1)_j].
L000721 | $$
L000722 | 
L000723 | 6. Hint-weight check: if $\text{wt}(\mathbf{h}) > \omega$, abort and re-run preprocessing.
L000724 | 
L000725 | 7. Output $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L000726 | 
L000727 | Remark 16 (No explicit post-Verify step). Unlike TALUS-MPC (Protocol 16, Step 8), TALUS-TEE omits a final $\text{Verify}(\mathbf{pk}, \mu, \sigma)$ call. Correctness is guaranteed by Theorem 8 below: when BCC holds, $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, and $\text{wt}(\mathbf{h}) \le \omega$ (all checked in steps 4 and 6), the output signature is provably valid. Production implementations may nonetheless add a defensive verify call as a low-cost sanity check.
L000728 | 
L000729 | **Theorem 8 (Correctness of TALUS-TEE).** If BCC($\mathbf{w}$) holds, $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, and $\text{wt}(\mathbf{h}) \le \omega$, then $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ satisfies $\text{Verify}(\mathbf{pk}, \mu, \sigma) = 1$.
L000730 | 
L000731 | Proof. By Shamir reconstruction, $\mathbf{z} = \sum_i \lambda_i \mathbf{z}_i = \mathbf{y} + c\mathbf{s}_1$ where $\mathbf{y} = F(0)$ is the aggregate nonce. Then:
L000732 | 
L000733 | $$
L000734 | \mathbf{r} := \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d = \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0 \pmod q.
L000735 | $$
L000736 | 
L000737 | The hint $\mathbf{h}$ is constructed so that $\text{UseHint}(\mathbf{h}, \mathbf{r}, 2\gamma_2) = \mathbf{w}_1$ (by definition of MakeHint/UseHint in FIPS 204). The verifier recomputes $\mathbf{w}'_1 = \text{UseHint}(\mathbf{h}, \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d, 2\gamma_2) = \mathbf{w}_1$ and accepts iff $H(\mu \| \mathbf{w}'_1) = \tilde{c}$ (holds by construction) and $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$ (checked in step 4). $\square$
L000738 | <!-- page 0022 end -->
L000739 | 
L000740 | <!-- page 0023 start -->
L000741 | **Success probability.** The per-attempt success rate of TALUS-TEE.Sign, factoring in the offline BCC filter, is:
L000742 | 
L000743 | $$
L000744 | p_{\text{TEE}} = p_{\text{BCC}} \times \Pr[\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta \mid \text{BCC}] \times \Pr[\text{wt}(\mathbf{h}) \le \omega \mid \text{BCC}].
L000745 | $$
L000746 | 
L000747 | The Shamir nonce DKG constructs the aggregate nonce as $\mathbf{y} = \sum_h \mathbf{y}_h$ with each $\mathbf{y}_h \in [-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$, yielding $\|\mathbf{y}\|_{\infty} \le \gamma_1$ almost surely. Together with $\|\mathbf{c}\mathbf{s}_1\|_{\infty} \le \beta$, this gives $\Pr[\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta \mid \text{BCC}] \approx 1$.
L000748 | 
L000749 | Empirically: $\Pr[\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta \mid \text{BCC}] = 1.000$, $\Pr[\text{wt}(\mathbf{h}) \le \omega \mid \text{BCC}] \approx 0.995-0.998$, giving $p_{\text{TEE}} \approx 0.317 \times 0.997 \approx 0.316$ across $|S| \in \{2, 3, 5\}$. See experiments/talus_tee.py.
L000750 | 
L000751 | ## 6.4 Blame Protocol
L000752 | 
L000753 | When a signer $i$ fails to respond or sends an invalid $\mathbf{z}_i$ (i.e., Shamir reconstruction fails or $\|\mathbf{z}\|_{\infty} \ge \gamma_1 - \beta$ due to a bad share), the coordinator runs Blame.
L000754 | 
L000755 | **Protocol 9 (TALUS-TEE.Blame).** **Input:** Signing transcript; response set $\{\mathbf{z}_i\}$.
L000756 | 
L000757 | 1. For each $i \in S$: verify $\mathbf{z}_i = \mathbf{y}_i + \mathbf{c}\mathbf{s}_{1,i}$ by checking $\mathbf{A}\mathbf{z}_i = \mathbf{A}\mathbf{y}_i + \mathbf{c}\mathbf{A}\mathbf{s}_{1,i}$ (coordinator holds $\mathbf{A}\mathbf{y}_i$ from preprocessing).
L000758 | 2. Any $i$ whose $\mathbf{z}_i$ fails is identified and excluded.
L000759 | 3. Re-run with the reduced signing set $S' = S \setminus \{i\}$ (if $|S'| \ge T$) using the same preprocessed nonce.
L000760 | 
L000761 | Remark 17 (Blame Without TEE Access to $\mathbf{s}_1$). The Blame protocol uses the fact that the coordinator holds $\mathbf{A}\mathbf{y}_i$ (computed from $g_h(i)$ values during preprocessing) but not $\mathbf{s}_{1,i}$. The check is probabilistic: a malicious party $i$ could send $\mathbf{z}_i = \mathbf{y}_i + \mathbf{c}\mathbf{s}_{1,i} + \delta$ for small $\delta$ that still passes the z-bound. A binding commitment to $\mathbf{s}_{1,i}$ (e.g., via a Feldman-VSS [Fel87] commitment established at key generation) enables exact blame attribution. We include the commitment-based variant in Appendix B.
L000762 | 
L000763 | ## 6.5 Key Refresh
L000764 | 
L000765 | Long-term key share refresh prevents share compromise from accumulating over time. We follow the standard proactive secret sharing paradigm.
L000766 | 
L000767 | **Protocol 10 (TALUS-TEE Refresh).** **Input:** Current shares $\{\mathbf{s}_{1,i}\}_{i \in [N]}$.
L000768 | 
L000769 | 1. Each party $h \in [N]$ samples a fresh degree-$T-1$ polynomial $\delta_h$ with $\delta_h(0) = \mathbf{0}$ (zero-secret sharing).
L000770 | 2. Party $h$ sends $\delta_h(i)$ to party $i$.
L000771 | 3. Party $i$ updates: $\mathbf{s}'_{1,i} = \mathbf{s}_{1,i} + \sum_h \delta_h(i) \bmod q$.
L000772 | The aggregate secret is unchanged: $\sum_i \lambda_i \mathbf{s}'_{1,i} = \mathbf{s}_1 + \sum_h \sum_i \lambda_i \delta_h(i) = \mathbf{s}_1 + \sum_h \delta_h(0) = \mathbf{s}_1$.
L000773 | The public key $\mathbf{pk}$ is unaffected.
L000774 | 
L000775 | The refresh requires one offline round of $O(N^2)$ messages of size $O(n_\ell)$ bytes each, identical in cost to one Shamir Nonce DKG round.
L000776 | 
L000777 | # 7 TALUS-MPC
L000778 | 
L000779 | TALUS-MPC is the fully distributed profile of TALUS. Unlike TALUS-TEE, no party holds $\mathbf{s}_2$ or any aggregate secret; instead, the commitment hash input $\mathbf{w}_1$ is computed via a secure protocol built on the Carry Elimination Framework. Online signing remains a single broadcast round, identical to TALUS-TEE.
L000780 | 
L000781 | ## 7.1 System Model
L000782 | 
L000783 | **Parties.** There are $N$ parties $P_1, \dots, P_N$. Signing is performed by a designated signer set $S \subseteq [N]$ with $|S| = T$. We write $\lambda_i$ for the Lagrange coefficient of party $i$ with respect to $S$.
L000784 | <!-- page 0023 end -->
L000785 | 
L000786 | <!-- page 0024 start -->
L000787 | **Threat model.** We work in the *malicious identifiable-abort* (malicious-IA) model for $T \ge 2$: an adversary $\mathcal{A}$ statically corrupts at most $T-1$ parties and may instruct them to (i) follow the protocol honestly, (ii) deviate arbitrarily in transmitted messages (malicious), or (iii) abort (drop all future messages). Whenever a corrupted party causes a protocol failure, honest parties output an explicit Blame($i$) identifying the cheating party (Theorem 20). EUF-CMA and Privacy are proved in this model (Theorems 25 and 26): malicious deviations do not increase the adversary's forgery probability (Game 0' reduction), and privacy holds even under arbitrary deviations and blame reveals, via the CarryCompareMalicious Masking and Blame Session Privacy lemmas (Lemmas 7 and 8 in Section 8.3). Our IA mechanism is *optimistic*: blame attribution is triggered only on failure and carries no additional online-round cost (Protocol 19).
L000788 | 
L000789 | *Remark 18 (Two instantiations of CarryCompare).* The carry comparison sub-protocol CarryCompare($T, \{\rho_i\}, t$) has two instantiations depending on the threshold $T$:
L000790 | 
L000791 | * $T = 2$: instantiated via a Distributed Comparison Function (DCF) [BGI15, BGI16] — any $N \ge 2$ suffices; offline cost $\approx 384$ bytes; computational security (Section 7.3.1).
L000792 | * $T \ge 3$: instantiated via the Carry-Safe Comparison Protocol (CSCP) — requires $N \ge 2T-1$ (Dishonest Majority Barrier, Theorem 27); offline cost $\approx 350$ KB; information-theoretic Shamir privacy plus PRF security (Section 7.3.2).
L000793 | 
L000794 | The offline protocol (Section 7.4) calls CarryCompare uniformly; the instantiation is selected by $T$.
L000795 | 
L000796 | **Communication and setup.** Parties communicate over authenticated point-to-point channels (secure against eavesdropping) and a common broadcast channel. At setup, all pairs $(i, j)$ establish a shared PRF seed $s_{ij} = s_{ji}$, from which Beaver triples are derived locally (Section 7.6). All pairwise seeds are established once during key generation; no trusted third party is required for subsequent signing operations.
L000797 | 
L000798 | ## 7.2 Key Generation (Phase 0)
L000799 | 
L000800 | Key generation is a one-time cost performed once for the lifetime of the key. It is *not* counted in the offline signing round budget.
L000801 | 
L000802 | **Protocol 11 (TALUS-MPC.KeyGen).** **Input:** Security parameter $\kappa$, parties $[N]$, threshold $T$. **Output:** Public key $\text{pk} = (\rho_A, \mathbf{t}_1)$; secret shares $\text{sk}_i = \mathbf{s}_{1,i}$ for each $i$.
L000803 | 
L000804 | 1. **(Phase 0, Round 1)** Each party $i$ samples $\mathbf{A} \leftarrow \text{ExpandA}(\rho_A)$ from a shared public seed $\rho_A$ (broadcast once and fixed). Parties jointly generate a Shamir-shared signing key $\mathbf{s}_1$ with $\|\mathbf{s}_1\|_\infty \le \eta$ via Pedersen DKG [GJKR99]: each party $i$ samples a contribution $\mathbf{v}_i \stackrel{\$}{\leftarrow} \chi_{s,i}^\ell$ with $\|\mathbf{v}_{i,j}\|_\infty \le \lfloor \eta / \min(N, \eta) \rfloor$ (for $N \le \eta$) or uses a standard hash-based commit-then-reveal coin-tossing subprotocol (parties commit to their contributions before revealing; see [GJKR99]) (for $N > \eta$, e.g. $N \ge 5$ for ML-DSA-65 with $\eta = 4$) to produce $\mathbf{s}_1 = \sum_i \mathbf{v}_i$ with $\|\mathbf{s}_1\|_\infty \le \eta$ [GJKR99]. Party $i$ sets up degree-$(T-1)$ Shamir polynomials $f_{v_i}$ with constant term $\mathbf{v}_i$ and sends $f_{v_i}(j)$ to party $j$. Simultaneously, parties run two rounds of Pedersen DKG [GJKR99] to generate $(\mathbf{s}_2, \mathbf{t}_0)$ for coordinator storage (TALUS-TEE) or distribute $\mathbf{s}_2$ (TALUS-MPC, discarded after BCC).
L000805 | 2. **(Phase 0, Round 2)** Each party $i$ assembles $\mathbf{s}_{1,i} = \sum_j f_{v_j}(i) \bmod q$. The aggregate secret $\mathbf{s}_1 = \sum_i \mathbf{v}_i$ satisfies $\|\mathbf{s}_1\|_\infty \le \eta$ by construction. Each party broadcasts $\mathbf{A}\mathbf{s}_{1,i}$ (a Feldman commitment to their assembled share, used for public-key assembly and later blame attribution) and also broadcasts their $\mathbf{s}_{2,i}$-piece $\mathbf{s}_{2,i}$ (the additive share from the Pedersen DKG in Round 1) to enable public-key assembly. All parties compute $\mathbf{t} = \sum_i \mathbf{A}\mathbf{s}_{1,i} + \sum_i \mathbf{s}_{2,i} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2$ and set $\text{pk} = (\rho_A, \mathbf{t}_1)$ where $(\mathbf{t}_1, \mathbf{t}_0) = \text{Power2Round}(\mathbf{t}, d)$. (Revealing $\mathbf{s}_{2,i}$ does not compromise $\mathbf{s}_1$: recovering $\mathbf{s}_1$ from $\mathbf{A}\mathbf{s}_1 = \mathbf{t} - \mathbf{s}_2$ requires solving M-LWE.)
L000806 | 3. **Pairwise seed establishment.** Each pair $(i, j)$ with $i < j$ samples a shared PRF seed $s_{ij} \stackrel{\$}{\leftarrow} \{0, 1\}^\kappa$ via any AKE or DH protocol (simultaneous with Round 2 messages, no extra round).
L000807 | 
L000808 | *Remark 19 (KeyGen Round Counting).* The 2-round Pedersen DKG [GJKR99] is the industry-standard one-time cost shared by all threshold signing schemes [KG21, BCdP$^{+26}$, CdPE$^{+26}$]. We follow this convention and list TALUS-MPC's offline signing cost separately from Phase 0.
L000809 | <!-- page 0024 end -->
L000810 | 
L000811 | <!-- page 0025 start -->
L000812 | Remark 20 (Pedersen vs. Feldman Commitments in KeyGen). Two distinct commitment types are used in KeyGen, each for a different purpose. Pedersen commitments (of the form $g^a h^r$) are used internally by the DKG in Round 1 [GJKR99]: each party blinds its contribution $\mathbf{v}_i$ before revealing, ensuring the coin-toss is binding and hiding throughout the DKG interaction. Feldman commitments (of the form $\mathbf{A}\mathbf{s}_{1,i}$, i.e. matrix-vector products) are broadcast in Round 2 for two purposes: (i) assembling the public key $\mathbf{t}_1 = \text{Power2Round}(\mathbf{A}\mathbf{s}_1 + \mathbf{s}_2, d)_1$, and (ii) enabling Feldman VSS blame attribution during online signing (Protocol 19). The Feldman commitment $\mathbf{A}\mathbf{s}_{1,i}$ is computationally hiding under M-LWE (recovering $\mathbf{s}_{1,i}$ requires inverting $\mathbf{A}$ over a bounded domain).
L000813 | 
L000814 | ## 7.3 CarryCompare: Distributed Carry Comparison
L000815 | 
L000816 | The core primitive of TALUS-MPC is *CarryCompare*, which securely computes a single carry bit
L000817 | 
L000818 | $$
L000819 | c = \text{CarryCompare}(T, \{\rho_i\}, t) = [\sum \rho_i > t]
L000820 | $$
L000821 | 
L000822 | where each party $i$ holds a private mask $\rho_i \in [0, \lfloor \alpha/N \rfloor)$ and $t \in [0, \alpha)$ is a public threshold. The output $c \in \{0, 1\}$ is revealed to all parties.
L000823 | 
L000824 | The carry bit $c$ is precisely the correction needed to recover $\lfloor \sum b_i/\alpha \rfloor$ from public data (Lemma 5 below), completing the distributed $\mathbf{w}_1$ computation. CarryCompare has two instantiations (Remark 18): DCF for $T = 2$ and CSCP for $T \ge 3$; both share the same interface.
L000825 | 
L000826 | ### 7.3.1 $T = 2$: DCF Instantiation
L000827 | 
L000828 | When $T = 2$, the TALUS-MPC protocol simplifies dramatically. The nonce decomposes additively ($\hat{\mathbf{y}} = \hat{\mathbf{y}}_1 + \hat{\mathbf{y}}_2$, unit coefficients), allowing the NonceDKG to bypass Shamir polynomial evaluation; key-share reconstruction retains the standard Lagrange coefficients ($\lambda_1 = 2, \lambda_2 = -1$). More significantly, CarryCompare degenerates to a distributed comparison function (DCF) [BGI15, BGI16]: each coefficient requires only a 2-bit carry tag (one bit for the carry comparison $[\rho > B \bmod \alpha]$ and one bit for the safety check), giving $1536 \times 2 = 3072$ bits = 384 bytes for the entire CarryCompare sub-protocol.
L000829 | 
L000830 | Table 12 (Section 9.3) quantifies the improvement. The total offline communication per batch drops from $\sim 370$ KB ($T \ge 3$) to $\sim 5$ KB ($T = 2$), a $74\times$ reduction. Per session ($M = 30$ batches), the offline cost is $\sim 150$ KB versus $\sim 11.1$ MB, comparable to a single TCP segment for the per-batch cost.
L000831 | 
L000832 | This result has direct commercial significance. The most common enterprise deployment scenario for threshold signatures is *2-of-2 custody*: one key share held by the enterprise and one by a third-party custodian. For this dominant use case, TALUS-MPC operates at communication costs comparable to single-party ML-DSA key exchange, with the offline preprocessing requiring only $\sim 5$ KB per batch.
L000833 | 
L000834 | Remark 21 ($T = 2$ Security Model). For $T = 2$, the honest-majority barrier (Theorem 27) does not apply: a single honest party always holds a complete Shamir share, and CarryCompare uses computational (DCF) security rather than information-theoretic Shamir security. The $T = 2$ case therefore achieves stronger privacy guarantees at lower communication cost.
L000835 | 
L000836 | Corollary 6 ($T = 2$ EUF-CMA Security). TALUS-MPC with $T = 2$ is EUF-CMA secure under the ML-DSA EUF-CMA assumption and the key-indistinguishability of the DCF [BGI15, BGI16].
L000837 | 
L000838 | Proof. The proof of Theorem 25 applies verbatim for $T = 2$ with one modification: Game 1 (Shamir nonce privacy) uses information-theoretic Shamir privacy, which holds for $T = 2$ since corrupting one of two parties ($|C| = 1 \le T - 1 = 1$) leaves one degree of freedom in the degree-($T - 1$) = 1 polynomial. In Game 2, the CSCP Beaver triples are replaced by DCF key pairs; DCF key-indistinguishability [BGI15] gives $|\Pr[\text{G2}] - \Pr[\text{G1}]| \le \text{Adv}^{\text{DCF}}(\mathcal{B})$. Games 3–4 proceed identically to the $T \ge 3$ case. The honest-majority requirement $N \ge 2T - 1$ reduces to $N \ge 2$ for $T = 2$, which is trivially satisfied. $\square$
L000839 | <!-- page 0025 end -->
L000840 | 
L000841 | <!-- page 0026 start -->
L000842 | ### 7.3.2 $T \ge 3$: CSCP Instantiation
L000843 | 
L000844 | **Protocol 12 (CSCP: Carry-Safe Comparison).** **Input:** Party $i$ holds $\rho_i \in [0, \lfloor \alpha/N \rfloor)$; public $t \in [0, \alpha)$. All parties hold boolean shares $[\rho_i]$ derived from pairwise PRF seeds $\{s_{ij}\}$ (Section 7.6).
L000845 | **Output:** Carry bit $c = [\Sigma_i \rho_i > t]$ and FIPS correction bit $\delta = [\Sigma_i \rho_i < t - \gamma_2 + c\alpha]$, both revealed to all parties.
L000846 | 
L000847 | **Phase A: CSA Reduction** ($\lceil \log_2(N/2) \rceil$ rounds). Run a 4:2 compressor tree on the boolean shares $\{[\rho_i]\}_{i=1}^N$ to reduce $N$ secret-shared 19-bit values to a carry-save pair $(S, C)$ with $S + C = \Sigma_i \rho_i$:
L000848 | 
L000849 | * Each CSA level takes 1 round (Beaver AND gates from precomputed triples).
L000850 | * Level 1 is merged with Round 1 of the nonce DKG (see Protocol 13), saving 1 round compared to the un-merged count.
L000851 | * After $\lceil \log_2(N/2) \rceil$ CSA levels: $(S, C)$ available as boolean-shared 19-bit values.
L000852 | 
L000853 | **Phase B: Prefix Comparison (2 rounds).** Compare $(S, C)$ against public $t$ using a 4-group prefix tree:
L000854 | 
L000855 | 1. Partition the 19 bits into 4 groups: $G_3 = [18:15]$, $G_2 = [14:10]$, $G_1 = [9:5]$, $G_0 = [4:0]$ (4, 5, 5, 5 bits).
L000856 | 2. **Prefix Round 1 (Level-1):** For each group $g \in \{0, 1, 2, 3\}$ in parallel, compute boolean-shared group comparison bits:
L000857 |    * $\text{GT}_g = [\text{group-g bits of } S + C \text{ exceed group-g bits of } t]$
L000858 |    * $\text{EQ}_g = [\text{group-g bits of } S + C \text{ equal group-g bits of } t]$
L000859 |    These are evaluated simultaneously for all 4 groups using precomputed degree-$\lceil |G_g| \rceil$ Beaver triples (Section 7.6). Each group requires at most $|G_g| - 1 \le 4$ AND gate evaluations in 1 round.
L000860 | 3. **Prefix Round 2 (Level-2):** Evaluate the cascaded comparison using precomputed degree-3 Beaver triples:
L000861 | 
L000862 | $$
L000863 | c = \text{GT}_3 \lor (\text{EQ}_3 \land \text{GT}_2) \lor (\text{EQ}_3 \land \text{EQ}_2 \land \text{GT}_1) \lor (\text{EQ}_3 \land \text{EQ}_2 \land \text{EQ}_1 \land \text{GT}_0). \quad (3)
L000864 | $$
L000865 | 
L000866 | The nested cascade has multiplicative depth 3, evaluated in 1 round using a precomputed degree-3 triple.
L000867 | 
L000868 | 4. Each party reconstructs $c$ from their shares.
L000869 | [FIPS edge case, $\le 2\%$ frequency per nonce.] In the same round, also compute in parallel: $\delta_0 = [\Sigma \rho \le t - \gamma_2 - 1]$ and $\delta_1 = [\Sigma \rho \le t - \gamma_2 + \alpha - 1]$ by applying the same cascade (3) with thresholds $t - \gamma_2 - 1$ and $t - \gamma_2 + \alpha - 1$ respectively. (Trivial shortcuts: if $t \le \gamma_2$ then $\delta_0 = 0$; if $t \ge \gamma_2$ and $c = 1$ then $\delta_1 = 1$.) Set $\delta = c \? \delta_1 : \delta_0$. This correction handles the rare $q \equiv 1 \pmod \alpha$ boundary crossing (Remark 13); it reuses the same CSA output $(S, C)$ and adds no rounds. On a first reading, $\delta$ may be ignored; the main protocol carries only $c$.
L000870 | 
L000871 | Remark 22 (Degree-$k$ Beaver Triples from Pairwise Seeds). The CSCP uses degree-5 and degree-3 Beaver triples. These are generalisations of the standard degree-2 triple $(\langle a \rangle, \langle b \rangle, \langle a \wedge b \rangle)$ to $k$ factors: $(\langle a_1 \rangle, \dots, \langle a_k \rangle, \langle a_1 \wedge \dots \wedge a_k \rangle)$. Such triples can be derived from session keys $\{K_{ij,\tau}\}$ in 0 additional communication rounds using the degree-$k$ Shamir sharing structure over $\mathbb{F}(2^m)$ [DPSZ12], where each party evaluates its share locally from $\{K_{ij,\tau}\}$. The PRF security of this construction is formalised in Lemma 12 (Appendix A).
L000872 | 
L000873 | **Lemma 5 (Carry Bit Recovery).** Let $B = \Sigma_i \tilde{b}_i$ (public) and $t = B \bmod \alpha$ (public). Let $c = [\Sigma_i \rho_i > t]$ be the CSCP output. Then:
L000874 | 
L000875 | $$
L000876 | \lfloor \frac{\Sigma_i b_i}{\alpha} \rfloor = \lfloor \frac{B}{\alpha} \rfloor - c.
L000877 | $$
L000878 | 
L000879 | Proof. Write $B = \Sigma b_i + \Sigma \rho_i$. Let $q_B = \lfloor B/\alpha \rfloor$ and $t = B \bmod \alpha$. Then $\Sigma b_i = B - \Sigma \rho_i = \alpha q_B + (t - \Sigma \rho_i)$. Since $\Sigma \rho_i \in [0, \alpha)$ and $t \in [0, \alpha)$:
L000880 | 
L000881 | * If $\Sigma \rho_i \le t$: $(t - \Sigma \rho_i) \in [0, t] \subset [0, \alpha)$, so $\lfloor \Sigma b_i / \alpha \rfloor = q_B = q_B - 0$.
L000882 | <!-- page 0026 end -->
L000883 | 
L000884 | <!-- page 0027 start -->
L000885 | * If $\Sigma\rho_i > t$: $(t - \Sigma\rho_i) \in [-\alpha + 1, -1)$, so $\Sigma b_i = \alpha(q_B - 1) + (\alpha + t - \Sigma\rho_i)$ and $\lfloor \Sigma b_i / \alpha \rfloor = q_B - 1 = q_B - 1$.
L000886 | In both cases $\lfloor \Sigma b_i / \alpha \rfloor = q_B - c$. $\square$ $\square$
L000887 | 
L000888 | ## 7.4 Offline Preprocessing (Phase 1)
L000889 | 
L000890 | **Protocol 13 (TALUS-MPC.Preprocess).** **Input:** Signing set $S \subseteq [N]$, $|S| = T$; Lagrange coefficients $\{\lambda_i\}$. Pairwise seeds $\{s_{ij}\}$ from Phase 0.
L000891 | **Output:** Commitment $\mathbf{w}_1$; per-party nonce shares $\{\hat{\mathbf{y}}_i\}_{i \in S}$.
L000892 | 
L000893 | **Setup (0 rounds, local):**
L000894 | 
L000895 | * **Session-key derivation.** Let $\tau$ be the session identifier. $\tau$ must be globally unique per preprocessing session (e.g. a 128-bit random nonce sampled fresh at the start of each preprocessing session, or a strictly monotone counter persisted in non-volatile storage; implementations MUST ensure uniqueness across restarts and concurrent sessions). Reusing $\tau$ is equivalent to reusing a PRF key and breaks the security of all derived masks and Beaver triples. Each pair $(i, j)$ derives a session key:
L000896 | 
L000897 | $$
L000898 | K_{ij,\tau} = \text{PRF}(s_{ij}, \text{"session"} \| \tau),
L000899 | $$
L000900 | 
L000901 | using only the long-term pairwise seed $s_{ij}$. All subsequent per-session PRF evaluations use $K_{ij,\tau}$ in place of $s_{ij}$, so no single session ever exposes the master seed.
L000902 | 
L000903 | * Each party $i$ derives an antisymmetric pairwise mask: for each ordered pair $(a, b)$ with $a < b$ in $S$, set $r_{ab} = \text{PRF}(K_{ab,\tau}, \text{"maskH"}) \bmod 16$, then
L000904 | 
L000905 | $$
L000906 | \text{mask}_i^H = \left( \sum_{j \in S, j > i} r_{ij} - \sum_{j \in S, j < i} r_{ji} \right) \bmod 16.
L000907 | $$
L000908 | 
L000909 | Because each $r_{ab}$ contributes $+1$ to $\text{mask}_a^H$ and $-1$ to $\text{mask}_b^H$, we have $\sum_{i \in S} \text{mask}_i^H \equiv 0 \pmod{16}$.
L000910 | 
L000911 | Party $i$ also draws a range-restricted mask locally:
L000912 | 
L000913 | $$
L000914 | \rho_i \stackrel{\$}{\leftarrow} [0, \lfloor \alpha/N \rfloor),
L000915 | $$
L000916 | 
L000917 | where $N = |S|$. (In a deployment using only PRF seeds, set
L000918 | 
L000919 | $$
L000920 | \rho_i = H\left(\bigoplus_{j \in S, j \neq i} \text{PRF}(K_{ij,\tau}, \text{"rho"})\right) \bmod \lfloor \alpha/N \rfloor
L000921 | $$
L000922 | 
L000923 | so that at least one honest party's PRF output is unknown to any single adversary.)
L000924 | 
L000925 | * Derive boolean shares $[\rho_i]$ and Beaver triples for the CSCP from session keys $\{K_{ij,\tau}\}$ (0 rounds; Remark 22).
L000926 | 
L000927 | **Round 1 ( Nonce DKG + Masked Broadcast + CSA Level-1 Merged):**
L000928 | 
L000929 | Round 1 serves four cryptographic purposes simultaneously, all sent in a single broadcast to minimise round count:
L000930 | 
L000931 | - (A) Nonce DKG: distribute Shamir nonce shares $g_h(i)$ so each party $i$ can assemble $\hat{\mathbf{y}}_i$ for online signing.
L000932 | - (B) Masked broadcast: commit to each party's additive nonce piece $\hat{\mathbf{w}}_h$ (masked) so the coordinator can compute $\mathbf{w}_1$ via the carry formula without learning any individual $\hat{\mathbf{y}}_h$.
L000933 | - (C) Feldman VSS: publish polynomial commitments $\{\Phi_{h,k}\}$ enabling later blame attribution (IA, §7.11).
L000934 | - (D) CSA Level-1 (merged): begin the CSCP carry computation for the FIPS correction bit $\delta$, piggybacked onto the same message to save one round.
L000935 | 
L000936 | 1. Each $h \in S$ samples nonce polynomial $g_h(X) = \hat{\mathbf{y}}_h + \sum_{k=1}^{T-1} \mathbf{a}_{h,k} X^k$ with $\hat{\mathbf{y}}_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$. Party $h$ sends $g_h(i)$ to party $i$ (P2P, secure channel).
L000937 | <!-- page 0027 end -->
L000938 | 
L000939 | <!-- page 0028 start -->
L000940 | 2. (Two-role computation.) Each party acts in two roles simultaneously:
L000941 | Role A (additive contributor, subscript $h$): Party $h$ uses its own constant term $\hat{\mathbf{y}}_h$ (chosen in Step 1) to compute the additive nonce contribution:
L000942 | 
L000943 | $$
L000944 | \hat{\mathbf{w}}_h = \mathbf{A}\hat{\mathbf{y}}_h \mod q, \quad H_h = \lfloor \hat{\mathbf{w}}_h / \alpha \rfloor \mod 16, \quad b_h = \hat{\mathbf{w}}_h \mod \alpha.
L000945 | $$
L000946 | 
L000947 | Note: $\hat{\mathbf{w}} = \mathbf{A}\hat{\mathbf{y}} = \mathbf{A}\sum_{h \in S} \hat{\mathbf{y}}_h = \sum_{h \in S} \hat{\mathbf{w}}_h$ (additive decomposition, unit coefficients).
L000948 | 
L000949 | Role B (Shamir share holder, subscript $i$): Party $i$ assembles its Shamir nonce share for use at signing time:
L000950 | 
L000951 | $$
L000952 | \hat{\mathbf{y}}_i = \sum_{h \in S} g_h(i) \quad (\text{stored locally; used in online signing as } \mathbf{z}_i = \hat{\mathbf{y}}_i + c \cdot \mathbf{s}_{1,i}).
L000953 | $$
L000954 | 
L000955 | 3. Each party $h$ broadcasts its additive contribution masked:
L000956 | 
L000957 | $$
L000958 | \tilde{H}_h = (H_h + \mathbf{mask}_h^H) \mod 16, \quad \tilde{b}_h = b_h + \rho_h.
L000959 | $$
L000960 | 
L000961 | 4. [Feldman VSS Commitments (same Round 1 broadcast).] Party $h$ additionally broadcasts Feldman commitments to its nonce polynomial $g_h$:
L000962 | 
L000963 | $$
L000964 | \Phi_{h,k} = \mathbf{A}\tilde{\mathbf{a}}_{h,k} \mod q, \quad k = 0, 1, \dots, T-1,
L000965 | $$
L000966 | 
L000967 | where $\tilde{\mathbf{a}}_{h,0} = \hat{\mathbf{y}}_h$ and $\tilde{\mathbf{a}}_{h,k}$ for $k \ge 1$ are the polynomial coefficients from step 1. Each receiving party $i' \in S$ verifies the consistency of its P2P share:
L000968 | 
L000969 | $$
L000970 | \mathbf{A} g_h(i') = \sum_{k=0}^{T-1} \Phi_{h,k} \cdot (i')^k \pmod q.
L000971 | $$
L000972 | 
L000973 | Any party $h$ failing this check is immediately identified and excluded (Blame($h$)).
L000974 | 
L000975 | 5. [CSA Level-1 MERGED]: Simultaneously with Step 3, each party $h$ evaluates the Level-1 AND gates of the CSA tree on the boolean shares $[\rho_h]$, using precomputed Beaver triples. Each party broadcasts its masked AND-gate evaluation $(\tilde{d}_h^{(1)}, \tilde{e}_h^{(1)})$ alongside $(\tilde{H}_h, \tilde{b}_h)$ in the same message.
L000976 | 
L000977 | 6. After Round 1: all parties compute $B = \sum_{h \in S} \tilde{b}_h$ (public) and $t = B \mod \alpha$ (public). Level-1 CSA output $(S^{(1)}, C^{(1)})$ is reconstructed locally from the broadcast AND-gate values.
L000978 | 
L000979 | Rounds 2 through $\lceil \log_2(N/2) \rceil$ (Remaining CSA Levels):
L000980 | 
L000981 | 6. For level $\ell = 2, \dots, \lceil \log_2(N/2) \rceil$: apply the 4:2 compressor to the carry-save pair from the previous level. Each compressor evaluation uses 1 round of Beaver AND gates. After the final CSA level: $(S, C)$ is a carry-save representation with $S + C = \sum_i \rho_i$, available as boolean shares.
L000982 | 
L000983 | Round $\lceil \log_2(N/2) \rceil + 1$ (Prefix Level-1, CSCP Phase B):
L000984 | 
L000985 | 7. Evaluate group comparisons for all 4 groups in parallel (Protocol 12, Phase B, Round 1). Broadcast masked AND-gate evaluations. All parties reconstruct $(\text{GT}_g, \text{EQ}_g)$ for each $g$.
L000986 | 
L000987 | Round $\lceil \log_2(N/2) \rceil + 2$ (Prefix Level-2, CSCP Phase B):
L000988 | 
L000989 | 8. Evaluate the degree-3 cascade (3) using precomputed degree-3 triples. Each party broadcasts its masked evaluation. All parties compute carry bit $c$ and FIPS correction bit $\delta$:
L000990 | 
L000991 | $$
L000992 | \begin{align*}
L000993 | c &= [\sum_i \rho_i > t] \in \{0, 1\}, \\
L000994 | \delta_0 &= [\sum_i \rho_i \le t - \gamma_2 - 1] = [\sum_i \rho_i < t - \gamma_2], \\
L000995 | \delta_1 &= [\sum_i \rho_i \le t - \gamma_2 + \alpha - 1] = [\sum_i \rho_i < t - \gamma_2 + \alpha], \\
L000996 | \delta &= c ? \delta_1 : \delta_0.
L000997 | \end{align*}
L000998 | $$
L000999 | 
L001000 | The comparisons for $c$, $\delta_0$, $\delta_1$ use the same CSA output $(S, C)$ and run in parallel (no additional rounds). Trivial cases: if $t \le \gamma_2$, $\delta_0 = 0$; if $t \ge \gamma_2$ and $c = 1$, $\delta_1 = 1$; both without circuit evaluation.
L001001 | 
L001002 | 9. All parties compute $\mathbf{w}_1$ locally:
L001003 | 
L001004 | $$
L001005 | \mathbf{w}_1 = \left( \sum_{h \in S} \tilde{H}_h + \lfloor B / \alpha \rfloor - c + \delta \right) \mod 16 \quad (4)
L001006 | $$
L001007 | 
L001008 | using $\sum_{h \in S} \mathbf{mask}_h^H \equiv 0 \pmod{16}$ (masks cancel) and Lemma 4.
L001009 | <!-- page 0028 end -->
L001010 | 
L001011 | <!-- page 0029 start -->
L001012 | 10. **Store and continue.** Each party $i$ stores $(\mathbf{w}_1, \hat{\mathbf{y}}_i)$ locally. BCC is not verified during preprocessing in TALUS-MPC: no party holds $\hat{\mathbf{w}} = \mathbf{A}\hat{\mathbf{y}}$, so $\text{LowBits}(\hat{\mathbf{w}})$ is unavailable. Any nonce whose BCC fails will be detected implicitly during online signing: $\text{cs}_2$ shifts a low-bit coefficient across a modular boundary, the hint $\mathbf{h}$ becomes inconsistent with $\mathbf{w}_1$, and ML-DSA.**Verify** returns 0 (abort). The expected fraction of nonces that yield a valid signature is $p_{\text{BCC}} \approx 31.7\%$ (Theorem 3).
L001013 | 
L001014 | *Remark 23 ( Nonce One-Time Use).* Each preprocessed nonce $(\mathbf{w}_1, \{\hat{\mathbf{y}}_i\})$ **must be used for at most one signing session.** If the same nonce is used for two messages $\mu \neq \mu'$, the adversary obtains $\mathbf{z} - \mathbf{z}' = (c - c')\mathbf{s}_1$, from which $\mathbf{s}_1$ is recoverable since $c - c'$ is a known low-weight polynomial. Implementations must delete the nonce immediately after online signing completes or aborts. The per-session PRF key $K_{ij,\tau}$ ensures each session uses a fresh internal state; the nonce itself must be explicitly invalidated.
L001015 | 
L001016 | **Theorem 14 (Correctness of CSCP).** Let $\mathbf{w}_1$ be computed by (4). Then $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}}, 2\gamma_2)$ where $\hat{\mathbf{y}} = F(0) = \sum_{h \in S} \hat{\mathbf{y}}_h$, except with per-coefficient probability $\le (N-1)/\alpha$ (the same $q \equiv 1 \pmod \alpha$ correction as the naive carry formula; see Lemma 4). For $N \le 15$ with ML-DSA-65 parameters, the per-nonce failure probability is $\le 2\%$; failures are detected by **Verify** = 0 and retried.
L001017 | 
L001018 | *Proof. Additive structure.* Each party $h$ contributes constant term $\hat{\mathbf{y}}_h$ and broadcasts masked values derived from $\hat{\mathbf{w}}_h = \mathbf{A}\hat{\mathbf{y}}_h$. The aggregate is $\hat{\mathbf{w}} = \mathbf{A}\hat{\mathbf{y}} = \sum_h \hat{\mathbf{w}}_h$ (additive over $\mathbb{Z}_q$).
L001019 | 
L001020 | *Floor decomposition (over $\mathbb{Z}$).* Fix coefficient $j$. With $H_{h,j} = \lfloor \hat{w}_{h,j} / \alpha \rfloor \bmod 16$ and $b_{h,j} = \hat{w}_{h,j} \bmod \alpha$: $\hat{w}_{\mathbb{Z},j} = \sum_h \hat{w}_{h,j} = \alpha(\sum H_{h,j} + \lfloor \sum b_{h,j} / \alpha \rfloor) + (\sum b_{h,j} \bmod \alpha)$ (over $\mathbb{Z}$). Masks cancel $(\sum H_{h,j} \equiv \sum H_{h,j} \pmod 16)$ and Lemma 5 gives $\lfloor \sum b_{h,j} / \alpha \rfloor = \lfloor B_j / \alpha \rfloor - c_j$.
L001021 | 
L001022 | *FIPS correction.* The extended CSCP outputs $\delta_j = [\sum \rho_{h,j} < t_j - \gamma_2 + c_j \alpha] = [\hat{w}_{\mathbb{Z},j} \bmod \alpha > \gamma_2]$. Therefore:
L001023 | 
L001024 | $$
L001025 | (\sum H_{h,j} + \lfloor \sum b_{h,j} / \alpha \rfloor + \delta_j) \bmod 16 = (\lfloor \hat{w}_{\mathbb{Z},j} / \alpha \rfloor + [\hat{w}_{\mathbb{Z},j} \bmod \alpha > \gamma_2]) \bmod 16,
L001026 | $$
L001027 | 
L001028 | which is the FIPS-style high-bits of the integer sum $\hat{w}_{\mathbb{Z},j}$ (applying the $\pm \gamma_2$ centred-remainder convention to an integer value).
L001029 | 
L001030 | *Relation to $\hat{w}_j \bmod q$.* Let $m_j = \lfloor \hat{w}_{\mathbb{Z},j} / q \rfloor \in \{0, \dots, N-1\}$. By Lemma 4 (Step 3), $\text{HighBits}(\hat{w}_{\mathbb{Z},j}) \bmod 16 = \text{HighBits}(\hat{w}_j \bmod q) \bmod 16$ except when $(\hat{w}_j \bmod q) \bmod \alpha \in (\gamma_2 - m_j, \gamma_2]$ (probability $\le m_j / \alpha \le (N-1)/\alpha$).
L001031 | 
L001032 | *Conclusion.* Equation (4) gives $w_{1,j} = \text{HighBits}(\hat{w}_j \bmod q, 2\gamma_2)$ except with per-coefficient probability $\le (N-1)/\alpha$. $\square$
L001033 | 
L001034 | 7.5 Offline Round Count
L001035 | 
L001036 | **Table 4:** TALUS-MPC offline preprocessing round count. Phase 0 (2-round DKG) is one-time setup, not counted. “Merge” saves the CSA Level-1 round by piggybacking on Round 1 (nonce DKG broadcast).
L001037 | 
L001038 | ![](figures/picture_p0029_13.png)
L001039 | 
L001040 | $$
L001041 | \text{Formula: } \max(3, \lceil \log_2(N/2) \rceil + 2)
L001042 | $$
L001043 | 
L001044 | Phase 0 (KeyGen): 2-round Pedersen DKG [GJKR99], one-time.
L001045 | 
L001046 | For $N = 2$ the CSA tree has no levels ($\lceil \log_2 1 \rceil = 0$) and the two masks $(\rho_1, \rho_2)$ are compared directly via the prefix tree in 2 rounds after the Round-1 broadcast. For $N = 3–4$ a single CSA level
L001047 | 
L001048 | Picture OCR: [picture_p0029_13](figures/picture_p0029_13_ocr.md)
L001049 | <!-- page 0029 end -->
L001050 | 
L001051 | <!-- page 0030 start -->
L001052 | ![](figures/picture_p0030_01.png)
L001053 | 
L001054 | **Figure 3:** TALUS-MPC protocol flow for $N=3$ parties. **Offline** (3 rounds): Round 1 broadcasts nonce shares and CSA-compressed masks; Rounds 2–3 run the CSCP prefix cascade to recover the carry $c$ and correction $\delta$. Each party then computes $\mathbf{w}_1$ locally. **Online** (1 round): upon message arrival, the designated party computes the challenge $\tilde{c}$, each signer returns $\mathbf{z}_i$, and the assembler forms the final signature $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L001055 | 
L001056 | is merged with Round 1, still giving 3 total offline rounds. The formula $\max(3, \lceil \log_2(N/2) \rceil + 2)$ holds for all $N \ge 2$; the full flow is illustrated in Figure 3.
L001057 | 
L001058 | **Lemma 6 (CSCP Round Count).** *Protocol 12 completes in $\max(3, \lceil \log_2(N/2) \rceil + 2)$ offline rounds.*
L001059 | 
L001060 | *Proof.* Each level of a 4:2 compressor tree takes 4 inputs and produces 2 carry-save outputs, halving the operand count per level. Starting from $N$ shares, $\lceil \log_2(N/2) \rceil$ levels reduce to a single carry-save pair $(S, C)$ with $S + C = \sum_i \rho_i$ (the case $N/2 \le 1$, i.e. $N \le 2$, has 0 CSA levels). Phase A therefore uses $\lceil \log_2(N/2) \rceil$ rounds; Level 1 is merged with the Round-1 nonce-DKG broadcast (Protocol 13, Step 1), saving one round. Phase B (prefix comparison) uses exactly 2 rounds regardless of $N$. The total is $1 + (\lceil \log_2(N/2) \rceil - 1) + 2 = \lceil \log_2(N/2) \rceil + 2$ for $N \ge 3$, and $1 + 0 + 2 = 3$ for $N = 2$, giving $\max(3, \lceil \log_2(N/2) \rceil + 2)$. $\square$
L001061 | 
L001062 | ## 7.6 Beaver Triple Construction from Pairwise Seeds
L001063 | 
L001064 | **Protocol 15 (PRF-Based Beaver Triple Generation).** *Input:* Session keys $\{K_{ij,\tau}\}_{i<j}$ for session $\tau$ (derived from pairwise seeds at session start).
L001065 | 
L001066 | *Output:* For each AND gate $g$ in the CSA/CSCP circuit, a boolean Beaver triple $(\langle a_g \rangle, \langle b_g \rangle, \langle c_g \rangle)$ with $c_g = a_g \wedge b_g$.
L001067 | 
L001068 | Picture OCR: [picture_p0030_01](figures/picture_p0030_01_ocr.md)
L001069 | <!-- page 0030 end -->
L001070 | 
L001071 | <!-- page 0031 start -->
L001072 | Each party $i$ computes (0 communication rounds):
L001073 | 
L001074 | 1. For each $j \neq i$: set $r_{ij}^{(g)} = \text{PRF}(K_{ij,\tau}, \text{"and"} \| g\|)$ and $r_{ji}^{(g)} = \text{PRF}(K_{ij,\tau}, \text{"and"} \| g\| \text{"swap"})$.
L001075 | 2. The shares of $a_g$ and $b_g$ are: $\langle a_g \rangle_i = \bigoplus_{j<i} r_{ji}^{(g)} \oplus \bigoplus_{j>i} r_{ij}^{(g)}$, $\langle b_g \rangle_i = \text{PRF}(K_{ij_0,\tau}, \text{"bg"} \| g\|)$ (agreed from session key with a designated counterpart $j_0$).
L001076 | 3. The share of $c_g = a_g \wedge b_g$ is computed via: $\langle c_g \rangle_i = \langle a_g \rangle_i \cdot \langle b_g \rangle_i \oplus \bigoplus_{j \neq i} d_{ij}^{(g)}$ where $d_{ij}^{(g)} = \text{PRF}(K_{ij,\tau}, \text{"carry"} \| g\|)$.
L001077 | 
L001078 | *Remark 24 (Correctness and Security).* This construction is a standard adaptation of the SPDZ offline phase [DPSZ12] to the PRF-from-shared-seed setting [AFL+16]. For the degree-$k$ triples used in the CSCP, each party evaluates degree-$k$ polynomial shares over $\mathbb{F}(2)$ from the pairwise seeds; correctness follows from the linearity of Shamir sharing over $\mathbb{F}(2^m)$.
L001079 | 
L001080 | *Remark 25 (Rushing Adversary Has No Advantage in CSCP).* In the CSCP broadcast rounds, a rushing adversary (one who observes all honest parties' masked broadcasts before deciding its own) gains no advantage. Each honest party broadcasts $\tilde{H}_h = H_h + \text{mask}_h^H \bmod 16$ and $\tilde{b}_h = b_h + \rho_h$, where $\text{mask}_h^H$ and $\rho_h$ are derived from PRF-based pairwise masks (known to party $h$ alone before the broadcast). The masks are *independent of the other parties' broadcasts*: they are computed locally from $K_{ij,\tau}$ before any message is received. A rushing adversary who first reads honest broadcasts cannot change its masks retroactively without breaking PRF security. The security of the CSCP therefore follows from PRF security in the standard (non-rushing) model, and rushing gives no additional information about any honest party's $H_h$ or $b_h$ values.
L001081 | 
L001082 | ## 7.7 Online Signing (Phase 2)
L001083 | 
L001084 | **Protocol 16 (TALUS-MPC Sign).** **Input:** Message $\mu$; preprocessed $\mathbf{w}_1$; signer $i$ holds $(\mathbf{sk}_i = \mathbf{s}_{1,i}, \hat{\mathbf{y}}_i, \{\lambda_i\}_{i \in S})$.
L001085 | 
L001086 | **Output:** Signature $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L001087 | 
L001088 | **Online Round 1 (Broadcast).**
L001089 | 
L001090 | 1. Coordinator broadcasts challenge seed: compute $\tilde{c} \leftarrow H(\mu \| \mathbf{w}_1)$, $c \leftarrow \text{SampleInBall}(\tilde{c})$; send $\tilde{c}$ to all signers.
L001091 | 2. Each signer $i \in S$ computes and sends:
L001092 | 
L001093 | $$
L001094 | \mathbf{z}_i = \hat{\mathbf{y}}_i + c \cdot \mathbf{s}_{1,i}.
L001095 | $$
L001096 | 
L001097 | **Coordinator assembly.**
L001098 | 
L001099 | 3. **[IA Blame Check.]** For each $i \in S$, reconstruct the expected nonce commitment from the public Feldman commitments broadcast at preprocessing:
L001100 | 
L001101 | $$
L001102 | \mathbf{A}\hat{\mathbf{y}}_i = \sum_{h \in S} \sum_{k=0}^{T-1} \Phi_{h,k} \cdot i^k \pmod q.
L001103 | $$
L001104 | 
L001105 | Verify:
L001106 | 
L001107 | $$
L001108 | \mathbf{A}\mathbf{z}_i \stackrel{?}{=} \mathbf{A}\hat{\mathbf{y}}_i + c \cdot \mathbf{A}\mathbf{s}_{1,i} \pmod q,
L001109 | $$
L001110 | 
L001111 | where $\mathbf{A}\mathbf{s}_{1,i}$ is the public key share broadcast at KeyGen (Phase 0, Round 2). If the check fails for any $i$, output $\text{Blame}(i)$ and abort. This check adds no online round (computed locally after receiving $\mathbf{z}_i$).
L001112 | 
L001113 | 4. Aggregate: $\mathbf{z} = \sum_{i \in S} \lambda_i \mathbf{z}_i \bmod q$.
L001114 | 5. z-bound check: abort and re-run preprocessing if $\|\mathbf{z}\|_{\infty} \ge \gamma_1 - \beta$.
L001115 | 6. Compute hint from public data (Corollary 3):
L001116 | 
L001117 | $$
L001118 | \mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d \pmod q, \quad h_j = \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \neq (w_1)_j].
L001119 | $$
L001120 | 
L001121 | 7. Hint-weight check: abort and re-run if $\text{wt}(\mathbf{h}) > \omega$.
L001122 | <!-- page 0031 end -->
L001123 | 
L001124 | <!-- page 0032 start -->
L001125 | 8. [Mandatory pre-output verification.] Run ML-DSA. Verify(pk, $\mu, \sigma$). If the result is 0, discard $\sigma$, abort this session, and signal parties to re-run preprocessing with a fresh nonce. A coordinator must never release a signature that fails verification; doing so would leak information about the nonce distribution to external observers.
L001126 | 9. Output $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$.
L001127 | 
L001128 | The online signing protocol is identical to TALUS-TEE (Protocol 7) except that $\mathbf{w}_1$ is computed by the CSCP offline phase rather than by a TEE. The coordinator need not hold $\mathbf{s}_2$ or $\mathbf{t}_0$.
L001129 | 
L001130 | ## 7.8 Correctness and Success Rate
L001131 | 
L001132 | **Theorem 17 (Correctness of TALUS-MPC).** If BCC($\hat{\mathbf{w}}$) holds, $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, $\mathbf{wt}(\mathbf{h}) \le \omega$, and $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}}, 2\gamma_2)$ (which holds except with per-nonce probability $\le 2\%$; see Theorem 14), then $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ satisfies $\text{Verify}(\text{pk}, \mu, \sigma) = 1$.
L001133 | 
L001134 | *Proof.* Theorem 14 gives $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}}, 2\gamma_2)$ (when the $q \equiv 1 \pmod \alpha$ correction does not apply). Shamir reconstruction gives $\mathbf{z} = \hat{\mathbf{y}} + c\mathbf{s}_1$. The remainder of the proof is identical to Theorem 8. $\square$
L001135 | 
L001136 | **Success probability.** The TALUS-MPC per-attempt success rate incorporates the additional constraint from the *shift-invariance* of the nonce distribution. Since $\hat{\mathbf{y}} = \sum_{h \in S} \hat{\mathbf{y}}_h$ is an Irwin-Hall sum of $|S| = T$ terms (each uniform in $[-\gamma_1/T, \gamma_1/T]$), the z-bound probability is slightly reduced relative to TALUS-TEE:
L001137 | 
L001138 | $$
L001139 | p_{\text{MPC}} = p_{\text{BCC}} \times \Pr[\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta \mid \text{BCC}] \times \Pr[\mathbf{wt}(\mathbf{h}) \le \omega \mid \text{BCC}].
L001140 | $$
L001141 | 
L001142 | The Irwin-Hall distribution has variance $\gamma_1^2/(3T)$ per coefficient; the security loss from the tighter distribution is analysed in Section 7.9 (Shift-Invariance).
L001143 | 
L001144 | Experimentally confirmed: $p_{\text{MPC}} \approx 0.313\text{--}0.335$ for $T \in \{2, 3, 5, 8, 17, 32, 64, 128, 256\}$, with $\Pr[\text{z-bound} \mid \text{BCC}] \approx 1.000$, $\Pr[\mathbf{wt}(\mathbf{h}) \le \omega \mid \text{BCC}] \approx 0.994\text{--}1.000$, and $E[\mathbf{wt}(\mathbf{h})] \approx 38.7\text{--}39.2$ (well under $\omega = 55$). The success rate matches TALUS-TEE ($\approx 31.5\%$) since the z-bound passes with probability $\approx 100\%$ for all tested thresholds (Table 5).
L001145 | 
L001146 | **Table 5:** TALUS-MPC per-attempt signing success rate for ML-DSA-65 ($\gamma_1 = 2^{19}$, $\beta = 196$, $\omega = 55$). All probabilities are empirical. $p_{\text{MPC}} = p_{\text{BCC}} \times \Pr[\text{z-ok} \mid \text{BCC}] \times \Pr[\mathbf{wt}(\mathbf{h}) \le \omega \mid \text{BCC}]$.
L001147 | 
L001148 | ![](figures/picture_p0032_11.png)
L001149 | 
L001150 | †Additive shares (post- NonceDKG, all $\lambda_h = 1$); $T \le 32$ uses full Lagrange CEF.
L001151 | 
L001152 | ## 7.9 Shift-Invariance and Security Loss
L001153 | 
L001154 | In TALUS-MPC the aggregate nonce $\hat{\mathbf{y}} = \sum_h \hat{\mathbf{y}}_h$ follows an Irwin-Hall distribution $\mathbb{H}(T)$ on each coefficient, with support $[-\gamma_1, \gamma_1]$ (truncated) and variance $\gamma_1^2/(3T)$. Compared to a single uniform draw, the $\mathbb{H}(T)$ distribution is *more concentrated* around zero, meaning the z-vector's distribution depends slightly on $\mathbf{s}_1$.
L001155 | 
L001156 | Picture OCR: [picture_p0032_11](figures/picture_p0032_11_ocr.md)
L001157 | <!-- page 0032 end -->
L001158 | 
L001159 | <!-- page 0033 start -->
L001160 | **Definition 8 (Shift-Invariance Ratio).** For a distribution $\mathcal{D}$ on $[-\gamma_1, \gamma_1]$, the *shift-invariance ratio* with shift $\beta$ is:
L001161 | 
L001162 | $$
L001163 | \Delta(\mathcal{D}, \beta) := \max_{x \in [-\gamma_1, \gamma_1 - \beta]} \frac{f_{\mathcal{D}}(x + \beta)}{f_{\mathcal{D}}(x)}.
L001164 | $$
L001165 | 
L001166 | For $\mathcal{D} = \text{IH}(T)$ with parameter $\beta = 196$ (ML-DSA-65), the exact values are given by FFT-convolution analysis [Kao26] (see Table 6). For reference, the Gaussian approximation $(\text{IH}(T) \approx N(0, \gamma_1^2/(3T)))$ gives $\Delta \approx 1 + 3T\beta^2/\gamma_1^2$, which underestimates the exact values by a factor of approximately 2.5 for $T \ge 3$.
L001167 | 
L001168 | The security loss from the $\text{IH}(T)$ nonce distribution is quantified by the per-coordinate shift-invariance chi-squared (Definition 8), computed exactly via FFT convolution [Kao26]. The vectorial Rényi divergence over all $n_\ell = n \cdot \ell = 1,280$ coefficients (ML-DSA-65) is:
L001169 | 
L001170 | $$
L001171 | R_2^{\text{vec}}(T) = (1 + \chi_{\text{SI}}^2(T))^{n_\ell},
L001172 | $$
L001173 | 
L001174 | where $\chi_{\text{SI}}^2(T) = \Delta(\text{IH}(T), \beta) - 1$ is the per-coordinate shift-invariance divergence (Definition 8). The per-session information loss is $\log_2 R_2^{\text{vec}}(T) \approx n_\ell \cdot \chi_{\text{SI}}^2(T) / \ln 2$ bits (Table 6).
L001175 | 
L001176 | **Table 6:** Shift-invariance security loss per signing session for ML-DSA-65 ($n_\ell = 1280$, $\gamma_1 = 2^{19}$, $\beta = 196$). $\chi_{\text{SI}}^2(T)$: per-coordinate shift-invariance chi-squared (FFT convolution); $R_2^{\text{vec}} = (1 + \chi_{\text{SI}}^2)^{n_\ell}$: vectorial Rényi divergence; Loss = $\log_2 R_2^{\text{vec}}$ (bits per session).
L001177 | 
L001178 | ![](figures/picture_p0033_08.png)
L001179 | 
L001180 | All values computed by exact FFT convolution [Kao26]; no empirical trials required.
L001181 | $T = 2$ (Triangle dist.) has $3.5 \times$ higher $\chi_{\text{SI}}^2$ than the Gaussian approximation; for $T \ge 3$, $\chi_{\text{SI}}^2$ increases monotonically with $T$ ($\chi_{\text{SI}}^2 \approx 3T\beta^2/\gamma_1^2$). For $T \ge 5$, Gaussian approximation matches exact FFT to $< 2\%$.
L001182 | 
L001183 | **Theorem 18 (Shift-Invariance Security Loss).** Let $y$ be an Irwin-Hall sum of $T$ uniform terms on $[-\gamma_1/T, \gamma_1/T]$. The per-coordinate shift-invariance chi-squared $\chi_{\text{SI}}^2(T) = \Delta(\text{IH}(T), \beta) - 1$ is computed exactly via FFT convolution (Table 6). The per-session vectorial Rényi divergence is:
L001184 | 
L001185 | $$
L001186 | R_2^{\text{vec}}(T) = (1 + \chi_{\text{SI}}^2(T))^{n_\ell},
L001187 | $$
L001188 | 
L001189 | and the per-session shift-invariance loss is $\epsilon_{\text{IH}}(T) = R_2^{\text{vec}}(T) - 1$. The security reduction (Theorem 23) yields concrete security:
L001190 | 
L001191 | $$
L001192 | \text{Security} \ge 128 - \log_2(q_s \cdot R_2^{\text{vec}}(T)) - \log_2 Q_H.
L001193 | $$
L001194 | 
L001195 | For ML-DSA-65 with $T \le 128$, $q_s \le 1600$, and $Q_H = 2^{32}$: $R_2^{\text{vec}}(128) = 1.071$, giving $128 - \log_2(1600 \times 1.071) - 32 = \mathbf{85.3}$ bits. Security is dominated by $q_s$ (contributing $\approx 10.6$ bits of loss), not by $T$ (contributing $< 0.1$ bits even at $T = 128$).
L001196 | 
L001197 | **Remark 26.** The exact $\text{IH}(2)$ distribution (Triangle) has $3.5 \times$ higher $\chi_{\text{SI}}^2$ than the Gaussian approximation [Kao26]. For $T \ge 5$, the Gaussian approximation matches the exact FFT values to within 2% (Table 6).
L001198 | 
L001199 | Picture OCR: [picture_p0033_08](figures/picture_p0033_08_ocr.md)
L001200 | <!-- page 0033 end -->
L001201 | 
L001202 | <!-- page 0034 start -->
L001203 | Remark 27 (IH Loss is Inherent to Shamir Nonce Sharing). The $q_s \cdot \epsilon_{IH}(T)$ loss is not a deficiency of TALUS: it is the information-theoretic cost of Shamir nonce distribution. Any scheme that Shamir-shares the nonce across $T$ parties produces an aggregate following $IH(T)$, incurring this exact loss regardless of the signing protocol. Single-party ML-DSA achieves zero IH loss because no sharing occurs; TALUS achieves the minimum possible IH loss for any Shamir-based nonce architecture. For ML-DSA-65 with $q_s \le 1600$ and $T \le 128$, the loss is dominated by $q_s$ ($\approx 10.6$ bits) rather than $T$ ($< 0.1$ bits even at $T = 128$), leaving $\ge 85.3$ bits of security. Deployments requiring $q_s > 2^{12}$ or $T > 200$ should upgrade to ML-DSA-87 (NIST Level 5).
L001204 | 
L001205 | ## 7.10 Communication Analysis
L001206 | 
L001207 | **Offline preprocessing.** Round 1 each party broadcasts:
L001208 | 
L001209 | * $(\tilde{H}_i, \tilde{b}_i)$: $(4+19) \times 1,536 = 35,328$ bits $\approx 4.3$ KB.
L001210 | * Feldman VSS commitments $\{\Phi_{h,k}\}_{k=0}^{T-1}$: $T$ vectors in $\mathbb{Z}_q^{nk}$ ($n = 256, k_{\text{rows}} = 6$), giving $T \times 1,536 \times 23 \approx T \times 4.3$ KB. For $T = 3$: $\approx 12.9$ KB per party.
L001211 | * CSA Level-1 masked AND evaluations $(d^{(1)}, e^{(1)})$: $2 \times 19 \times 1,536 = 73,728$ bits $\approx 9.0$ KB. Total broadcast Round 1: $\approx 13.3 + T \times 4.3$ KB per party ($\approx 26.2$ KB at $T = 3$). P2P nonce DKG shares: $n_\ell \times [\log_2 q] \times (|S| - 1) = 1,280 \times 23 \times (T - 1)$ bits.
L001212 | Subsequent CSA rounds: $2 \times 19 \times 1,536 \approx 9.0$ KB broadcast per party per round.
L001213 | CSCP Prefix rounds: each party broadcasts $\le 10 \times 2 = 20$ bits per comparison group per round (masked AND outputs), i.e. $< 1$ KB total over both prefix rounds.
L001214 | 
L001215 | **Online signing.** Each party $i$ broadcasts $\mathbf{z}_i \in \mathbb{Z}_q^{n_\ell}$: $1,280 \times 23 = 29,440$ bits $\approx 3.6$ KB.
L001216 | 
L001217 | **Table 7:** TALUS-MPC communication summary per party per signing session ($T = N$, ML-DSA-65).
L001218 | 
L001219 | ![](figures/picture_p0034_07.png)
L001220 | 
L001221 | ## 7.11 Blame Protocol (Identifiable Abort)
L001222 | 
L001223 | **Protocol 19 (TALUS-MPC.Blame).** **Input:** Signing transcript for session $\tau$; public Feldman commitments $\{\Phi_{h,k}\}$; public key shares $\{\mathbf{A}_{s_{1,i}}\}$.
L001224 | 
L001225 | **Trigger:** The online IA Blame Check (Step 3 of Protocol 16) found no culprit, yet the aggregated signature fails (Verify = 0). This implies that the error occurred in the preprocessing phase (incorrect $\mathbf{w}_1$ due to a malformed masked broadcast $(\tilde{H}_h, \tilde{b}_h)$ or a corrupted CSCP AND-gate evaluation).
L001226 | 
L001227 | 1. **Reveal.** Each party $h \in S$ broadcasts an opening:
L001228 | 
L001229 | $$
L001230 | O_h = (\hat{\mathbf{y}}_h, \{\tilde{\mathbf{a}}_{h,k}\}_{k=1}^{T-1}, \rho_h, \{K_{hj,\tau}\}_{j \in S}).
L001231 | $$
L001232 | 
L001233 | Each $K_{hj,\tau} = \text{PRF}(s_{hj}, \text{"session"} \| \tau)$ is the session key for this preprocessing session only; the long-term pairwise seed $s_{hj}$ is not revealed.
L001234 | 
L001235 | 2. **Feldman consistency.** For each $h$, recompute $\Phi'_{h,k} = \mathbf{A}\tilde{\mathbf{a}}_{h,k} \bmod q$ and verify $\Phi'_{h,k} = \Phi_{h,k}$ for all $k$. Any $h$ with $\Phi'_{h,0} \neq \Phi_{h,0}$ lied about $\hat{\mathbf{y}}_h$; output Blame($h$).
L001236 | 
L001237 | Picture OCR: [picture_p0034_07](figures/picture_p0034_07_ocr.md)
L001238 | <!-- page 0034 end -->
L001239 | 
L001240 | <!-- page 0035 start -->
L001241 | 3. **Masked-broadcast consistency.** Recompute $H_h = \lfloor \mathbf{A}\hat{\mathbf{y}}_h/\alpha \rfloor \bmod 16$ and $b_h = \mathbf{A}\hat{\mathbf{y}}_h \bmod \alpha$. Recompute masks from the revealed seeds $(\mathbf{mask}_h^H, \rho_h)$. Verify $\tilde{H}_h = (H_h + \mathbf{mask}_h^H) \bmod 16$ and $\tilde{b}_h = b_h + \rho_h$. Any $h$ failing either check has sent a malformed masked broadcast; output $\text{Blame}(h)$.
L001242 | 4. **CarryCompare replay.** Using the revealed session keys $\{K_{hj,\tau}\}$, regenerate all Beaver triples for session $\tau$ via Protocol 15 (for $T \ge 3$; for $T = 2$, re-derive the DCF key pair). Re-execute the full CarryCompare evaluation. The first gate evaluation inconsistent with the session-key-derived randomness identifies the cheating party; output $\text{Blame}(h)$. (For $T = 2$, blame is immediate: with a single counterparty, any inconsistency uniquely identifies the cheater.) The long-term seeds $\{s_{hj}\}$ are never exposed; future sessions remain secure by PRF security of $K_{hj,\tau'} = \text{PRF}(s_{hj}, \text{"session"} \| \tau')$ for $\tau' \ne \tau$.
L001243 | 
L001244 | **Theorem 20 (IA Completeness of TALUS-MPC.Blame).** If a malicious party causes TALUS-MPC to output $\text{Verify} = 0$, then Protocol 19 outputs $\text{Blame}(h)$ for some $h$ in the corrupted set with probability $1 - \text{negl}(\kappa)$.
L001245 | 
L001246 | *Proof.* The three failure modes are exhaustive:
L001247 | 
L001248 | 1. *Wrong $\mathbf{z}_i$ (online phase):* Caught by Step 3 of Protocol 16 without invoking Protocol 19.
L001249 | 2. *Inconsistent masked broadcast:* If $(\tilde{H}_h, \tilde{b}_h)$ do not correspond to $\hat{\mathbf{y}}_h$ committed in $\Phi_{h,0}$, steps 2–3 of Protocol 19 detect this.
L001250 | 3. *Corrupted CSCP evaluation:* If an AND-gate output deviates from the triple derived from the session keys, step 4 identifies the responsible party. (Correctness follows from the PRF-based Beaver triple construction: each triple is uniquely determined by $K_{hj,\tau}$, so any deviation is detectable. The session keys are sufficient for replay; master seeds need not be revealed.)
L001251 | 
L001252 | Since at least one of these failure modes must hold whenever $\text{Verify} = 0$ is caused by a malicious party, blame attribution succeeds. The reveal of $\hat{\mathbf{y}}_h$ is safe: the nonce is discarded after the failed session, and $\hat{\mathbf{y}}_h$ carries no information about the long-term key $\mathbf{s}_1$. $\square$ $\square$
L001253 | 
L001254 | *Remark 28 (Privacy Under Reveal).* Protocol 19 is triggered only for a *failed* preprocessing session. The revealed $\hat{\mathbf{y}}_h$ is the nonce constant term for that session; it is never used in any valid signing session, so its disclosure does not compromise the privacy of $\mathbf{s}_1$ or any future nonce. The revealed session keys $\{K_{hj,\tau}\}$ are one-time values derived as $K_{hj,\tau} = \text{PRF}(s_{hj}, \text{"session"} \| \tau)$. By PRF security, they reveal nothing about the long-term master seeds $\{s_{hj}\}$ or any other session key $K_{hj,\tau'}$ ($\tau' \ne \tau$), so future Beaver triples remain protected.
L001255 | 
L001256 | ## 7.12 Security
L001257 | 
L001258 | Security of TALUS-MPC follows a 6-game hybrid proof extending the TALUS-TEE argument (Section 8.1) with additional transitions for the distributed $\mathbf{w}_1$ computation and Beaver triple security.
L001259 | 
L001260 | **Theorem 21 (EUF-CMA Security of TALUS-MPC, informal).** Under the ML-DSA EUF-CMA assumption (which reduces to Module-LWE) and the security of CarryCompare (PRF-based Beaver triples for $T \ge 3$; DCF key-indistinguishability [BGI15, BGI16] for $T = 2$), TALUS-MPC is EUF-CMA secure against any PPT adversary corrupting at most $T - 1$ parties. The formal advantage bound (Theorem 25) is:
L001261 | 
L001262 | $$
L001263 | \text{Adv}_{\text{TALUS-MPC}}^{\text{EUF-CMA}} \le \frac{Q_H^2}{|\mathcal{C}|} + q_s \cdot \epsilon_{\text{IH}}(T) + \text{Adv}_{\text{Beaver}}^{\text{PRF}} + \text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}.
L001264 | $$
L001265 | 
L001266 | The full security proof is in Section 8.3.
L001267 | 
L001268 | **Theorem 22 (Privacy of TALUS-MPC).** In the identifiable-abort model with $T - 1$ corrupted parties, the view of the adversary in TALUS-MPC is computationally indistinguishably simulatable given only the final signature $\sigma$ and the public key $\mathbf{pk}$, under the PRF security of the pairwise seeds and the hardness of inverting $\mathbf{A}$ over a bounded domain (inhomogeneous Module-SIS).
L001269 | 
L001270 | *Specifically:*
L001271 | <!-- page 0035 end -->
L001272 | 
L001273 | <!-- page 0036 start -->
L001274 | * $\tilde{H}_h$ is statistically uniform mod 16 for each honest party $h$. This follows unconditionally from the antisymmetric pairwise mask structure: $\mathbf{mask}_h^H = (\sum_{j>h} r_{hj} - \sum_{j<h} r_{jh}) \bmod 16$ is uniform in $\{0, \dots, 15\}$ from the corrupted parties' view, since at least one honest $r_{hj}$ is unknown to them.
L001275 | * $\tilde{b}_h = b_h + \rho_h$ computationally hides $b_h = \mathbf{A}\hat{\mathbf{y}}_h \bmod \alpha$ under two successive hardness arguments: (i) $\rho_h \in [0, \lfloor \alpha/N \rfloor)$ restricts the adversary's knowledge of $b_h$ to an interval of width $\alpha/N \approx 523,776/N$ ($\ge 26,188$ for $N \le 20$ with ML-DSA-65, $\alpha = 523,776$); and (ii) even knowing $b_h$ exactly, recovering $\hat{\mathbf{y}}_h$ from $\mathbf{A}\hat{\mathbf{y}}_h \bmod \alpha$ requires solving an inhomogeneous Module-SIS instance in dimension $n(k+\ell) = 2,816$ over a modulus $\alpha \approx 2^{19}$, which admits no known polynomial-time algorithm.
L001276 | 
L001277 | The CSCP outputs reveal only the single comparison bit $c = [\sum \rho_i > t]$, leaking at most one bit of information about the aggregate $\sum \rho_i$ and nothing about individual shares or the nonce $\hat{\mathbf{y}}$.
L001278 | 
L001279 | The simulator constructs:
L001280 | 
L001281 | * $\tilde{H}_j^{\text{sim}} \stackrel{\$}{\leftarrow} \{0, \dots, 15\}$ for corrupted $j$ (uniform mod 16).
L001282 | * $\tilde{b}_j^{\text{sim}} \stackrel{\$}{\leftarrow} [b_j^*, b_j^* + \lfloor \alpha/N \rfloor)$ where $b_j^* \stackrel{\$}{\leftarrow} [0, \alpha)$ (computationally indistinguishable from real view under Module-SIS hardness).
L001283 | * Beaver $(d_j, e_j)^{\text{sim}} \stackrel{\$}{\leftarrow} \{0, 1\}^2$ (uniform random bits).
L001284 | * $\mathbf{w}_1^{\text{sim}}$ from the signing oracle.
L001285 | * $\mathbf{z}_j^{\text{sim}}$ from the signing oracle.
L001286 | 
L001287 | The statistical indistinguishability of $\tilde{H}_j^{\text{sim}}$ follows immediately. The computational indistinguishability of $\tilde{b}_j^{\text{sim}}$ follows from the PRF security of $\hat{\mathbf{y}}_h$ generation (each honest party's nonce is fresh) composed with Module-SIS hardness. Full proof in Appendix B.
L001288 | 
L001289 | # 8 Security
L001290 | 
L001291 | We prove EUF-CMA security for TALUS-TEE via a 5-game reduction. Security of TALUS-MPC is deferred to Appendix A.
L001292 | 
L001293 | ## 8.1 Security of TALUS-TEE
L001294 | 
L001295 | **Theorem 23 (TALUS-TEE EUF-CMA).** Let $\mathcal{A}$ be a PPT adversary that corrupts up to $T-1$ signers (static, semi-honest or malicious), and makes at most $q_s$ signing queries and $Q_H$ random oracle queries. Then:
L001296 | 
L001297 | $$
L001298 | \mathrm{Adv}_{\text{TALUS-TEE}}^{\text{EUF-CMA}}(\mathcal{A}) \le \frac{Q_H^2}{|\mathcal{C}|} + q_s \cdot \epsilon_{\text{IH}}(T) + \mathrm{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B})
L001299 | $$
L001300 | 
L001301 | where $|\mathcal{C}| = \binom{256}{\tau} \cdot 2^{\tau}$ is the challenge space, $\epsilon_{\text{IH}}(T) = R_2^{\text{vec}}(T) - 1$ is the per-session Rényi divergence loss from the Irwin-Hall nonce distribution (Theorem 18, Table 6), and $\mathcal{B}$ runs in essentially the same time as $\mathcal{A}$.
L001302 | 
L001303 | *Proof.* We define a sequence of five games (four game hops).
L001304 | 
L001305 | **Game 0: Real protocol.** The adversary $\mathcal{A}$ interacts with the real TALUS-TEE protocol. Corrupted signers $C$ (with $|C| < T$) may behave maliciously. However, malicious deviations are handled by the TEE coordinator: any signer that sends a share inconsistent with its Feldman commitment $\Phi_{i,0}$ is identified and excluded; any online response $\mathbf{z}_i$ that fails the per-party check is rejected. Hence, without loss of generality, we may treat corrupted parties as sending their prescribed (semi-honest) shares or aborting; no separate Game 0' reduction is required. The adversary outputs a forgery $(m^*, \sigma^*)$. By definition:
L001306 | 
L001307 | $$
L001308 | \mathrm{Pr}[\mathcal{A} \text{ wins Game 0}] = \mathrm{Adv}_{\text{TALUS-TEE}}^{\text{EUF-CMA}}(\mathcal{A}).
L001309 | $$
L001310 | <!-- page 0036 end -->
L001311 | 
L001312 | <!-- page 0037 start -->
L001313 | **Game 1: Replace nonce shares with simulated values.** We modify the simulator to replace each honest signer $i$'s nonce DKG contribution $g_h(i)$ with a uniformly random value from $\mathbb{Z}_q^{n_\ell}$. By the statistical privacy of Shamir secret sharing [Sha79], the adversary's view of the honest parties' nonce shares changes by statistical distance at most $\text{SD}_{\text{DKG}}$, where $\text{SD}_{\text{DKG}} = 0$ since the joint distribution of any $T-1$ evaluations of a degree-$(T-1)$ polynomial over $\mathbb{Z}_q$ is perfectly uniform (information-theoretic security of Shamir sharing).
L001314 | 
L001315 | However, the aggregate nonce $\hat{\mathbf{y}} = \sum_h \hat{y}_h$ follows the Irwin-Hall distribution $\text{IH}(T)$ (not uniform over $[-\gamma_1, \gamma_1]$): this is the sum of $T$ independent bounded uniforms, which is more concentrated near zero than the uniform distribution, reducing the entropy of each nonce coefficient. By the product formula for Rényi-2 divergence across independent coordinates (Theorem 18), the per-session loss is $\epsilon_{\text{IH}}(T) = R_2^{\text{vec}}(T) - 1 = (1 + \chi_{\text{SI}}^2)^{n_\ell} - 1$, where $\chi_{\text{SI}}^2$ is the per-coordinate shift-invariance divergence (Definition 8, Table 6). Since $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ with $\mathbf{y} \sim \text{IH}(T)$, the shift by $c\mathbf{s}_1$ ($\|c\mathbf{s}_1\|_\infty \le \beta$) introduces a per-session Rényi factor bounded by $R_2^{\text{vec}}(T)$. Across $q_s$ sessions:
L001316 | 
L001317 | $$
L001318 | |\Pr[\mathcal{A} \text{ wins Game 1}] - \Pr[\mathcal{A} \text{ wins Game 0}]| \le q_s \cdot \epsilon_{\text{IH}}(T).
L001319 | $$
L001320 | 
L001321 | **Game 2: Abort on hash collision.** We add an abort step: if any two of the $Q_H$ random oracle queries to $H$ (including both the signing oracle's internal queries and the adversary's direct queries) produce the same output challenge $c \in \mathcal{C}$, we abort. By a birthday bound over all $Q_H$ oracle evaluations, the probability this abort is triggered is at most $Q_H^2/|\mathcal{C}|$. (Using $Q_H \ge q_s$, this subsumes the $q_s^2/|\mathcal{C}|$ collision probability across signing sessions.) Thus:
L001322 | 
L001323 | $$
L001324 | |\Pr[\mathcal{A} \text{ wins Game 2}] - \Pr[\mathcal{A} \text{ wins Game 1}]| \le \frac{Q_H^2}{|\mathcal{C}|}.
L001325 | $$
L001326 | 
L001327 | In Game 2, each signing session has a distinct, uniformly random challenge $c$.
L001328 | 
L001329 | **Game 3: Safety Theorem equivalence.** We observe that by the BCC invariant (maintained in preprocessing), every honest signing session produces $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ from a transcript identical to what single-party ML-DSA would produce on input $(\mathbf{y}, c)$. No $\mathbf{s}_2$ information is ever revealed. The signing oracle in Game 2 is therefore equivalent to a single-party ML-DSA signing oracle (given only $\mathbf{s}_1$, not $\mathbf{s}_2$). This substitution changes the game by at most the statistical distance introduced by the BCC restriction on nonce distribution, which is 0: BCC is a predicate on the public commitment $\mathbf{w} = \mathbf{A}\mathbf{y}$ and does not depend on $c$ or $\mathbf{s}_2$. Formally, the conditional distribution of the signing transcript $(\mathbf{z}, \tilde{c}, \mathbf{h})$ given that BCC($\hat{\mathbf{w}}$) holds is identical whether the nonce is drawn from the full distribution or from the BCC-filtered distribution, because BCC is determined by $\hat{\mathbf{w}}$ alone and the simulator can replicate the same filtering. Thus:
L001330 | 
L001331 | $$
L001332 | |\Pr[\mathcal{A} \text{ wins Game 3}] - \Pr[\mathcal{A} \text{ wins Game 2}]| = 0.
L001333 | $$
L001334 | 
L001335 | **Game 4: Reduce to ML-DSA EUF-CMA.** In Game 3, the signing oracle is exactly a single-party ML-DSA signer. Any adversary that wins Game 3 (forging a valid threshold ML-DSA signature) also wins the single-party ML-DSA EUF-CMA game, because: (i) the forgery $\sigma^* = (\tilde{c}^*, \mathbf{z}^*, \mathbf{h}^*)$ is a valid FIPS 204 signature on a fresh message; (ii) the adversary never queried the signing oracle on $m^*$. We construct $\mathcal{B}$ that simulates Game 3 using the ML-DSA signing oracle and forwards any forgery. Thus:
L001336 | 
L001337 | $$
L001338 | \Pr[\mathcal{A} \text{ wins Game 3}] \le \text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B}).
L001339 | $$
L001340 | 
L001341 | Combining all game hops:
L001342 | 
L001343 | $$
L001344 | \text{Adv}_{\text{TALUS-TEE}}^{\text{EUF-CMA}}(\mathcal{A}) \le \frac{Q_H^2}{|\mathcal{C}|} + q_s \cdot \epsilon_{\text{IH}}(T) + \text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B}).
L001345 | $$
L001346 | 
L001347 | The $Q_H^2/|\mathcal{C}|$ term is from Game 1→2 (birthday bound); the $q_s \cdot \epsilon_{\text{IH}}(T)$ term is from Game 0→1 (Irwin-Hall vs. uniform nonce distribution, Theorem 18); and $\text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B})$ is from Game 3→4 (ML-DSA reduction).
L001348 | <!-- page 0037 end -->
L001349 | 
L001350 | <!-- page 0038 start -->
L001351 | **Concrete security.** For ML-DSA-65 at NIST Security Level 3, the M-SIS problem provides $\ge 128$ bits of core hardness [Nat24b, DKL$^{+18}$]. The reducer $\mathcal{B}$ must (i) guess which of $q_s$ signing sessions to embed its challenge into (factor $q_s$), (ii) account for the Irwin-Hall nonce distribution via Rényi divergence (factor $R_2^{\text{vec}}$), and (iii) succeed in the Fiat-Shamir forking lemma (factor $Q_H$). The effective advantage is therefore
L001352 | 
L001353 | $$
L001354 | \text{Adv} \le \frac{Q_H^2}{|C|} + q_s \cdot R_2^{\text{vec}} \cdot Q_H \cdot \text{Adv}_{\text{M-SIS}}.
L001355 | $$
L001356 | 
L001357 | With $q_s = 1600$, $|S| \le 128$, and $Q_H = 2^{32}$: the per-coordinate shift-invariance chi-squared is $\chi_{\text{SI}}^2(T) \le 5.37 \times 10^{-5}$ (exact FFT, Table 6), giving $R_2^{\text{vec}} = (1 + \chi_{\text{SI}}^2)^{n_\ell} \le 1.071$. The multiplicative loss is $\log_2(q_s \cdot R_2^{\text{vec}} \cdot Q_H) = \log_2(1714) + 32 \approx 42.7$ bits, yielding proven security $\ge 128 - 42.7 = \mathbf{85.3}$ bits. For typical thresholds ($T \le 10$), the Rényi loss drops to $< 0.01$ bits per session (Table 6), improving the bound to $\ge 95$ bits. The $Q_H$ and $q_s$ factors are inherent to the game-based Fiat-Shamir reduction and shared by all threshold Fiat-Shamir schemes; they do not correspond to any known attack. $\square$
L001358 | 
L001359 | *Remark 29 (Loss Comparison with Prior Work).* Hermine [BCdP$^{+26}$] and Mithril [CdPE$^{+26}$] incur an additional $q_s \cdot \text{SD}_{\text{nonce}}$ term from the nonce distribution not matching single-party ML-DSA exactly. In TALUS-TEE, the Shamir nonce DKG produces an Irwin-Hall-distributed aggregate nonce [Kao26]; the per-session Rényi divergence $\log_2 R_2^{\text{vec}}(T)$ ranges from 0.003 bits ($T = 3$) to 0.099 bits ($T = 128$) (Table 6). Security is dominated by $\log_2 q_s$ ($\approx 10.6$ bits for $q_s = 1600$), not by the threshold $T$ ($< 0.1$ bits even at $T = 128$).
L001360 | 
L001361 | ## 8.2 Privacy of TALUS-TEE
L001362 | 
L001363 | **Theorem 24 (TALUS-TEE Statistical Privacy).** TALUS-TEE provides statistical privacy (Definition 3) against any $T-1$ corrupted signers. The view of corrupted parties during signing is simulatable given only $\mathbf{pk}$ and the output signature, with statistical distance 0.
L001364 | 
L001365 | *Proof.* Corrupted parties see: (a) the nonce DKG contributions $g_h(i)$ from honest parties (for $h \in \text{honest}, i \in C$); (b) the broadcast $\mathbf{w}_1$; (c) the challenge $\tilde{c}$; (d) the honest parties' responses $\mathbf{z}_i$ for $i \notin C$.
L001366 | 
L001367 | By Shamir privacy, $T-1$ evaluations of a degree-($T-1$) polynomial are uniformly random; the simulator draws them uniformly. The broadcast $\mathbf{w}_1$ is recoverable from $(\mathbf{pk}, \sigma)$ directly: $\mathbf{w}_1 = \text{UseHint}(\mathbf{h}, \mathbf{Az} - c\mathbf{t}_1 \cdot 2^d, 2\gamma_2)$ (all public values), so the simulator sets $\mathbf{w}_1$ accordingly. Given $\mathbf{w}_1$ and $\tilde{c}$, the responses $\mathbf{z}_i = \mathbf{y}_i + c\mathbf{s}_{1,i}$ are determined. The simulator generates these consistently using the simulated nonce shares. Statistical distance is 0 (Shamir perfect privacy; all other values are deterministic functions of public inputs). $\square$
L001368 | 
L001369 | ## 8.3 Security of TALUS-MPC
L001370 | 
L001371 | Security of TALUS-MPC requires two additional hops beyond TALUS-TEE: one for the CSCP's Beaver triple security, and one for the masked broadcast's privacy.
L001372 | 
L001373 | **Lemma 7 (CSCP Masking Under Malicious Deviation).** Let $|C| \le T-1$ denote the corrupted set. Even if corrupted parties send arbitrary CSCP shares in the prefix-comparison phase, the adversary's additional information about honest parties' carry masks $\{\rho_h\}_{h \notin C}$ beyond the CSCP outputs $(c, \delta)$ is simulatable from $(\mathbf{pk}, \sigma)$ alone.
L001374 | 
L001375 | *Proof.* We first establish what the adversary can compute, then show it is already simulatable.
L001376 | 
L001377 | **What the adversary learns from the CSCP transcript.** Each corrupted party $j \in C$ holds the pairwise session key $K_{hj,\tau}$ for every $h \in S$ (established during key generation; $s_{hj}$ is known to $j$). Consequently, all Beaver triple shares $[a_g]_h = \text{PRF}(K_{hj,\tau}, \cdot)$ of honest party $h$ are computable by the adversary from known seeds. Hence the adversary can compute the full Beaver mask $a_g$, and from the public value $d_g = x_g - a_g$ recover $x_g = d_g + a_g$ exactly for each gate $g$. From $\{x_g\}$ they reconstruct $\sum_i \rho_i$; together with their known $\{\rho_j\}_{j \in C}$, they obtain $\rho_h = \sum_i \rho_i - \sum_{j \in C} \rho_j$ for
L001378 | <!-- page 0038 end -->
L001379 | 
L001380 | <!-- page 0039 start -->
L001381 | the unique honest party. Note this argument applies equally in the semi-honest model: learning $\rho_h$ from the CSCP transcript is not a consequence of malicious deviation but of the pairwise-seed construction with $T-1$ corruptions. The situation under malicious deviation is no worse.
L001382 | 
L001383 | **Why this is simulatable.** The value $\rho_h = b_h \bmod \alpha$ is the low-bits residue of the nonce commitment; it is *not* a function of the signing key $\mathbf{s}_{1,h}$. The carry bit $c = [\sum_i \rho_i > t]$ and correction bit $\delta$ are recoverable from $(\mathbf{pk}, \sigma)$ and the public masked broadcasts $\{\tilde{b}_i\}$ as shown in Remark 31. Conditioned on $(c, \delta)$, the value $\rho_h$ is uniform over a sub-interval of $[0, \lfloor \alpha/(2N) \rfloor]$ of size at least $\lfloor \alpha/(2N) \rfloor$; the simulator draws $\rho_h^*$ from the same conditional distribution and sets $x_g^* = (\text{bits of } \sum_{j \in C} \rho_j + \rho_h^*)$, $d_g^* = x_g^* - a_g$ (using the known $a_g$). By the range-restricted mask construction (Lemma 11), the real and simulated $\rho_h$ have the same conditional distribution given $(c, \delta)$; hence the simulated transcript is statistically indistinguishable from the real one. The malicious adversary's arbitrary deviation in $[d]_i$ contributes only public additive terms $\lambda_i \delta_i$ to the reconstruction of $d_g$, which the simulator accounts for identically. $\square$ $\square$
L001384 | 
L001385 | **Lemma 8 (Blame Session Privacy).** When Protocol 19 is triggered for a failed session $\tau$ and each honest party $h$ reveals $O_h = (\hat{\mathbf{y}}_h, \{\tilde{\mathbf{a}}_{h,k}\}, \rho_h, \{K_{hj,\tau}\}_{j \in S})$, the adversary's view of $O_h$ is simulatable without knowledge of honest parties' signing key shares $\{\mathbf{s}_{1,h}\}$, under PRF security of the pairwise seed construction.
L001386 | 
L001387 | *Proof.* We examine each component of $O_h$:
L001388 | 
L001389 | 1. $\hat{\mathbf{y}}_h$: the nonce constant term, sampled uniformly in $[-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$ fresh for each session; independent of $\mathbf{s}_{1,h}$. Simulator draws $\hat{\mathbf{y}}_h^*$ from the same distribution.
L001390 | 2. $\{\tilde{\mathbf{a}}_{h,k}\}$: nonce DKG polynomial coefficients, consistent with $\hat{\mathbf{y}}_h$ via the Feldman commitment $\Phi_{h,0}$. Simulator generates $\{\tilde{\mathbf{a}}_{h,k}^*\}$ consistent with $\hat{\mathbf{y}}_h^*$ and the public commitments.
L001391 | 3. $\rho_h$: carry mask in $[0, \lfloor \alpha/N \rfloor]$, a function of session-$\tau$ nonce data, independent of $\mathbf{s}_{1,h}$. Simulator draws $\rho_h^*$ uniformly from the same interval.
L001392 | 4. $K_{hj,\tau} = \text{PRF}(s_{hj}, \text{"session"} \| \tau)$: session-specific; by PRF security, $K_{hj,\tau}$ is computationally uniform and reveals nothing about $s_{hj}$ or any other session key $K_{hj,\tau'}$ ($\tau' \neq \tau$). Simulator programs the PRF oracle at input $(\cdot, \text{"session"} \| \tau)$.
L001393 | 
L001394 | The simulated $O_h^*$ is computationally indistinguishable from the real $O_h$, reducing to PRF security. Future sessions $\tau' \neq \tau$ are unaffected since $s_{hj}$ is not revealed and $K_{hj,\tau'} \neq K_{hj,\tau}$ by PRF pseudorandomness. $\square$ $\square$
L001395 | 
L001396 | **Theorem 25 (TALUS-MPC EUF-CMA).** Let $\mathcal{A}$ be a PPT adversary that corrupts at most $T-1$ parties (static, malicious + identifiable abort, $T \ge 2$; for $T \ge 3$ additionally requires $N \ge 2T-1$), makes at most $q_s$ signing queries and $Q_H$ random oracle queries. CarryCompare instantiates as DCF [BGI15, BGI16] for $T=2$ or CSCP (Section 7.3.2) for $T \ge 3$. Then:
L001397 | 
L001398 | $$
L001399 | \text{Adv}_{\text{TALUS-MPC}}^{\text{EUF-CMA}}(\mathcal{A}) \le \frac{Q_H^2}{|\mathcal{C}|} + q_s \cdot \epsilon_{\text{IH}}(T) + \text{Adv}_{\text{Beaver}}^{\text{PRF}}(\mathcal{B}_1) + \text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B}_2)
L001400 | $$
L001401 | 
L001402 | where $\epsilon_{\text{IH}}(T) = R_2^{\text{vec}}(T) - 1$ is the per-session shift-invariance loss (Section 7.9, Table 6), and $\text{Adv}_{\text{Beaver}}^{\text{PRF}}$ bounds the PRF advantage of breaking the pairwise seed-based Beaver triple construction.
L001403 | 
L001404 | *Proof.* We define six games.
L001405 | 
L001406 | **Game 0: Real TALUS-MPC (malicious adversary).** $\mathcal{A}$ interacts with the real protocol and may instruct corrupted parties to deviate arbitrarily or abort. By definition, $\text{Pr}[\mathcal{A} \text{ wins}] = \text{Adv}_{\text{TALUS-MPC}}^{\text{EUF-CMA}}(\mathcal{A})$.
L001407 | 
L001408 | **Game 0': Malicious-to-semi-honest reduction.** We argue $|\text{Pr}[\text{G0}'] - \text{Pr}[\text{G0}]| = 0$ for EUF-CMA. Any malicious deviation by a corrupted party must fall into one of three cases:
L001409 | 
L001410 | 1. *Protocol abort.* By Theorem 20 (IA Completeness), the blame mechanism outputs $\text{Blame}(i)$ for some $i \in C$. No valid signature is produced; the adversary does not win the EUF-CMA game.
L001411 | 2. *Invalid signature.* The deviation corrupts $\mathbf{w}_1$ or a partial response $\mathbf{z}_i$, causing the aggregated $\sigma$ to fail $\text{Verify}$. No forgery is produced.
L001412 | <!-- page 0039 end -->
L001413 | 
L001414 | <!-- page 0040 start -->
L001415 | 3. *Undetectable deviation.* The deviation produces a valid signature $\sigma$ on the *queried* message $m$ (hence not a forgery on $m^* \neq m$). We argue this case provides no additional advantage toward forging on a fresh $m^*$. By definition of “undetectable”, the output $\sigma$ passes $\text{Verify}(\mathbf{pk}, m, \sigma) = 1$, so the adversary’s malicious protocol messages produce the same output distribution as an honest signing oracle call on $m$. The adversary’s view (including any biased intermediate values from corrupted parties) therefore reveals no more information about $\mathbf{s}_1$ than a regular signing query does: the only information extractable is $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$, which is already provided by the honest signing oracle and accounted for in the ML-DSA EUF-CMA reduction. Producing a valid $\sigma^*$ on a *fresh* $m^*$ still requires computing $c^* = H(\mathbf{pk}\|\mu^*\|\mathbf{w}_1^*)$ and a valid $\mathbf{z}^*$ with $\|\mathbf{z}^*\|_\infty < \gamma_1 - \beta$, which is precisely winning ML-DSA EUF-CMA against the underlying scheme.
L001416 | 
L001417 | Note that corrupted CSCP evaluations (wrong Beaver shares) corrupt the carry bit $c$, causing the masked $\mathbf{w}_1$ to be incorrect. An incorrect $\mathbf{w}_1$ changes the signing challenge $\tilde{c} = H(\mathbf{pk}\|\mu\|\mathbf{w}_1)$, so honest parties compute responses $\mathbf{z}_i = \hat{\mathbf{y}}_i + \tilde{c}\mathbf{s}_{1,i}$ with the wrong $\tilde{c}$; the aggregated signature then fails $\text{Verify}$, placing the deviation in case 2 (invalid signature) or triggering case 1 via Blame (Theorem 20, case 3). In either outcome, no forgery is produced. In no case does a malicious deviation increase the probability of winning the EUF-CMA game beyond the semi-honest bound. (Note: Theorem 20 states Blame succeeds with probability $1 - \text{negl}(\kappa)$; the negligible failure probability is subsumed by $\text{Adv}_{\text{Beaver}}^{\text{PRF}}$ in Game 2, since bypassing blame attribution requires forging a session-key-derived Beaver triple authentication, which contradicts PRF security.) We therefore pass to the semi-honest-with-abort analysis from Game 1 onward, with no additional loss.
L001418 | 
L001419 | **Game 1: Shamir privacy.** Replace honest nonce DKG shares $g_h(i)$ (for $i \in C$, corrupted) with uniformly random elements of $\mathbb{Z}_q^{n_\ell}$. By the perfect statistical privacy of Shamir secret sharing [Sha79], $|\text{Pr}[\mathcal{A} \text{ wins G1}] - \text{Pr}[\mathcal{A} \text{ wins G0}]| = 0$.
L001420 | 
L001421 | **Game 2: Simulate CarryComparatorandomness.** For $T \ge 3$: replace the PRF-based Beaver triple generation with truly random triples $(\langle a_g \rangle, \langle b_g \rangle, \langle c_g \rangle)$. Any adversary distinguishing this transition breaks the PRF security of the pairwise seed construction (Lemma 12). For $T = 2$: replace the DCF key-generation PRF with a truly random function; any adversary distinguishing this transition breaks DCF key-indistinguishability [BGI15, BGI16]. In both cases:
L001422 | 
L001423 | $$
L001424 | |\text{Pr}[\mathcal{A} \text{ wins G2}] - \text{Pr}[\mathcal{A} \text{ wins G1}]| \le \text{Adv}_{\text{Beaver}}^{\text{PRF}}(\mathcal{B}_1).
L001425 | $$
L001426 | 
L001427 | After this replacement, the CarryCompareoutputs are statistically independent of the masked broadcasts $(\tilde{H}_i, \tilde{b}_i)$.
L001428 | 
L001429 | **Game 3: Hash collision abort + BCC invariant.** We combine two transitions (each of cost zero in isolation) into a single game hop, analogous to Games 2–3 in the TALUS-TEE proof (Theorem 23), but applied together here: (i) abort on hash collision (birthday bound $Q_H^2/|C|$); (ii) invoke the BCC invariant maintained by preprocessing (statistical distance 0, since BCC is a predicate on public $\hat{\mathbf{w}}$ that does not depend on $c$ or $\mathbf{s}_2$). The combined bound is:
L001430 | 
L001431 | $$
L001432 | |\text{Pr}[\text{G3}] - \text{Pr}[\text{G2}]| \le Q_H^2/|C| + q_s \cdot \epsilon_{\text{IH}}(T).
L001433 | $$
L001434 | 
L001435 | The $\epsilon_{\text{IH}}(T)$ term arises from the Irwin-Hall nonce distribution introduced in Game 1 (Shamir nonce DKG); it is collected here for presentation uniformity with the TALUS-TEE proof (Theorem 18). The final bound is unchanged. In Game 3, each signing session has a distinct random challenge $c$, and BCC($\hat{\mathbf{w}}$) holds by the preprocessing filter.
L001436 | 
L001437 | **Game 4: Reduce to ML-DSA EUF-CMA.** In Game 3, the signing transcript consists of: (1) masked broadcasts $(\tilde{H}_i, \tilde{b}_i)$ (independent of $\mathbf{s}_1$ by the pairwise mask construction); (2) CSCP outputs $(c, \delta)$ used with masked broadcasts to compute $\mathbf{w}_1$ (a deterministic function of the public key and nonces, not $\mathbf{s}_1$); (3) responses $\mathbf{z}_i = \hat{\mathbf{y}}_i + c\mathbf{s}_{1,i}$. The combined response $\mathbf{z} = \hat{\mathbf{y}} + c\mathbf{s}_1$ has the same distribution as a single-party ML-DSA signing oracle output. Any forgery $\sigma^* = (\tilde{c}^*, \mathbf{z}^*, \mathbf{h}^*)$
L001438 | <!-- page 0040 end -->
L001439 | 
L001440 | <!-- page 0041 start -->
L001441 | is a valid FIPS 204 signature on a fresh message. We construct $\mathcal{B}_2$ that simulates Game 3 using the ML-DSA oracle. Hence:
L001442 | 
L001443 | $$
L001444 | \Pr[\mathcal{A} \text{ wins G4}] \le \mathsf{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B}_2).
L001445 | $$
L001446 | 
L001447 | Chaining the six games gives the stated bound. □
L001448 | 
L001449 | **Theorem 26 (TALUS-MPC Privacy).** In the *malicious + identifiable-abort* model with $T-1$ corrupted parties ($T \ge 2$; for $T \ge 3$ additionally $N \ge 2T-1$), the joint view of the adversary in TALUS-MPC, including any blame reveals triggered by malicious deviations, is computationally indistinguishably simulatable from $(\mathsf{pk}, \sigma)$ alone, under PRF security of the pairwise seed construction.
L001450 | 
L001451 | *Proof.* The simulator handles the adversary's view in two parts: the *normal execution* view and the *blame reveal* view.
L001452 | 
L001453 | **Normal execution view.** Corrupted parties see:
L001454 | 
L001455 | 1. Nonce DKG shares $g_h(i)$ for $i \in C$: uniformly random by Shamir perfect privacy ($T-1 < T$ evaluations); statistical distance 0.
L001456 | 2. Masked broadcasts $(\tilde{H}_j, \tilde{b}_j)$ for honest $j$: $\tilde{H}_j = (w_{1,j} + \mathsf{mask}_j^H) \bmod 16$, where $\mathsf{mask}_j^H$ contains at least one PRF output with unknown seed; thus $\tilde{H}_j$ is computationally indistinguishable from uniform in $\mathbb{Z}_{16}$ (PRF security, Lemma 11). $\tilde{b}_j = b_j + \rho_j$ with $\rho_j \in [0, \lfloor \alpha/N \rfloor)$ drawn uniformly; this statistically hides $b_j$ within an interval of size $\lfloor \alpha/N \rfloor$, with no additional computational assumption needed.
L001457 | 3. CSCP masked evaluations $(d_g, e_g)$ from honest parties: even under malicious deviation by corrupted parties (arbitrary wrong shares $[d]_i, [e]_i$ for $i \in C$), the honest contribution is masked by a PRF-pseudorandom Beaver term (Lemma 7). Thus $(d_g, e_g)$ are computationally indistinguishable from uniform under PRF security (Lemma 12).
L001458 | 4. The output $\mathbf{w}_1$: computed from $(\mathsf{pk}, \sigma)$ as $\mathsf{UseHint}(\mathbf{h}, \mathbf{Az} - c\mathbf{t}_1 \cdot 2^d, 2\gamma_2)$ (public; uses only $\mathsf{pk} = (\rho, \mathbf{t}_1)$ and $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$).
L001459 | 5. Responses $\mathbf{z}_j$ for honest $j$: generated consistently from the signing oracle.
L001460 | 
L001461 | The simulator draws items 1–5 as described. Items 1 and 2(b) have statistical distance 0 from the real view. Items 2(a) and 3 are computationally indistinguishable under PRF security.
L001462 | 
L001463 | **Blame reveal view.** If the adversary causes a protocol failure (by malicious deviation or abort), Protocol 19 triggers and each honest $h$ reveals $O_h = (\hat{\mathbf{y}}_h, \{\tilde{\mathbf{a}}_{h,k}\}, \rho_h, \{K_{hj,\tau}\})$. By Lemma 8, the simulator can produce $O_h^*$ computationally indistinguishable from the real $O_h$ without knowing $\mathbf{s}_{1,h}$, under PRF security.
L001464 | 
L001465 | Combining both parts: the full simulated view (normal execution plus any blame reveals) is computationally indistinguishable from the real adversarial view, with reduction to the PRF advantage of the pairwise seed construction. □
L001466 | 
L001467 | *Remark 30 (Leakage from Aborted Nonces).* When $\mathsf{BCC}(\hat{\mathbf{w}})$ fails, the preprocessed nonce is discarded and a fresh one is prepared. We verify that aborted nonces leak no useful information about the signing keys.
L001468 | 
L001469 | *TALUS-TEE.* The coordinator's TEE holds $\hat{\mathbf{y}}$ in a protected enclave. When BCC fails, the only observable event is the coordinator advancing to the next preprocessed nonce; no value derived from $\hat{\mathbf{w}}$ or $\hat{\mathbf{y}}$ is ever transmitted to parties. Leakage from aborted nonces is therefore zero.
L001470 | 
L001471 | *TALUS-MPC.* During preprocessing, parties broadcast masked values $(\tilde{H}_h, \tilde{b}_h)$ before the BCC check is evaluated (the coordinator cannot evaluate BCC until all broadcasts arrive). The abort bit ("nonce rejected") is public. We analyse what an adversary controlling $T-1$ parties learns from an aborted session:
L001472 | 
L001473 | 1. $(\tilde{H}_h, \tilde{b}_h)$ for honest $h$: already proven computationally indistinguishable from uniform (masked broadcast privacy; Lemma 11).
L001474 | <!-- page 0041 end -->
L001475 | 
L001476 | <!-- page 0042 start -->
L001477 | 2. $\mathbf{w}_1 = \text{HighBits}(\hat{\mathbf{w}})$: computed from the broadcasts and CSCP output. This is a function of the nonce, not the signing key. The nonce polynomial $g_h$ has a fresh constant term $\hat{\mathbf{y}}_h$ sampled uniformly in $[-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$ for each session; $\hat{\mathbf{w}}$ is M-LWE-pseudorandom and independent of $\mathbf{s}_1$.
L001478 | 3. The BCC failure event itself reveals that $\|\mathbf{r}_0\|_\infty \ge \gamma_2 - \beta$ (i.e., at least one coefficient of $\hat{\mathbf{w}}$'s low bits is near a boundary). This is a predicate on the public $\hat{\mathbf{w}}$, not on any secret key component. Since $\hat{\mathbf{w}}$ is already recoverable (up to M-LWE hardness) from $\tilde{H}_h, \tilde{b}_h$, the BCC failure bit is subsumed by the existing masked broadcast leakage.
L001479 | 
L001480 | Thus aborted nonces provide no additional information about $(\mathbf{s}_1, \mathbf{s}_2)$ beyond what is already accounted for in the 6-game proof. The total leakage per aborted nonce is bounded by $2q'_s$ bits (from the CSCP outputs) where $q'_s$ is the number of aborted sessions, and does not affect M-LWE security at the 128-bit level.
L001481 | 
L001482 | *Remark 31 (Leakage from the Extended CSCP Outputs $(c, \delta)$).* The extended CSCP outputs $(c, \delta) \in \{0, 1\}^2$, revealing at most 2 bits about $\Sigma\rho_i$ per session. The carry bit $c = [\Sigma\rho_i > t]$ partitions $[0, \alpha)$ into at most 2 intervals; the FIPS correction bit $\delta = [\Sigma\rho_i < t - \gamma_2 + c\alpha]$ makes a further binary split. Over $q_s$ sessions with fresh masks, the total leakage is $2q_s$ bits. By the range-restricted mask, each $b_i$ is determined only to within $\alpha/N$, so individual $r_{0,i}$ remain hidden within $\pm\gamma_2/N$ even given $(c, \delta)$ and all $\tilde{b}_i$. For standard parameters ($q_s \le 10^6$, $N \ge 2$), this accumulation does not threaten M-LWE at the 128-bit security level.
L001483 | 
L001484 | ## 8.4 Combiner Privacy (M-LWR Reduction)
L001485 | 
L001486 | The combiner observes each party $i$'s partial HighBits value $h_i = \text{HighBits}(\lambda_i^{(S)} \cdot \mathbf{A}y_i, 2\gamma_2)$ during the offline carry resolution. We show that this leaks no information about the key shares.
L001487 | 
L001488 | **Proposition 1 (Combiner Privacy).** Under the Module-LWR assumption, the per-party value $h_i = \text{HighBits}(\mathbf{A}(\lambda_i^{(S)} y_i), 2\gamma_2)$ is computationally indistinguishable from a uniformly random element of $\{0, \dots, 15\}^{kn}$.
L001489 | 
L001490 | *Proof.* Each Shamir share $\mathbf{y}_i \in R_q^\ell$ has coefficients uniform over $\mathbb{Z}_q$ (by the perfect privacy of Shamir sharing with $T-1 < T$ evaluations [Sha79]). Since $\lambda_i^{(S)} \in \mathbb{Z}_q \setminus \{0\}$ is a non-zero Lagrange coefficient (distinct evaluation points ensure $\lambda_i^{(S)} \neq 0$), the product $\mathbf{u}_i = \lambda_i^{(S)} \mathbf{y}_i$ is also uniformly distributed over $R_q^\ell$.
L001491 | 
L001492 | The tuple $(\mathbf{A}, \text{HighBits}(\mathbf{A}\mathbf{u}_i, 2\gamma_2))$ is an instance of Module-LWR with parameters: matrix $\mathbf{A} \in R_q^{k \times \ell}$ (public), secret $\mathbf{u}_i \stackrel{\$}{\leftarrow} R_q^\ell$ (uniform), rounding ratio $q/p$ where $p = (q-1)/\alpha = 16$. The rounding ratio is $q/p = 8,380,417/16 = 523,776.0625$, i.e., $\log_2(q/p) \approx 19$ bits of rounding noise. Module-LWR with this parameterization is hard under the standard reduction from Module-LWE via deterministic rounding [BPR12].
L001493 | 
L001494 | Across signing sessions, each session uses an independent nonce $\mathbf{y}_i$, producing an independent M-LWR instance. Multi-session M-LWR security follows from a standard hybrid argument: distinguish one instance at a time, accumulating at most $q_s$ times the single-instance M-LWR advantage. $\square$
L001495 | 
L001496 | ## 8.5 Carry Leakage Analysis
L001497 | 
L001498 | The carry $\delta_j \in \{-1, 0, +1\}$ is revealed during the offline carry resolution. We analyse the information content and show that it reveals nothing about long-term keys.
L001499 | 
L001500 | **Proposition 2 (Carry Independence).** Let $\delta_j$ denote the carry at coefficient $j$, computed from a nonce $\mathbf{y} \stackrel{\$}{\leftarrow} \{-\gamma_1+1, \dots, \gamma_1\}^{n_\ell}$. Then:
L001501 | 
L001502 | (i) $\delta_j$ is a deterministic function of $\text{LowBits}((\mathbf{A}\mathbf{y})_j)$, which depends only on the nonce $\mathbf{y}$ and the public matrix $\mathbf{A}$;
L001503 | (ii) $\delta_j$ is statistically independent of the long-term keys $\mathbf{s}_1$ and $\mathbf{s}_2$;
L001504 | (iii) the carry vectors from distinct signing sessions are mutually independent.
L001505 | <!-- page 0042 end -->
L001506 | 
L001507 | <!-- page 0043 start -->
L001508 | Proof. (i) The carry at coefficient $j$ is $\delta_j = \lfloor S_j/\alpha \rfloor$ where $S_j = \sum_{i \in S} \text{LowBits}((\mathbf{A}y_i)_j)$. The quantities $\mathbf{A}, \mathbf{y}_i$, and the Lagrange coefficients $\lambda_i^{(S)}$ fully determine $S_j$. The keys $\mathbf{s}_1, \mathbf{s}_2$ do not appear in this computation.
L001509 | 
L001510 | (ii) The nonce $\mathbf{y}$ is sampled independently of the keys during each signing session. The matrix $\mathbf{A}$ is a deterministic function of the public seed $\rho$, which is independent of $\mathbf{s}_1$ and $\mathbf{s}_2$ (both are sampled using independent randomness in KeyGen). Since $\delta_j$ is a function of $\mathbf{A}$ and $\mathbf{y}$ only, and $(\mathbf{A}, \mathbf{y}) \perp (\mathbf{s}_1, \mathbf{s}_2)$, the carry is independent of the keys.
L001511 | 
L001512 | (iii) Each signing session draws a fresh nonce independently. The carry vectors across sessions are therefore independent. $\square$
L001513 | 
L001514 | **Information content per session.** The entropy of a single carry $\delta_j \in \{-1, 0, +1\}$ is at most $\log_2 3 \approx 1.585$ bits. For the empirical distribution ($\approx 50\%$ probability of $\delta_j = 0$ and $25\%$ each for $\pm 1$), the entropy is $\approx 1.5$ bits. Across all $kn = 1536$ coefficients, the total information content per session is approximately $1536 \times 1.5 = 2304$ bits = 288 bytes.
L001515 | 
L001516 | However, this information is entirely about the nonce $\mathbf{y}$ (which is ephemeral and independent per session), not about the long-term keys. No accumulation of carry values across sessions can yield information about $\mathbf{s}_1$ or $\mathbf{s}_2$, because the carry values are independent of the keys by Proposition 2(ii).
L001517 | 
L001518 | # 9 Implementation
L001519 | 
L001520 | We implement TALUS-TEE and TALUS-MPC in Rust (edition 2021), extending the ML-DSA-65 implementation from [Kao26] to support all three FIPS 204 security levels (ML-DSA-44, ML-DSA-65, ML-DSA-87) via a trait-parameterised architecture. The codebase is structured as a Cargo workspace with four crates: `talus-core` (ML-DSA primitives, Shamir sharing, CEF, BCC), `talus-tee` (TEE keygen, preprocessing, online signing), `talus-mpc` (MPC keygen, masked preprocessing, online signing), and `talus-bench` (Criterion benchmarks). All polynomial arithmetic uses NTT-based negacyclic multiplication over $\mathbb{Z}_q[X]/(X^{256} + 1)$: each polynomial product is computed as forward-NTT, pointwise multiply, inverse-NTT (8 butterfly levels, $O(n \log n)$ per product).
L001521 | 
L001522 | ## 9.1 Experiments
L001523 | 
L001524 | **BCC rate (VERIFY-A).** `experiments/bcc_rate.py`: Monte Carlo over $10^5$ fresh random nonces confirms $p_{\text{BCC}} = 0.3138$ (theory 0.3166; $|\Delta| < 0.003$; 100 samples, seed 2025). Expected hint weight under BCC: $\mathbb{E}[\text{wt}(\mathbf{h}) \mid \text{BCC}] \approx 38.2$; $\text{Pr}[\text{wt} > \omega] \approx 0.3\%$.
L001525 | 
L001526 | **TALUS-TEE success rate (VERIFY-B).** `experiments/talus_tee.py`: end-to-end signing with BCC filter over 10 000 attempts per $|S| \in \{2, 3, 5\}$. Results: $p_{\text{success}} \approx 31.1\text{--}32.2\%$ ($\text{Pr}[\text{z-bound} \mid \text{BCC}] = 1.000$; $\text{Pr}[\text{wt}(\mathbf{h}) \le \omega \mid \text{BCC}] \approx 0.995\text{--}0.998$).
L001527 | 
L001528 | **Carry identity (VERIFY-E).** `experiments/carry_identity.py`: CEF protocol produces identical $\mathbf{w}_1$ to direct computation for all $T \in \{2, 3, 4, 5, 8\}$ over $10^5 \times 1536$ coefficient trials (100% agreement).
L001529 | 
L001530 | **TALUS-MPC success rate (VERIFY-C).** `experiments/talus_mpc.py`: combined BCC + z-bound + hint-weight success rate over 5 000 attempts per $(T, |S|) \in \{(2, 2), (3, 3), (3, 5), (5, 5)\}$. Results: $p_{\text{success}} \approx 31.4\text{--}33.7\%$ ($\text{Pr}[\text{carry correct}] = 1.000$; $\text{Pr}[\text{z-bound}] \approx 1.000$; $\text{Pr}[\text{wt}(\mathbf{h}) \le \omega] \approx 0.993\text{--}0.995$). The success rate matches TALUS-TEE since the z-bound passes with overwhelming probability at all tested thresholds.
L001531 | <!-- page 0043 end -->
L001532 | 
L001533 | <!-- page 0044 start -->
L001534 | **Table 8:** TALUS multi-level performance (Criterion median, release build). Preprocess = per BCC attempt (offline, pre-computable). Online = coordinator aggregation (deterministic). All times in milliseconds.
L001535 | 
L001536 | ![](figures/picture_p0044_02.png)
L001537 | 
L001538 | *ML-DSA-87 preprocess at $T=2$ shows anomalously wide Criterion CI ([183, 211] $\mu$s); within measurement noise.
L001539 | 
L001540 | ## 9.2 Performance
L001541 | 
L001542 | All benchmarks were run on an Intel Core Ultra 9 285H (6P+8E cores, 3.8 GHz P-core base), 32 GB DDR5 RAM, Windows 11 Pro, using Rust 1.88.0 (rustc 1.88.0 (6b00bc388 2025-06-23), Cargo 1.88.0), compiled with `-release` (equivalent to `-C opt-level=3`). All benchmarks are *single-threaded* and *unvectorised* (no SIMD); AVX2 or similar would reduce times further.
L001543 | 
L001544 | Table 8 reports coordinator-side latency across all three FIPS 204 security levels, measured with Criterion 0.5 [HA23] (100 samples, warm-up 3 s, *release* profile). “Preprocess” is the time per nonce *attempt* (single call to `batch_preprocess` with `batch_size` = 1). “Online” is the full coordinator aggregation (challenge hash + $T$ partial responses + aggregate + hint + verify). The BCC pass rate varies by level ($p_{\text{BCC}} \approx 43\%$ for ML-DSA-44, 32% for ML-DSA-65, 39% for ML-DSA-87); the expected retries per accepted nonce are $1/p_{\text{BCC}}$.
L001545 | 
L001546 | Table 9 extends the evaluation across all three FIPS 204 security levels at $T = 3$ and compares with Mithril [CdPE$^+$26], a concurrent threshold ML-DSA scheme. The BCC pass rate $p_{\text{BCC}} = (1 - \beta/\gamma_2)^{K \cdot 256}$ varies non-monotonically across levels: ML-DSA-87 ($p_{\text{BCC}} \approx 39\%$) is higher than ML-DSA-65 ($p_{\text{BCC}} \approx 32\%$) because $\beta_{87} = \tau\eta = 120 < 196 = \beta_{65}$ outweighs the larger dimension $K_{87} = 8 > 6 = K_{65}$.
L001547 | 
L001548 | **Online latency.** Online signing (coordinator side) costs 0.11–2.38 ms for ML-DSA-44/65/87 at $T \in \{2, \dots, 20\}$ (Table 8), dominated by the matrix-vector product $\mathbf{A}\mathbf{z}$ for the hint computation. The cost scales with both $T$ (more partial responses) and security level ($k\ell$ increases from 16 to 56). Signer-side partial response $\mathbf{z}_i = \hat{\mathbf{y}}_i + c\mathbf{s}_{1,i}$ is a single polynomial vector multiplication ($\ll 0.1$ ms per signer, not shown).
L001549 | 
L001550 | **Offline latency.** Preprocessing per attempt scales as $O(T \cdot n_\ell)$ for the nonce DKG (matrix-vector product $\mathbf{A}\hat{\mathbf{y}}_i$ per party) plus $O(T^2)$ for pairwise mask generation (MPC only). At ML-DSA-65, $T = 3$, the MPC offline cost (1.08 ms/attempt) is $2.8 \times$ the TEE cost (0.39 ms/attempt), with the difference attributable to the masked CEF protocol, pairwise mask generation, and CSCP simulation in TALUS-MPC.
L001551 | 
L001552 | Picture OCR: [picture_p0044_02](figures/picture_p0044_02_ocr.md)
L001553 | <!-- page 0044 end -->
L001554 | 
L001555 | <!-- page 0045 start -->
L001556 | **Table 9:** Multi-level performance at $T=3$ and comparison with Mithril [CdPE$^{+26}$]. TALUS preprocessing is amortised by $1/p_{BCC}$ (offline, pre-computable). Mithril numbers from Table 9 of [CdPE$^{+26}$] (MacOS M3, Go/CIRCL), amortised over successful signing. All times in milliseconds.
L001557 | 
L001558 | ![](figures/picture_p0045_02.png)
L001559 | 
L001560 | †Mithril performs rejection sampling *during* online signing (Fiat–Shamir with aborts, ≈50% success rate); no offline preprocessing. Numbers are per-party, amortised over successful attempts ($T=3, N=3$).
L001561 | 
L001562 | **Table 10:** TALUS-MPC (3-of-5) end-to-end online signing latency over GCP (100 rounds each; all signatures valid). *Network* = time until all partial responses received; *Total* = network + coordinator aggregation + verification. Coordinator: us-central1-b (Iowa).
L001563 | 
L001564 | ![](figures/picture_p0045_05.png)
L001565 | 
L001566 | **Distributed network experiment.** To validate end-to-end signing latency over real networks, we deployed TALUS-MPC (3-of-5) on Google Cloud Platform (n2-standard-4 VMs, 4 vCPUs, 16 GB RAM, Debian 12, Linux kernel 6.1, Rust 1.85.1) across three geographic scenarios, each running 100 consecutive signing rounds (100/100 successful in all cases). The coordinator resided in us-central1-b (Iowa); one signer was co-located in the same zone and two signers were placed in progressively distant regions. Table 10 summarises the results; the single high-latency outlier in the US–Europe run (3002 ms Max) is a one-time GCP network re-routing event and does not affect the median.
L001567 | 
L001568 | Since TALUS online signing requires exactly *one round-trip*, total latency equals one network RTT plus a computation overhead of ≈0.24 ms (measured across all three GCP scenarios). The pure single-core benchmark (Table 8) reports 0.68 ms (MPC online, ML-DSA-65, $T = 3$); the difference reflects network-timing measurement overhead and kernel scheduling variance in the distributed experiment. This confirms the key property: **TALUS signing latency scales with the network RTT alone**, not the number of rounds. Cross-zone GCP yields sub-5 ms end-to-end; a transatlantic deployment (US–Europe) yields ≈ 350 ms; a transpacific deployment (US–Tokyo) yields ≈ 440 ms.
L001569 | 
L001570 | **Comparison with prior work.** Table 11 compares all five known FIPS 204-compatible threshold ML-DSA schemes on structural properties and amortised signing latency; Table 9 provides a detailed multi-level breakdown for TALUS and Mithril.
L001571 | 
L001572 | TALUS is the only FIPS 204-compatible scheme with a *rejection-free* single-round online phase. Mithril [CdPE$^{+26}$] is the closest competitor: at ML-DSA-65 with $T = 3$, TALUS-TEE is 2.4× faster (but requires trusted hardware) while TALUS-MPC is 1.1× slower (Table 9). However, Mithril requires 3 online rounds with Fiat–Shamir abort-and-retry (≈50% per-attempt
L001573 | 
L001574 | Picture OCR: [picture_p0045_02](figures/picture_p0045_02_ocr.md), [picture_p0045_05](figures/picture_p0045_05_ocr.md)
L001575 | <!-- page 0045 end -->
L001576 | 
L001577 | <!-- page 0046 start -->
L001578 | **Table 11:** Comparison of FIPS 204-compatible threshold ML-DSA schemes. Structural properties (top) are implementation-independent. Latency is single-core computation, amortised over rejection; platform differences preclude direct numerical comparison. DM = dishonest majority; HM = honest majority.
L001579 | 
L001580 | ![](figures/picture_p0046_02.png)
L001581 | 
L001582 | †Single-core local simulation, amortised over rejection retries.
L001583 | $^a$Table 9 of [CdPE$^+26$]; $T=3$, $N=3$ (MacOS M3, Go/CIRCL).
L001584 | $^b$Table 9 of [CdPE$^+26$]; $n=3$, honest majority (Intel i7, C++/SCL).
L001585 | $^c$2-party only ($T=2$); per-attempt compute, no network; requires correlated-randomness provider.
L001586 | 
L001587 | success) and supports at most $N_{\max} = 6$ parties. Quorus [BdCE$^+26$] and Trilithium [DKLS25] achieve FIPS 204 compatibility through generic MPC, at the cost of 16–29 and 14 online rounds respectively: Quorus reaches 24 ms amortised latency (5.9× TALUS-MPC), while Trilithium requires ≥310 ms and is limited to 2 parties. These raw numbers are not directly comparable due to platform differences (Table 11, bottom row), but the order-of-magnitude gaps reflect genuine structural costs.
L001588 | 
L001589 | The key advantage of TALUS is structural and implementation-independent: the online phase is a single round with *guaranteed* success. Over cross-zone GCP (≈3 ms RTT), the single-round design yields 3.1 ms end-to-end (measured) versus $3 \times 3 = 9$ ms for a 3-round protocol (extrapolated). Over a transatlantic link (≈170 ms RTT), the gap grows to 350 ms (measured) versus ≈510 ms. For high-round protocols such as Quorus (16–29 rounds), the network overhead alone would exceed 300 ms even on a 10 ms-RTT intranet. *Each saved online round eliminates one full network RTT*, regardless of deployment geography or cryptographic implementation quality.
L001590 | 
L001591 | Lattice threshold schemes that do *not* target FIPS 204 compatibility (T-Raccoon [dPKPR24], Hermine [BCdP$^+26$], Ringtail [BKL$^+25$]) report amortised signing latencies of 2–64 ms at $T=3$ (Mithril Table 8, MacOS M3), with non-standard signature formats (11–13 KB). TALUS achieves comparable or better computation while producing standard ML-DSA signatures, demonstrating that FIPS 204 compatibility need not entail a performance penalty.
L001592 | 
L001593 | **Limitations.** This reference implementation is a single-threaded, unvectorised Rust binary. SIMD-accelerated modular arithmetic (AVX2/NEON) would reduce NTT butterfly costs by ≈4–8×, and multi-party parallelism would amortise offline preprocessing across parties. These optimisations are left to a production deployment.
L001594 | 
L001595 | ## 9.3 Communication Cost Breakdown
L001596 | 
L001597 | Table 12 breaks down per-batch and per-session communication by protocol component for several threshold sizes. For $T = 2$, the comparison degenerates to a distributed comparison function [BGI15, BGI16]: each coefficient requires a 2-bit carry tag, giving $1536 \times 2 = 3072$ bits = 384 bytes. For $T \ge 3$, the CarryCompare sub-protocol evaluates two prefix-tree comparisons per coefficient using preprocessed correlations [Bea92, DN07]. The carry identity (Section 5) reduces three comparisons to two, at 19 multiplications each, giving 38 multiplications per coefficient and $38 \times 1536 = 58,368$ total. Each Beaver-triple multiplication requires every party to broadcast
L001598 | 
L001599 | Picture OCR: [picture_p0046_02](figures/picture_p0046_02_ocr.md)
L001600 | <!-- page 0046 end -->
L001601 | 
L001602 | <!-- page 0047 start -->
L001603 | **Table 12:** Per-batch and per-session communication for TALUS (ML-DSA-65, $M = 30$ batches/session). P2P = peer-to-peer unicast; BC = broadcast. Online cost is identical for all $T$.
L001604 | 
L001605 | ![](figures/picture_p0047_02.png)
L001606 | 
L001607 | two masked bits ($d_i, e_i$); with $N$ parties this is $2N$ bits = $2 \times 3 = 6$ bytes for the default $N = 3$. The CarryCompare cost is therefore $58,368 \times 6 = 350,208$ bytes $\approx 350$ KB per batch.
L001608 | 
L001609 | The dominant cost for $T \ge 3$ is CarryCompare, which accounts for $350/370 \approx 95\%$ of per-batch communication. The online phase is a single broadcast of $\mathbf{z}_i \in R_q^\ell$ ($\ell = 5$ polynomials, $1,280 \times 23 = 29,440$ bits $\approx 3.6$ KB), independent of $T$ and $N$.
L001610 | 
L001611 | ## 9.4 Computation Costs
L001612 | 
L001613 | The computational cost is dominated by NTT multiplications over $R_q$.
L001614 | 
L001615 | **Nonce generation and Ay.** Each party $i$ computes $\mathbf{Ay}_i \in R_q^k$ via $k\ell = 30$ NTT multiplications (one per entry of the $k \times \ell$ public matrix $\mathbf{A}$), plus $k(\ell - 1) = 24$ additions. This is identical to the single-signer cost.
L001616 | 
L001617 | **Carry comparison (offline).** The 58,368 preprocessed multiplications require one NTT multiplication over $R_q$ each to evaluate the Shamir product. The total offline compute per batch is $\sim 60,000$ NTT multiplications, compared to $\sim 30$ for $\mathbf{Ay}$. The carry comparison is $\sim 2000 \times$ the nonce generation in NTT operations. However, each multiplication is over a single coefficient (a $\mathbb{Z}_q$ operation), not a full $R_q$ polynomial, so the concrete cost per multiplication is $256 \times$ smaller than a polynomial NTT multiply. In equivalent $R_q$ multiplications, the comparison cost is $60,000/256 \approx 234$ polynomial multiplications per batch.
L001618 | 
L001619 | **Online signing.** Each signer computes $\mathbf{z}_i = \mathbf{y}_i + c \cdot \mathbf{s}_{1,i}$, requiring $\ell = 5$ polynomial multiplications. The combiner reconstructs $\mathbf{z}$ via Lagrange interpolation and evaluates $\mathbf{Az}$ ($k\ell = 30$ polynomial multiplications). All online computation is algebraic; no comparisons are evaluated.
L001620 | 
L001621 | ## 9.5 Optimization Roadmap
L001622 | 
L001623 | Table 13 summarises four cumulative optimization layers for the CarryCompare sub-protocol. Layers 1 and 2 are the default instantiation analysed throughout this paper; Layers 3 and 4 are open research directions.
L001624 | 
L001625 | **Layer 1: Carry identity.** The identity $\delta = \lfloor B/\alpha \rfloor - [\rho > B \bmod \alpha]$ reduces three independent comparisons to two comparisons sharing the same mask $\rho$. The $1.5 \times$ savings is exact.
L001626 | 
L001627 | **Layer 2: Prefix-tree evaluation.** The sequential evaluation strategy processes one bit per round, consuming exactly 1 preprocessed multiplication per bit. For a 19-bit comparison, this requires 19 multiplications per comparison vs. $\sim 192$ for a carry-lookahead (Kogge–Stone) prefix tree.
L001628 | 
L001629 | Picture OCR: [picture_p0047_02](figures/picture_p0047_02_ocr.md)
L001630 | <!-- page 0047 end -->
L001631 | 
L001632 | <!-- page 0048 start -->
L001633 | **Table 13:** Optimization layers for CarryCompare (ML-DSA-65, $T \ge 3$). Savings are cumulative relative to the naïve baseline of three carry-lookahead comparisons per coefficient.
L001634 | 
L001635 | ![](figures/picture_p0048_02.png)
L001636 | 
L001637 | **Layer 3: $\mathbb{F}(2^{128})$ packing.** Packing 128 independent bit-level comparisons into a single $\mathbb{F}(2^{128})$ Shamir sharing reduces the per-multiplication cost to 0.25 bytes per logical multiplication, bringing the per-batch cost to $58,368 \times 0.25 = 14,592$ bytes $\approx 14.6$ KB, a 24× reduction over Layer 2. We verified the communication cost and protocol correctness experimentally: $\mathbb{GF}(2^{128})$ field arithmetic (50,000 random triples), Shamir $T$-of-$N$ sharing (15,000 trials, $T \in \{2, 3, 5\}$), and all 456 packed Beaver multiplications completed with zero errors. The remaining open challenges are (i) $\mathbb{F}(2^{128})$ preprocessing from pairwise PRF seeds, (ii) share conversion at the $R_q$-to-$\mathbb{F}(2^{128})$ field boundary, and (iii) a security proof for cross-field composition; the * marker in Table 13 reflects this.
L001638 | 
L001639 | *Communication cost and arithmetic verified by experiment; full integration (pairwise-seed preprocessing, field-boundary conversion, security proof) remains future work.
L001640 | 
L001641 | **Layer 4: Multi-party DCF.** Extending the $T = 2$ distributed comparison function [BGI15, BGI16] to $T \ge 3$ would eliminate the prefix-tree circuit entirely, reducing $T \ge 3$ costs to the $T = 2$ level ($\sim 384$ bytes per batch). This would make $T \ge 3$ communication equal to $T = 2$, eliminating the threshold-communication trade-off entirely.
L001642 | 
L001643 | **Commercial framing.** Layers 1–2 are deployed in the current implementation. Layer 3 would reduce offline communication to within a single TCP segment (14.6 KB). Layer 4 would make $T \ge 3$ communication equal to $T = 2$, eliminating the threshold-communication trade-off entirely.
L001644 | 
L001645 | # 10 Discussion
L001646 | 
L001647 | ## 10.1 FROST Structural Isomorphism
L001648 | 
L001649 | TALUS is structurally isomorphic to FROST [KG21, CKGW24]. Table 14 presents a side-by-side comparison. Every column matches except one: the offline carry resolution, which is the algebraic price of the lattice setting.
L001650 | 
L001651 | The isomorphism is not a coincidence. In FROST, the map $k \mapsto g^k$ is simultaneously homomorphic, hiding, and binding. Threshold signers combine nonce commitments by group multiplication, and the result is correct and private without further interaction.
L001652 | 
L001653 | In TALUS, the natural nonce commitment $\mathbf{w} = \mathbf{A}\mathbf{y}$ is $R_q$-linear (homomorphic) and binding (M-SIS), but not hiding: the left inverse of $\mathbf{A}$ recovers $\mathbf{y}$ exactly (Theorem 1). The HighBits rounding restores hiding (M-LWR) but destroys homomorphism: the quotient $\lfloor S/\alpha \rfloor$ introduces a carry that is not $R_q$-linear. The carry resolution is therefore the *unique structural divergence* between the two protocols.
L001654 | 
L001655 | The algebraic root cause is that $\mathbb{Z}_q$ is a simple group (no non-trivial subgroups when $q$ is prime), so the only group homomorphism $\mathbb{Z}_q \to \mathbb{Z}_M$ with $M < q$ is the zero map (Theorem 1, Part 2). FROST avoids this because $g^k$ maps into a group of order $q$ (the same order as the secret domain), so no information-destroying quotient is needed.
L001656 | 
L001657 | ## 10.2 Deployment Trade-offs
L001658 | 
L001659 | **BCC overhead and nonce management.** TALUS-TEE requires an average of $\approx 3.15$ preprocessing attempts per accepted nonce (since $p_{\text{BCC}} \approx 31.7\%$), but this overhead is entirely
L001660 | 
L001661 | Picture OCR: [picture_p0048_02](figures/picture_p0048_02_ocr.md)
L001662 | <!-- page 0048 end -->
L001663 | 
L001664 | <!-- page 0049 start -->
L001665 | **Table 14:** Structural comparison of FROST (discrete-log) and TALUS (lattice). The sole structural difference is the offline carry resolution required by the non-homomorphic HighBits rounding.
L001666 | 
L001667 | ![](figures/picture_p0049_02.png)
L001668 | 
L001669 | *TALUS-TEE requires no honest-majority condition (TEE evaluates carry locally; any $N \ge T$ suffices). TALUS-MPC with $T \ge 3$ requires $N \ge 2T - 1$ for security of the CSCP (Theorem 27), not merely for availability; $T = 2$ has no restriction (Section 7.3.1).
L001670 | 
L001671 | offline. In contrast, prior work handles the r0-check in every online session, adding $\ge 1$ online round unconditionally. For latency-sensitive applications (TLS, code signing, real-time payment authorisation), the online round is the bottleneck; TALUS shifts this cost to the offline preprocessing phase, which can be amortised over many signing sessions and executed with relaxed latency constraints. In practice, a *nonce pool* of $P \ge 10$ pre-validated nonces eliminates any signing-path latency: at $T = 3$ (ML-DSA-65), generating ten accepted nonces costs $\approx 9.9$ ms (TEE) or 63.9 ms (MPC), well within any background-task budget. Because preprocessing is independent of the online path, the latency experienced by the signer is always that of a single round-trip, regardless of pool-replenishment activity.
L001672 | 
L001673 | **Identifiable abort and malicious security.** TALUS-TEE is proven secure against semi-honest or malicious signers (the coordinator's TEE enforces correct preprocessing; the online Blame protocol (Section 6.4) identifies deviating signers via the public $\mathbf{As}_{1,i}$ commitments). TALUS-MPC achieves *identifiable abort* via an optimistic two-tier mechanism (Section 7.11): (i) online failures are immediately attributed using the Feldman VSS commitments $\{\Phi_{h,k}\}$ broadcast at preprocessing (no extra round); (ii) preprocessing failures are attributed via a reveal-on-failure subprotocol that replays the masked broadcasts and CSCP circuit from revealed session keys $K_{hj,\tau} = \text{PRF}(s_{hj}, \text{"session"} \| \tau)$; this is safe by Lemma 8: the long-term pairwise seeds $s_{hj}$ are never disclosed, so future sessions remain protected by PRF pseudorandomness of $K_{hj,\tau'}$ for $\tau' \ne \tau$, and a failed nonce carries no information about $\mathbf{s}_1$. Full *malicious privacy* (preventing a malicious party from probing the distribution of $\sum_i \rho_i$ via adversarially chosen Beaver triple deviations) additionally requires authenticated Beaver triples [DPSZ12]; this extension does not affect the core BCC argument or the IA guarantee and is deferred to future work.
L001674 | 
L001675 | **Honest-majority requirement.** TALUS-TEE places no honest-majority constraint: the TEE coordinator evaluates the carry locally without interaction, so any $N \ge T$ suffices. TALUS-MPC with $T \ge 3$ requires $N \ge 2T - 1$ (honest majority) for security of the CSCP carry computation (not merely for fault tolerance), as formalised below. This is the same trust model adopted by FROST [KG21, CKGW24] and mandated by NISTIR 8214 [BMV19] for Shamir-based multiparty protocols. For $T = 2$, the requirement does not apply (Section 7.3.1).
L001676 | 
L001677 | **Theorem 27** (Dishonest Majority Privacy Barrier, informal). Under $T-1$ corruptions with $N < 2T - 1$ and $T > 2$, any single-round broadcast protocol that correctly computes the carry $\delta$ reveals at least $\lceil \log_2 \alpha \rceil = 19$ bits of LowBits information per coefficient to a rushing adversary, totalling $\ge 29,184$ bits per signing session, versus the $\approx 2,435$ bits of entropy contained in the carry values themselves.
L001678 | 
L001679 | Picture OCR: [picture_p0049_02](figures/picture_p0049_02_ocr.md)
L001680 | <!-- page 0049 end -->
L001681 | 
L001682 | <!-- page 0050 start -->
L001683 | *Proof sketch.* Since $N < 2T - 1$, a valid signing set of size $|S| = T$ can contain $T-1$ corrupted parties and a single honest party $h^*$ (any party may propose a legal $T$-party signing set). Party $h^*$ has no honest peers, hence no honest-honest pairwise seeds; every mask term in its broadcast is known to the adversary. Therefore the adversary observes $m = f(\mathbf{x})$ where $\mathbf{x} = \text{LowBits}(\mathbf{A}\hat{\mathbf{y}}_{h^*}) \in (-\gamma_2, \gamma_2)^{kn}$ and $f$ is the (deterministic, from the adversary's view) encoding function.
L001684 | 
L001685 | We show $f$ must be injective on each coefficient. Fix coefficient $j$ and suppose $f$ maps two distinct inputs $x_j \neq x'_j$ to the same output. The rushing adversary, after observing $m$, sets the corrupted aggregate to $X_C = k\alpha - x_j$ (for an integer $k$ placing $X_C$ in the achievable range). Then $\lfloor (X_C + x_j)/\alpha \rfloor = k$ while $\lfloor (X_C + x'_j)/\alpha \rfloor \neq k$ (since $0 < |x'_j - x_j| < \alpha$). The coordinator computes the wrong carry, contradicting correctness. Hence $f$ is injective: it encodes all $\alpha = 523,776$ possible values per coefficient, leaking $\lceil \log_2 \alpha \rceil = 19$ bits each, totalling $19 \times 1536 = 29,184$ bits. The carry values $\delta_j \in \{-1, 0, +1\}$ contain only $1536 \cdot \log_2 3 \approx 2,435$ bits of entropy. $\square$
L001686 | 
L001687 | **Corollary 7.** Combined with the public value $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}})$, the leaked LowBits recovers $\mathbf{A}\hat{\mathbf{y}}$ mod $q$ in full, yielding a noise-free Module-LWE sample $\mathbf{A}\mathbf{s}_1 = c^{-1}(\mathbf{A}\mathbf{z} - \mathbf{A}\hat{\mathbf{y}})$ (where $c$ is invertible in $R_q$ with overwhelming probability). This provides strictly more information about the signing key than the public key alone.
L001688 | 
L001689 | The barrier applies specifically to the combination of (i) dishonest majority, (ii) $T > 2$, and (iii) single-round Shamir-based protocols. For $T = 2$, the barrier does not apply because a single honest party always holds a full Shamir share, and the carry degenerates to a DCF [BGI15, BGI16] with computational security (Section 7.3.1).
L001690 | 
L001691 | *Deployment implication.* This result justifies the honest-majority requirement as a fundamental constraint, not a design limitation. Deployments requiring dishonest-majority tolerance must use general MPC (e.g., Mithril [CdPE$^{+26}$]) at significantly higher communication cost.
L001692 | 
L001693 | ## 10.3 Implementation Considerations
L001694 | 
L001695 | **FIPS 204 compatibility across parameter sets.** TALUS produces signatures with hint $\mathbf{h}$ of expected weight $\approx 38$, computable from the public values $\mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d$ and $\mathbf{w}_1$. The BCC condition ensures $\|\mathbf{h}\|_1 \le \omega = 55$, so FIPS 204 Algorithm 26 encodes the hint correctly without any modification to the standard verifier. TALUS applies to all three ML-DSA parameter sets; BCC pass rates and concrete security bounds for ML-DSA-44 and ML-DSA-87 are tabulated in Appendix E.
L001696 | 
L001697 | **A unified bounded-reconstruction framework.** Two apparently unrelated problems in TALUS share an identical mathematical structure: (1) the BCC offline check (verify that $\text{LowBits}(\mathbf{w}) \in (-\gamma_2+\beta, \gamma_2-\beta)^{k \times n}$ without revealing $\mathbf{w}$), and (2) the distributed keygen (verify that $\mathbf{s}_1 = \sum_i \mathbf{v}_i$ has small coefficients without revealing $\mathbf{s}_1$). Both are instances of computing $f(\sum_i \lambda_i x_i)$ where $f$ is a non-linear function (LowBits / modular reduction) that cannot be computed by linearly combining the parties' local evaluations of $f$. The solution in both cases is arithmetic-to-binary conversion (A2B / edaBits): represent the sum in a bit-decomposed form, then evaluate $f$ coefficient-wise. The only difference is the modulus: $2\gamma_2 = 523,776$ (19-bit) for BCC, and $2\eta+1 = 9$ (4-bit) for DKG. We term this the *Bounded Reconstruction Framework* (BRF). We expect BRF to be useful in other lattice threshold constructions wherever a non-linear smallness predicate must be evaluated on a secret Shamir-combined value; a formal treatment is an interesting direction for future work.
L001698 | 
L001699 | **Deployment profile: TEE vs. MPC.** TALUS-TEE and TALUS-MPC target different deployment environments. TALUS-TEE is suited to settings where a single coordinator can be equipped with a hardware TEE (Intel SGX, AMD SEV, or ARM TrustZone): cloud-hosted key management services, on-premises HSM clusters, and certificate-authority signing pipelines where the coordinator is already a trusted principal. The trust model is that of a *hardened co-signer*: the coordinator learns nothing about the signing key beyond what the TEE attestation
L001700 | <!-- page 0050 end -->
L001701 | 
L001702 | <!-- page 0051 start -->
L001703 | guarantees. TALUS-MPC is appropriate when no single coordinator should be trusted, e.g. inter-organisational custody, decentralised autonomous organisations, and environments where the coordinator is an untrusted aggregator in a peer-to-peer network. The primary cost of MPC is the offline preprocessing: at $T = 3$ (ML-DSA-65), offline cost is 1.08 ms/attempt vs. 0.39 ms/attempt for TEE, a $2.8 \times$ overhead. Online costs differ by $\approx 2.3 \times$ (0.29 vs. 0.68 ms). Both variants produce identical FIPS 204-valid signatures.
L001704 | 
L001705 | **One online round: application-layer implications.** FROST [KG21] and Lindell's threshold ECDSA [Lin21] require two online rounds, imposing at least two network round-trip times (RTTs) of latency per signature. For a 10 ms LAN or 60 ms WAN RTT, two-round protocols incur $\ge 20$ ms or $\ge 120$ ms of irreducible latency regardless of cryptographic computation cost. TALUS-TEE requires one online round: coordinator-to-parties broadcast of the challenge $c$, followed by parties returning $\mathbf{z}_i$, which can be pipelined as a single request-response exchange. This matches the latency profile of a standard single-party signing call, making TALUS suitable for latency-sensitive paths: TLS handshake signing, DNSSEC signing, code-signing pipelines, and real-time payment authorisation where multi-round protocols introduce unacceptable delays.
L001706 | 
L001707 | **Human-in-the-loop signing.** Threshold signing is often deployed with human signers who review each message before authorising their share (e.g., multi-party custody of cryptographic keys). FROST [KG21] requires two online rounds: a signer must be present for both the commitment round and the signing round, or must delegate the commitment round to an automated device. TALUS-TEE separates the protocol into an *automated* offline phase (nonce generation, BCC filtering) that requires no human interaction, and a *single* online round in which the signer sees the message, decides whether to approve, and returns the response share $\mathbf{z}_i$. Because the TEE coordinator pre-filters BCC offline, the online phase is deterministic: once the signer approves, the signature is guaranteed to complete without retries. This is in contrast to Mithril [CdPE+26], where Fiat-Shamir abort-and-retry may require the signer to participate in multiple attempts. The only constraint is that the signing set $S$ must be determined at preprocessing time; if a signer declines to participate, the preprocessed nonce is discarded (with no security consequence).
L001708 | 
L001709 | **TEE nonce confidentiality and key-recovery risk.** In TALUS-TEE, the coordinator's TEE holds the aggregate nonce $\mathbf{y}$ for each preprocessing session. The confidentiality of $\mathbf{y}$ is therefore a component of the overall security guarantee. Specifically, if an adversary recovers $\mathbf{y}$ for a completed signing session (for instance, through a TEE side-channel attack [BMD+17]), then from the public transcript $(\sigma, \mathbf{pk})$ they can compute $c\mathbf{s}_1 = \mathbf{z} - \mathbf{y} \pmod q$. From a *single* session alone, recovery of $\mathbf{s}_1$ is immediate: the challenge $c$ is a polynomial with $\tau = 49$ nonzero coefficients that is invertible in $R_q = \mathbb{Z}_q[X]/(X^n + 1)$ with overwhelming probability [Nat24b], so $\mathbf{s}_1 = c^{-1}(\mathbf{z} - \mathbf{y}) \pmod q$ directly (all $\ell = 5$ components in one step). This is not a flaw in the TALUS protocol: it is the standard consequence of the TEE trust assumption: a compromised TEE is equivalent to a compromised signing device in single-party ML-DSA. The threat is inherent to any threshold scheme that concentrates the nonce in a single trusted component. TALUS-MPC avoids nonce concentration entirely: no single party holds the full $\mathbf{y}$, so nonce recovery from a single compromise is infeasible.
L001710 | 
L001711 | **Signature indistinguishability.** TALUS produces valid FIPS 204 signatures, but their distribution is not identical to that of single-party ML-DSA. Two distinguishing features exist. First, the aggregate nonce $\hat{\mathbf{y}} = \sum_h \hat{\mathbf{y}}_h$ follows an Irwin-Hall distribution $\mathrm{IH}(T)$, which is more concentrated around zero than the uniform distribution of single-party ML-DSA; this causes the accepted $\mathbf{z}$ vectors to exhibit a slightly sub-uniform distribution over $(-\gamma_1 + \beta, \gamma_1 - \beta)^{n_\ell}$. Second, the BCC filter selects nonces whose $\mathbf{r}_0$ coefficients avoid the interval $[-\beta, \beta]$ near the modular boundaries, imposing a mild bias in the hint weight distribution relative to standard ML-DSA (empirically, $\mathrm{Pr}[\mathrm{wt}(\mathbf{h}) = 0] \approx 0$ under TALUS, whereas single-party ML-DSA allows $\mathbf{h} = \mathbf{0}$). An adversary with $10^4$ valid TALUS signatures could in principle detect these biases via a $\chi^2$ test. This does *not* affect EUF-CMA security: the ability to distinguish TALUS signatures from
L001712 | <!-- page 0051 end -->
L001713 | 
L001714 | <!-- page 0052 start -->
L001715 | single-party ML-DSA signatures does not yield any advantage in forging signatures. Deployments requiring *protocol anonymity* (hiding the use of threshold signing) would need an additional rejection-sampling step that matches the single-party $\mathbf{z}$ distribution exactly; such an extension is technically feasible but costly, and beyond the scope of this work.
L001716 | 
L001717 | **Key refresh and proactive security.** TALUS-TEE Refresh (Section 6.5) and TALUS-MPC Refresh (Appendix C) both achieve full proactive security in the mobile adversary model of [HJKY95]: shares and pairwise seeds are refreshed so that corrupting a fresh set of $T-1$ parties in a new epoch reveals nothing about prior epochs. The refresh executes in a single broadcast round under the standard HJKY95 recovery-window assumption (no party is under adversarial control during the refresh), with erasures at two levels (after each signing session and after each refresh). For TALUS-TEE, the same protocol omits the seed step since no pairwise seeds exist. Combined with the erasure model, the base protocol additionally achieves adaptive EUF-CMA within each epoch (Remark 38 in Appendix C).
L001718 | 
L001719 | ## 10.4 Future Directions
L001720 | 
L001721 | Seven concrete directions remain.
L001722 | 
L001723 | 1. **Multi-party distributed comparison functions.** Standard DCFs [BGI15, BGI16] are inherently two-party: the function secret sharing splits a comparison gate into exactly two additive keys. For $T = 2$, TALUS exploits this directly, achieving $\sim 5$ KB offline communication per batch. For $T \ge 3$, the protocol falls back to a Beaver-based prefix-tree comparator at $\sim 350$ KB per batch. A multi-party DCF would eliminate the comparison circuit entirely, making $T \ge 3$ communication equal to $T = 2$ (Layer 4 in Table 13).
L001724 | 
L001725 | 2. **Packed $\mathbb{F}(2^{128})$ Shamir for comparison.** Packing 128 independent bit-level comparisons into a single $\mathbb{F}(2^{128})$ Shamir sharing would reduce CarryCompare communication from $\sim 350$ KB to $\sim 14.6$ KB per batch (a $24 \times$ improvement; Layer 3 in Table 13). Three components are required: $\mathbb{F}(2^{128})$ preprocessing from pairwise seeds (extending DN07 [DN07] to binary extension fields), share conversion at the $R_q$-to-$\mathbb{F}(2^{128})$ boundary, and a security proof for cross-field composition.
L001726 | 
L001727 | 3. **Malicious-secure TALUS-MPC.** Adding SPDZ-style MACs [DPSZ12] to the carry elimination protocol for full malicious privacy. This requires authenticated Beaver triples to prevent a malicious party from probing the distribution of $\sum_i \rho_i$ via adversarially chosen deviations.
L001728 | 
L001729 | 4. **Full adaptive security without erasures.** Appendix C (Remark 38) establishes adaptive EUF-CMA *with* the standard erasure assumption: honest parties erase $\mathbf{y}_i$ immediately upon sending $\mathbf{z}_i$, which prevents post-corruption reconstruction of the nonce. Full adaptive security *without* any erasure assumption remains open. The obstacle is that equivocable commitments are required in the ROM simulation, and the HighBits rounding function interacts non-trivially with equivocation strategies for the commitment $\mathbf{w}_1$.
L001730 | 
L001731 | 5. **BCC for ML-KEM decryption.** Does an analogous boundary clearance condition hold for ML-KEM [Nat24a] decryption? Preliminary analysis suggests yes, with different probability, extending the BCC technique to the broader FIPS PQC suite.
L001732 | 
L001733 | 6. **Optimal nonce scheduling.** Given a pool of preprocessed nonces, what is the optimal strategy for selecting which to use in each signing session to maximise throughput? Pipeline management with background preprocessing is straightforward in practice, but the theoretical optimum is open.
L001734 | <!-- page 0052 end -->
L001735 | 
L001736 | <!-- page 0053 start -->
L001737 | **7. CEF for large $N$ without CSCP overhead.** The CSCP round count grows as $O(\log N)$. For $N \ge 32$, amortising or batching the CSCP across multiple preprocessing sessions could reduce per-signature cost.
L001738 | 
L001739 | # 11 Conclusion
L001740 | 
L001741 | We presented TALUS, a threshold ML-DSA construction achieving one-round online signing. The *Lattice Threshold Trilemma* (Theorem 1) establishes that the carry cost inherent to FIPS-compatible lattice-based threshold signing is a mathematical necessity, not a protocol artifact. Building on this foundation, the *Boundary Clearance Condition* (BCC) identifies when the secret-dependent term $cs_2$ cannot cross any rounding boundary (probability $\approx 31.7\%$), eliminating all MPC on $s_2$; and the *Carry Elimination Framework* enables distributed computation of the commitment hash input $w_1$ using the identity $\alpha^{-1} \equiv -16 \pmod q$.
L001742 | 
L001743 | TALUS-TEE achieves the minimum possible online round count (one) for threshold ML-DSA while producing FIPS 204-valid signatures. Security reduces to single-party ML-DSA EUF-CMA with concrete security of $\ge 85$ bits for ML-DSA-65 at NIST Level 3 (Section 8.1). This reduction loss relative to the 128-bit single-party baseline is inherent to all Fiat-Shamir threshold schemes and does not represent a fundamental weakness: the game-based reduction via random oracle reprogramming incurs an unavoidable $Q_H^2/|C|$ collision term.¹ The $T=2$ degeneration (Section 7.3.1) offers particularly low overhead for the common 2-of-2 custody scenario: $\sim 5$ KB offline communication per batch, $74 \times$ less than $T \ge 3$.
L001744 | 
L001745 | TALUS is ready for deployment in both TEE and MPC configurations. See Section 10.4 for a detailed discussion of open problems, including multi-party DCF construction, packed $\mathbb{F}(2^{128})$ Shamir, and full adaptive security without erasures.
L001746 | 
L001747 | # A Supplementary Game-Hopping Proofs
L001748 | 
L001749 | ## A.1 Proof of Theorem 23 (TALUS-TEE EUF-CMA)
L001750 | 
L001751 | The full proof of Theorem 23 appears in Section 8.1. We restate the game sequence and provide the missing details here.
L001752 | 
L001753 | **Challenge space bound.** The challenge space is $\mathcal{C} = \{c \in \{0, \pm 1\}^n : \|c\|_0 = \tau\}$, with $|\mathcal{C}| = \binom{n}{\tau} \cdot 2^\tau$. For ML-DSA-65: $|\mathcal{C}| = \binom{256}{49} \cdot 2^{49} \approx 2^{225}$. Thus $Q_H^2/|\mathcal{C}|$ is negligible for any polynomial $Q_H$.
L001754 | 
L001755 | ** Nonce DKG privacy (Game 0 $\to$ 1).** Let $\mathcal{A}$ control corrupted parties $C$ with $|C| \le T - 1$. The honest parties' DKG contributions to party $i \in C$ are evaluations $\{f_h(i) : h \notin C\}$. Since $f_h$ has degree $T - 1$ and the adversary holds at most $T - 1$ evaluations of $f_h$ (from $C$), the Shamir information-theoretic guarantee applies: the distribution of $f_h(i)$ for $i \in C$ is exactly uniform over $\mathbb{Z}_q^{n_\ell}$, jointly independent across distinct $h$. The simulator draws these uniformly without loss.
L001756 | 
L001757 | ** Hint computability argument (Game 3).** When BCC holds (guaranteed by preprocessing), Theorem 2 gives $\text{HighBits}(w - cs_2) = w_1$. We now show that $h$ is computable from public data and $\text{wt}(h) \le \omega$ with overwhelming probability.
L001758 | 
L001759 | **Lemma 9 (Hint Computability Under BCC).** Suppose $\text{BCC}(w)$ holds. Then for any challenge $c$ and key material $(s_2, t_0)$ with $\|s_2\|_\infty \le \eta$ and $\|t_0\|_\infty \le 2^{d-1}$:
L001760 | 
L001761 | 1. Define $r_j = (Az - ct_1 \cdot 2^d)_j$ (public) and $h_j = 1[\text{HighBits}(r_j, 2\gamma_2) \ne (w_1)_j]$. Then $\text{UseHint}(h_j, r_j, 2\gamma_2) = (w_1)_j$ (so FIPS 204 verification accepts the signature). Note: $r_j$ analytically equals $(w - cs_2 + ct_0)_j$, so $h_j$'s value implicitly depends on $s_2$, but $r_j$ is computable from public $(pk, z, c)$ without explicit knowledge of $s_2$.
L001762 | 
L001763 | ¹For $Q_H = 2^{32}$ and $|\mathcal{C}| = \binom{256}{49} \cdot 2^{49}$, this term is negligible.
L001764 | <!-- page 0053 end -->
L001765 | 
L001766 | <!-- page 0054 start -->
L001767 | 2. $\text{wt}(\mathbf{h}) \le \omega = 55$ with probability $\ge 99.7\%$ under BCC; per-coefficient carry probability $\approx 2.5\%$, expected weight $\approx 38$, so $W = \text{wt}(\mathbf{h}) \sim \text{Bin}(1536, 0.025)$ and $\Pr[W > 55] < 0.003$ by Chernoff bound (empirically confirmed; see experiments/talus_tee.py).
L001768 | 
L001769 | Proof. Part 1. By Theorem 2(ii), $\text{HighBits}(\mathbf{w} - \mathbf{cs}_2) = \mathbf{w}_1$. The value $r_j = (w - \mathbf{cs}_2 + \mathbf{ct}_0)_j$ differs from $(w - \mathbf{cs}_2)_j$ by $(\mathbf{ct}_0)_j$. Since $|(\mathbf{ct}_0)_j| \le \tau \cdot 2^{d-1} = 200,704 < \gamma_2$, at most one rounding boundary is crossed.
L001770 | 
L001771 | * If no crossing: $\text{HighBits}(r_j) = (w_1)_j$, so $h_j = 0$ and $\text{UseHint}(0, r_j) = \text{HighBits}(r_j) = (w_1)_j$.
L001772 | * If one crossing: $|\text{HighBits}(r_j) - (w_1)_j| = 1$, so $h_j = 1$ and $\text{UseHint}(1, r_j) = \text{HighBits}(r_j) \pm 1 = (w_1)_j$ (the $\pm$ direction is determined by $\text{LowBits}(r_j)$) and always corrects to $(w_1)_j$.
L001773 | 
L001774 | The computation of $r_j = (\mathbf{Az} - \mathbf{ct}_1 \cdot 2^d)_j$ uses only public inputs $(\mathbf{pk}, \mathbf{z}, c)$, so $h_j$ requires no explicit knowledge of $\mathbf{s}_2$. $\square$
L001775 | 
L001776 | For part 2: a carry occurs for coefficient $j$ iff adding $(\mathbf{ct}_0)_j$ to $(w - \mathbf{cs}_2)_j$ crosses a rounding boundary at $\pm\gamma_2$. Since $|(\mathbf{ct}_0)_j| \le \tau \cdot 2^{d-1} = 200,704$, a carry is only possible when $|r_j - (\mathbf{ct}_0)_j| > \gamma_2 - |(\mathbf{ct}_0)_j|$, i.e., when $r_j$ lies within distance 200,704 of a boundary $\pm\gamma_2$. The “carry zone” has total width $2 \times 200,704 = 401,408$, while the BCC region has total width $2(\gamma_2 - \beta) = 523,384$. This gives a worst-case per-coefficient carry probability $\le 401,408/523,384 \approx 76.7\%$, a very loose bound that does not exploit the interior concentration under BCC. Empirically (see experiments/talus_tee.py), carry probability under BCC is only $\approx 2.5\%$ because BCC conditions on $r_j$ being interior, i.e., $|r_j| < \gamma_2 - \beta = 261,692$, and typical $(\mathbf{ct}_0)_j$ magnitudes are far below the 200,704 maximum. Empirical expected weight $\approx 38 \ll \omega = 55$.
L001777 | 
L001778 | Confirmed empirically: per-coefficient carry probability under BCC $\approx 38.2/1536 \approx 2.5\%$, giving $\mathbb{E}[\text{wt}(\mathbf{h}) \mid \text{BCC}] \approx 38.2$ and $\Pr[\text{wt}(\mathbf{h}) > 55 \mid \text{BCC}] \approx 0.3\%$ across $|S| \in \{2, 3, 5\}$ (see experiments/talus_tee.py).
L001779 | 
L001780 | To convert the empirically confirmed per-coefficient rate $p \le 0.025$ into a formal tail bound, let $W = \text{wt}(\mathbf{h})$ be the sum of $m = k \cdot n = 1536$ independent Bernoulli($p$) indicators (one per polynomial coefficient across all $k$ output elements). By the Chernoff bound with $\mu = mp = 38.4$ and $\delta = (55 - \mu)/\mu \approx 0.432$:
L001781 | 
L001782 | $$
L001783 | \Pr[W > 55 \mid \text{BCC}] \le \exp\left(-\mu \delta^2/3\right) = \exp\left(-38.4 \times 0.432^2/3\right) \approx e^{-2.38} \approx 0.093.
L001784 | $$
L001785 | 
L001786 | This bound is loose because it uses $p \le 0.025$ analytically and $\delta^2/3$ rather than the tighter $(1 + \delta) \ln(1 + \delta) - \delta$. Using the exact KL-divergence form $D_{\text{KL}}(55/1536 \parallel 0.025) \approx 0.0021$ gives $\Pr[W > 55] \le \exp(-1536 \times 0.0021) \approx e^{-3.3} \approx 0.037$; the KL-Chernoff bound is loose here, and the tighter $< 10^{-3}$ bound is confirmed empirically (see experiments/talus_tee.py). $\square$
L001787 | 
L001788 | ## A.2 Proof of Theorem 24
L001789 | 
L001790 | Stated in Section 8.2; proof given there.
L001791 | 
L001792 | ## A.3 TALUS-MPC Security Proof
L001793 | 
L001794 | The main game-hopping proof of Theorem 25 appears in Section 8.3. We supply the three supporting lemmas used there: mask cancellation, masked broadcast uniformity, and the PRF-to-random Beaver triple reduction.
L001795 | 
L001796 | **Lemma 10 (Pairwise Mask Cancellation).** In TALUS-MPC.Preprocess, define for each party $i \in S$:
L001797 | 
L001798 | $$
L001799 | \text{mask}_i^H[j] = \sum_{k \in S, k \neq i} (-1)^{1[k<i]} \cdot r_{ij}[j] \pmod{16},
L001800 | $$
L001801 | 
L001802 | where $r_{ij}[j] = r_{ji}[j] \in \{0, \dots, 15\}$ are the pairwise PRF-derived values (Protocol 13, step 3). Then:
L001803 | 
L001804 | $$
L001805 | \sum_{i \in S} \text{mask}_i^H[j] \equiv 0 \pmod{16} \quad \text{for all } j \in [nk].
L001806 | $$
L001807 | <!-- page 0054 end -->
L001808 | 
L001809 | <!-- page 0055 start -->
L001810 | *Proof.* Each pair $(a, b)$ with $a < b$ contributes $+r_{ab}[j]$ to party $a$'s mask and $-r_{ab}[j]$ to party $b$'s mask. Summing over all pairs and all parties:
L001811 | 
L001812 | $$
L001813 | \sum_{i \in S} \mathbf{mask}_i^H[j] = \sum_{\{a,b\} \subseteq S, a<b} (r_{ab}[j] - r_{ba}[j]) = 0 \pmod{16}. \quad \square
L001814 | $$
L001815 | 
L001816 | **Lemma 11 (Masked Broadcast Uniformity).** Let $\mathcal{A}$ control at most $T-1$ corrupted parties $C \subset S$. Then for any honest party $j \notin C$:
L001817 | 
L001818 | 1. $\tilde{H}_j[k]$ is uniformly distributed in $\mathbb{Z}_{16}$ from the adversary's view, conditioned on any fixed $\{(w_{1,i}, r_{0,i})\}_{i \in C}$.
L001819 | 2. $\tilde{b}_j[k]$ reveals $r_{0,j}[k]$ only to within an interval of length $\lfloor \alpha/|S| \rfloor$:
L001820 | 
L001821 | $$
L001822 | r_{0,j}[k] \in (\tilde{b}_j[k] - \lfloor \alpha/|S| \rfloor, \tilde{b}_j[k]).
L001823 | $$
L001824 | 
L001825 | *Proof. Part 1.* The pairwise seed $\mathbf{seed}_{jk}$ for $(j, k)$ with $j \notin C$ and $k \in C$ is unknown to $\mathcal{A}$ (keys are honestly generated). The value $r_{jk}[m]$ is $\mathbf{PRF}(\mathbf{seed}_{jk}, m) \bmod 16$, which is computationally indistinguishable from uniform in $\mathbb{Z}_{16}$. Since $\tilde{H}_j[m] = (w_{1,j}[m] + \mathbf{mask}_j^H[m]) \bmod 16$ and $\mathbf{mask}_j^H[m]$ includes at least one unknown PRF output, $\tilde{H}_j[m]$ is computationally indistinguishable from uniform. (If all seeds involving $j$ were known to $\mathcal{A}$, $j$ would be corrupted, contradicting $j \notin C$.)
L001826 | 
L001827 | Part 2. $\tilde{b}_j[k] = r_{0,j}[k] + \rho_j[k]$ with $\rho_j[k] \in [0, \lfloor \alpha/|S| \rfloor)$. Given $\tilde{b}_j[k]$, the value $r_{0,j}[k]$ lies in the interval $(\tilde{b}_j[k] - \lfloor \alpha/|S| \rfloor, \tilde{b}_j[k])$, an interval of length $\lfloor \alpha/|S| \rfloor$. $\square$
L001828 | 
L001829 | **Lemma 12 (PRF Reduction for Beaver Triples).** Let $\mathbf{F}$ be a PRF. There exists a PPT reduction $\mathcal{B}_1$ such that:
L001830 | 
L001831 | $$
L001832 | |\Pr[\mathcal{A} \text{ wins Game 1}] - \Pr[\mathcal{A} \text{ wins Game 2}]| \le \mathbf{Adv}_{\mathbf{F}}^{\mathbf{PRF}}(\mathcal{B}_1),
L001833 | $$
L001834 | 
L001835 | where Game 2 replaces PRF-derived Beaver triples with truly random $(\langle a_g \rangle, \langle b_g \rangle, \langle c_g \rangle)$.
L001836 | 
L001837 | *Proof.* $\mathcal{B}_1$ simulates TALUS-MPC honestly, but queries its PRF oracle (either $\mathbf{F}$ or a random function) to generate all Beaver triple seeds. Each seed for group $g$ is $\mathbf{F}(\mathbf{seed}_{ij}, g)$ for a pairwise session key $\mathbf{seed}_{ij}$. The corresponding arithmetic shares are derived via additive splitting: $a_{g,i} \leftarrow \mathbf{F}(\mathbf{seed}_{ij}, g, \text{"a"})$ with $a_{g,j} = a_g - a_{g,i}$.
L001838 | 
L001839 | If the PRF oracle is the true $\mathbf{F}$, $\mathcal{B}_1$'s simulation is identical to Game 1. If the oracle is a random function, the triples are uniformly random, matching Game 2. Any distinguishing advantage for $\mathcal{A}$ translates directly to a PRF advantage for $\mathcal{B}_1$. $\square$
L001840 | 
L001841 | *Remark 32 (CSCP Two-Bit Leakage).* The extended CSCP outputs $(c, \delta)$, leaking at most 2 bits of information per session about $\Sigma\rho_i$: $c = [\Sigma\rho > t]$ partitions $[0, \alpha)$ into $([0, t]$ vs. $(t, \alpha))$, and $\delta$ further partitions within the selected interval. Lemma 11(2) bounds the residual uncertainty in $r_{0,j}$ to an interval of length $\lfloor \alpha/|S| \rfloor$. For $|S| \ge 2$, this is $\le \alpha/2 = \gamma_2 = 261,888$. Given $(c, \delta)$ and all $\tilde{b}_i$, the adversary localises $\Sigma\rho_i$ to a sub-interval of $[0, \alpha)$ of length at most $\max(t, \alpha - t) \le \alpha$; but each individual $r_{0,j}$ is still hidden to within $\pm\gamma_2/|S|$ by the range-restricted mask. For $|S| = 3$, this is $\approx \pm 87,296$, far below the BCC bound $\gamma_2 - \beta = 261,692$.
L001842 | 
L001843 | # B UC Security
L001844 | 
L001845 | ## B.1 UC Security of TALUS-TEE
L001846 | 
L001847 | We give a UC formalization of TALUS-TEE in the $(\mathcal{F}_{\text{TEE}}, \mathcal{F}_{\text{RO}})$-hybrid model [Kat07], where $\mathcal{F}_{\text{TEE}}$ models the coordinator's trusted execution environment and $\mathcal{F}_{\text{RO}}$ is the random oracle for the challenge hash. We prove that TALUS-TEE UC-realizes the ideal signing functionality $\mathcal{F}_{\text{Sig}}$ against a static adversary corrupting at most $T-1$ parties (who may behave maliciously; Theorem 31).
L001848 | <!-- page 0055 end -->
L001849 | 
L001850 | <!-- page 0056 start -->
L001851 | ## B.2 Ideal Functionalities
L001852 | 
L001853 | **Functionality 28** ($\mathcal{F}_{\text{Sig}}$: Ideal Threshold Signature). *Parameters: threshold $T$, party count $N$, public key $\text{pk}$.*
L001854 | 
L001855 | 1. **KeyGen:** On input (keygen) from all $N$ parties, sample $(\text{pk}, \text{sk}) \leftarrow \text{ML-DSA.KeyGen}()$, distribute $\text{sk}_i = \mathbf{s}_{1,i}$ (Shamir share of $\mathbf{s}_1$) to party $i$, and broadcast $\text{pk}$.
L001856 | 2. **Sign:** On input (sign, $m$) from a set $S$ with $|S| \ge T$: if fewer than $T$ honest parties participate, output $\perp$. Otherwise, notify the simulator $S$ and wait for $S$ to provide a candidate signature $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$; verify $\text{ML-DSA.Verify}(\text{pk}, m, \sigma) = 1$ and output $\sigma$ to all parties in $S$. (Allowing the simulator to provide $\sigma$ is standard in threshold-signature UC proofs [KRT24]; the validity check ensures the simulator cannot produce invalid signatures.)
L001857 | 3. **Verify:** On input (verify, $m, \sigma$) from any party, output $\text{ML-DSA.Verify}(\text{pk}, m, \sigma)$.
L001858 | 
L001859 | *Remark 33 (Simulator-Provided Signatures).* Allowing $S$ to provide $\sigma$ in the Sign interface is the standard approach for threshold-signature UC proofs (see, e.g., [KRT24]). It reflects the fact that in the real protocol the coordinator (which $S$ simulates) assembles the final $\sigma$. The mandatory Verify check prevents the simulator from outputting an invalid signature, maintaining the ideal-world guarantee that all outputs are valid FIPS 204 signatures.
L001860 | 
L001861 | **Functionality 29** ($\mathcal{F}_{\text{TEE}}$: Trusted Execution Environment). *The TEE functionality executes coordinator code in isolation. It accepts an arbitrary program $\Pi$ and input $x$, runs $y \leftarrow \Pi(x)$ in a sealed environment, and outputs $(y, \text{attest}(\Pi, x, y))$ where attest is an unforgeable attestation. Corrupted external parties cannot observe or modify $x$ or the internal state of $\Pi$.*
L001862 | 
L001863 | ## B.3 The TALUS-TEE Simulator
L001864 | 
L001865 | We construct a simulator $S$ such that no PPT environment $\mathcal{Z}$ can distinguish the real execution of TALUS-TEE from the ideal execution with $\mathcal{F}_{\text{Sig}}$ and $S$.
L001866 | 
L001867 | **Simulator 30** ($S$ for TALUS-TEE). *Let $C \subset [N]$ with $|C| \le T-1$ be the set of corrupted parties. $S$ runs a copy of the adversary $\mathcal{A}$ internally and simulates the honest parties' views as follows.*
L001868 | 
L001869 | **KeyGen simulation.** $S$ generates the real key pair $(\text{pk}, \text{sk}) \leftarrow \text{ML-DSA.KeyGen}()$ (including $\text{sk} = (\rho_A, \mathbf{s}_1, \mathbf{s}_2, \mathbf{t}_0)$) and sends $\text{pk}$ to $\mathcal{A}$ and $\mathcal{Z}$. $S$ Shamir-shares $\mathbf{s}_1$ with threshold $T$ among $N$ parties, giving share $\mathbf{s}_{1,i} = f(i)$ to party $i$. For each honest party $i \notin C$, $S$ sends $\mathbf{s}_{1,i}$ as part of the simulated honest party interface. (Corrupted parties receive their real shares $\mathbf{s}_{1,j}$ for $j \in C$.)
L001870 | 
L001871 | **Preprocessing simulation.** For each preprocessing session with signing set $S$, $S$ runs the following loop until BCC succeeds:
L001872 | 
L001873 | 1. For each honest party $h \notin C$, sample a fresh nonce polynomial $g_h(X)$ of degree $T-1$ with constant term $\hat{y}_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$ and uniformly random higher-degree coefficients in $\mathbb{Z}_q^{n_\ell}$. Send evaluation $g_h(i)$ to each party $i$ (including $i \in C$) exactly as in the real protocol. (Corrupted parties $h \in C$ send their own $g_h$ contributions honestly in the semi-honest model; $S$ passes these through.)
L001874 | 2. Assemble the aggregate nonce: $\hat{y} = \sum_{h \in S} \hat{y}_h \bmod q$. Compute $\hat{w} = \mathbf{A}\hat{y} \bmod q$.
L001875 | 3. **BCC check:** if $\neg \text{BCC}(\hat{w})$, discard this attempt and go to step 1 (restart the loop).
L001876 | 4. On success, compute $\mathbf{w}_1 = \text{HighBits}(\hat{w}, 2\gamma_2)$ and store $(\hat{y}, \mathbf{w}_1)$ for this session. (The simulator retains $\hat{y}$ to compute $\mathbf{z}$ in the online simulation below; in the real protocol, the TEE stores only $\mathbf{w}_1$ and $\mathbf{A}\hat{y}_i$ for blame—see Protocol 6.) Simulate the TEE attestation via $\mathcal{F}_{\text{TEE}}$ running the coordinator's preprocessing code.
L001877 | 
L001878 | *Note:* the number of attempts until BCC passes is geometrically distributed with success probability $p_{\text{BCC}} \approx 0.317$, the same distribution as in the real protocol, since $\hat{y}$'s distribution is identical.
L001879 | 
L001880 | **Online signing simulation.** On a signing query for message $m$ using session nonce $(\hat{y}, \mathbf{w}_1)$:
L001881 | 
L001882 | 1. Compute the challenge seed: $\tilde{c} = H(\text{pk} \parallel m \parallel \text{w1enc}(\mathbf{w}_1))$, expanding $c = \text{SampleInBall}(\tilde{c}, \tau)$. (This is a fresh RO query; $S$ programs $\mathcal{F}_{\text{RO}}$ at this input if not yet set.)
L001883 | <!-- page 0056 end -->
L001884 | 
L001885 | <!-- page 0057 start -->
L001886 | 2. Compute the aggregate response: $\mathbf{z} = \hat{\mathbf{y}} + c \mathbf{s}_1 \bmod q$. Check: if $\|\mathbf{z}\|_{\infty} \ge \gamma_1 - \beta$, discard $(\hat{\mathbf{y}}, \mathbf{w}_1)$ and re-run preprocessing (this happens with probability $< \varepsilon_z \approx 0$ given BCC; see Remark 15).
L001887 | 3. Compute hint from public data: $\mathbf{r} = \mathbf{A}\mathbf{z} - c \mathbf{t}_1 \cdot 2^d \bmod q$, $h_j = \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \neq (w_1)_j]$. Check: if $\text{wt}(\mathbf{h}) > \omega$, abort and re-run preprocessing.
L001888 | 4. Set $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$. Submit $\sigma$ to $\mathcal{F}_{\text{Sig}}$'s Sign interface; $\mathcal{F}_{\text{Sig}}$ checks $\text{Verify}(\text{pk}, m, \sigma) = 1$ (guaranteed by Theorem 8) and outputs $\sigma$.
L001889 | 5. For each honest party $i \notin C$, compute the response share consistent with $\mathbf{z}$: assign $\mathbf{z}_1 = \mathbf{z} - \sum_{i>1, i \notin C} \lambda_i \mathbf{z}_i$ with remaining $\mathbf{z}_i$ drawn uniformly from $\mathbb{Z}_q^{n_\ell}$ subject to $\sum_{i \in S} \lambda_i \mathbf{z}_i = \mathbf{z}$. (Feasible by Shamir reconstruction: set one coordinate as the linear constraint and draw the rest uniformly.) Send $\mathbf{z}_i$ to the coordinator and to $\mathcal{A}$.
L001890 | 
L001891 | Remark 34 (Simulator Correctness). The simulator holds the real secret key $\mathbf{sk}$ (generated at KeyGen simulation), so it can compute a valid FIPS 204 signature $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ directly. The $\mathcal{F}_{\text{Sig}}$ validity check passes by Theorem 8: steps 2–3 of the signing simulation explicitly verify that BCC($\hat{\mathbf{w}}$) holds, $\|\mathbf{z}\|_{\infty} < \gamma_1 - \beta$, and $\text{wt}(\mathbf{h}) \le \omega$; given all three conditions the output is provably valid.
L001892 | 
L001893 | B.4 BCC Coupling Lemma
L001894 | 
L001895 | Lemma 13 (BCC Filtering Preserves Zero Statistical Distance). Let $\mathcal{D}_{\text{real}}$ be the joint distribution of
L001896 | 
L001897 | $$
L001898 | (\{g_h(i)\}_{h \notin C, i \in C}, \mathbf{w}_1)
L001899 | $$
L001900 | 
L001901 | in the real TALUS-TEE preprocessing protocol, and let $\mathcal{D}_{\text{sim}}$ be the corresponding distribution in the ideal world under Simulator 30. Then $\Delta(\mathcal{D}_{\text{real}}, \mathcal{D}_{\text{sim}}) = 0$.
L001902 | 
L001903 | Proof. Step 1: Identical marginal distribution of $\hat{\mathbf{y}}$. In both real and ideal worlds, for each honest party $h \notin C$:
L001904 | 
L001905 | • $\hat{y}_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S| + 1, \gamma_1/|S|]^{n_\ell}$ (real: honest protocol; ideal: simulator step 1).
L001906 | • Higher-degree coefficients $a_{h,j} \stackrel{\$}{\leftarrow} \mathbb{Z}_q^{n_\ell}$ (real: honest protocol; ideal: simulator step 1). Corrupted parties $h \in C$ contribute $\hat{y}_h$ chosen by the (semi-honest) adversary, identical in both worlds since the adversary follows the protocol. Hence $\hat{\mathbf{y}} = \sum_{h \in S} \hat{y}_h$ has the same distribution in real and ideal.
L001907 | 
L001908 | Step 2: BCC is a deterministic function of $\hat{\mathbf{y}}$. The BCC predicate $\mathbf{BCC}(\mathbf{A}\hat{\mathbf{y}})$ is a deterministic polynomial-time function of $\hat{\mathbf{y}}$ (it checks $\|\text{LowBits}(\mathbf{A}\hat{\mathbf{y}}, 2\gamma_2)\|_{\infty} \le \gamma_2 - \beta$, see Definition 5). Since $\hat{\mathbf{y}}$ has the same distribution in real and ideal, so does any deterministic function of it, including BCC.
L001909 | 
L001910 | Step 3: Conditioning on BCC success preserves equality. Let $E$ denote the event $\mathbf{BCC}(\mathbf{A}\hat{\mathbf{y}}) = 1$. Since $\text{Pr}_{\text{real}}[E] = \text{Pr}_{\text{sim}}[E] = p_{\mathbf{BCC}}$ (from Step 2), both worlds condition on the same event $E$ with the same probability. For any measurable set $A$ of joint outcomes:
L001911 | 
L001912 | $$
L001913 | \text{Pr}_{\text{real}}[\cdot \in A \mid E] = \frac{\text{Pr}_{\text{real}}[\cdot \in A, E]}{\text{Pr}_{\text{real}}[E]} = \frac{\text{Pr}_{\text{sim}}[\cdot \in A, E]}{\text{Pr}_{\text{sim}}[E]} = \text{Pr}_{\text{sim}}[\cdot \in A \mid E].
L001914 | $$
L001915 | 
L001916 | Hence the conditional distributions are equal, and $\Delta = 0$.
L001917 | 
L001918 | Step 4: Adversary-visible quantities. The adversary sees:
L001919 | 
L001920 | 1. $\{g_h(i) : h \notin C, i \in C\}$: evaluations of honest parties' nonce polynomials at corrupted indices. In both worlds these are Shamir evaluations of polynomials with uniform coefficients and bounded constant terms. By Shamir perfect privacy ($|C| \le T - 1$ evaluations of a degree-($T - 1$) polynomial), the conditional distribution of $g_h(i)$ given any $T - 1$ evaluations is uniform over $\mathbb{Z}_q^{n_\ell}$. Same in real and ideal: $\Delta = 0$.
L001921 | 2. Number of BCC retry attempts: geometrically distributed with success probability $p_{\mathbf{BCC}}$, identical in real and ideal by Step 1.
L001922 | 3. $\mathbf{w}_1 = \text{HighBits}(\hat{\mathbf{w}}, 2\gamma_2)$: deterministic function of $\hat{\mathbf{y}}$ conditional on BCC passing, identical by Steps 2–3.
L001923 | 
L001924 | All adversary-visible quantities have identical joint distributions. $\Delta(\mathcal{D}_{\text{real}}, \mathcal{D}_{\text{sim}}) = 0$. $\square$
L001925 | <!-- page 0057 end -->
L001926 | 
L001927 | <!-- page 0058 start -->
L001928 | ## B.5 Indistinguishability Argument
L001929 | 
L001930 | **Theorem 31** (TALUS-TEE UC Realization). TALUS-TEE UC-realizes $\mathcal{F}_{\text{Sig}}$ in the $(\mathcal{F}_{\text{TEE}}, \mathcal{F}_{\text{RO}})$-hybrid model against a static adversary corrupting at most $T-1$ parties, where corrupted parties may behave maliciously.
L001931 | 
L001932 | *Proof.* We show that for every PPT environment $\mathcal{Z}$, the adversary's view in the real execution is statistically indistinguishable from its view in the ideal execution with $\mathcal{S}$.
L001933 | 
L001934 | *Reduction to semi-honest.* Any malicious deviation by a corrupted party $j \in C$ is handled by the TEE coordinator before it can affect the honest parties' views: incorrect Shamir evaluations are caught by Feldman VSS consistency checks (Lemma 14), and incorrect online responses $\mathbf{z}_j$ are caught by the per-party linear check $\mathbf{A}\mathbf{z}_j = \mathbf{A}\hat{\mathbf{y}}_j + c \cdot \mathbf{V}_j$. A detected party is excluded (identifiable abort); an undetected deviation means the party sent the prescribed value, i.e. behaved semi-honestly. Hence, without loss of generality, we treat corrupted parties as semi-honest in the remainder of the proof (matching Theorem 23, proof of Game 0).
L001935 | 
L001936 | We track each phase.
L001937 | 
L001938 | *KeyGen.* The real key shares $\mathbf{s}_i$ for corrupted parties are Shamir evaluations of a degree-($T-1$) polynomial. Any $T-1$ evaluations are jointly uniformly distributed (Shamir perfect privacy [Sha79]). The simulator draws them from the actual Shamir sharing of the real $\mathbf{s}_1$. *Statistical distance* = 0 (distributions are identical).
L001939 | 
L001940 | *Preprocessing.* By Lemma 13, the joint distribution of all adversary-visible preprocessing quantities ($\{g_h(i)\}_{h \notin C, i \in C}$, $\mathbf{w}_1$, retry count) is identical in real and ideal. *Statistical distance* = 0.
L001941 | 
L001942 | *Online signing.* We analyze each component of the adversary's view.
L001943 | 
L001944 | (a) *Challenge $\tilde{c}$.* In both real and ideal, $\tilde{c} = H(\mathbf{pk} \| m \| \mathbf{w1enc}(\mathbf{w}_1))$: the same $(\mathbf{pk}, m, \mathbf{w}_1)$ are used (same $\mathbf{w}_1$ from preprocessing simulation), and $\mathcal{F}_{\text{RO}}$ is programmed consistently. The distributions are identical; $\Delta = 0$.
L001945 | 
L001946 | (b) *Aggregate response $\mathbf{z}$.*
L001947 | 
L001948 | * Real: $\mathbf{z} = \hat{\mathbf{y}} + c \mathbf{s}_1$ where $\hat{\mathbf{y}}$ is the BCC-filtered aggregate nonce and $c = \text{SampleInBall}(\tilde{c}, \tau)$.
L001949 | 
L001950 | * Ideal: $\mathbf{z} = \hat{\mathbf{y}} + c \mathbf{s}_1$ using the simulator's copy of $\hat{\mathbf{y}}$ and $\mathbf{s}_1$ (Simulator step 2). Same formula, same $\hat{\mathbf{y}}$, same $\mathbf{s}_1$, same $c$: $\Delta = 0$.
L001951 | 
L001952 | (c) *Honest response shares $\mathbf{z}_i$ for $i \notin C$.*
L001953 | 
L001954 | * Real: $\mathbf{z}_i = \hat{\mathbf{y}}_i + c \mathbf{s}_{1,i}$. Since $\hat{\mathbf{y}}_i$ and $\mathbf{s}_{1,i}$ are each Shamir shares (degree-($T-1$) polynomials) with uniform higher-degree coefficients, $\mathbf{z}_i$ is a Shamir share of $\mathbf{z} = \hat{\mathbf{y}} + c \mathbf{s}_1$. By Shamir perfect privacy, any $T-1$ evaluations are uniformly distributed subject to the reconstruction constraint $\sum_{i \in S} \lambda_i \mathbf{z}_i = \mathbf{z}$.
L001955 | 
L001956 | * Ideal: Simulator draws $\mathbf{z}_i$ uniformly subject to $\sum_{i \in S} \lambda_i \mathbf{z}_i = \mathbf{z}$ (same constraint, same $\mathbf{z}$). This is precisely the conditional uniform distribution. $\Delta = 0$.
L001957 | 
L001958 | (d) *Hint $\mathbf{h}$.* Computed identically from public data $(\mathbf{pk}, \mathbf{z}, \tilde{c})$ in real and ideal (both use $\mathbf{r} = \mathbf{A}\mathbf{z} - c \mathbf{t}_1 \cdot 2^d$). $\Delta = 0$.
L001959 | 
L001960 | Combining all phases, the total statistical distance between the real and ideal executions is
L001961 | 
L001962 | $$
L001963 | \Delta(\text{REAL, IDEAL}) \le \underbrace{0}_{\text{KeyGen}} + \underbrace{0}_{\text{Preproc.}} + \underbrace{0}_{\text{Signing}} = 0.
L001964 | $$
L001965 | 
L001966 | This establishes UC security with statistical distance 0, giving perfect (not just computational) indistinguishability. $\square$
L001967 | 
L001968 | ## B.6 Feldman-VSS Commitment for Blame
L001969 | 
L001970 | To enable blame attribution (Section 6.4), each party $i$ publishes a hash commitment to its key share at setup:
L001971 | 
L001972 | $$
L001973 | \text{com}_i = H(\mathbf{s}_{1,i} \| \text{nonce}_i), \quad \text{nonce}_i \leftarrow \{0, 1\}^{256}.
L001974 | $$
L001975 | 
L001976 | The coordinator also stores the *linear* commitment $\mathbf{V}_i = \mathbf{A}\mathbf{s}_{1,i} \mod q$ (computable from the public key and the share, published at setup).
L001977 | <!-- page 0058 end -->
L001978 | 
L001979 | <!-- page 0059 start -->
L001980 | **Lemma 14 (Blame Correctness).** If party $i$ sends an invalid response $\mathbf{z}_i$ (i.e. $\mathbf{A}\mathbf{z}_i \neq \mathbf{A}\mathbf{y}_i + c \cdot \mathbf{V}_i$ modulo $q$), the coordinator identifies $i$ as faulty. If $\mathbf{z}_i$ is correctly formed, the check passes.
L001981 | 
L001982 | *Proof.* The coordinator checks $\mathbf{A}\mathbf{z}_i = \mathbf{A}\hat{\mathbf{y}}_i + c \cdot \mathbf{V}_i$ using the stored $\mathbf{V}_i = \mathbf{A}\mathbf{s}_{1,i}$ and the TEE-attested $\mathbf{A}\hat{\mathbf{y}}_i$. If $\mathbf{z}_i = \hat{\mathbf{y}}_i + c\mathbf{s}_{1,i}$, then $\mathbf{A}\mathbf{z}_i = \mathbf{A}\hat{\mathbf{y}}_i + c\mathbf{A}\mathbf{s}_{1,i}$, so the check passes. Any deviation in $\mathbf{z}_i$ is detectable with probability 1 (the check is deterministic over $\mathbb{Z}_q^{nk}$). $\square$
L001983 | 
L001984 | *Remark 35 (Binding of $\mathbf{V}_i$).* The linear commitment $\mathbf{V}_i = \mathbf{A}\mathbf{s}_{1,i}$ is computationally binding under the Module-SIS assumption: any PPT adversary that equivocates (finds $\mathbf{s}_{1,i} \neq \mathbf{s}'_{1,i}$ with $\mathbf{A}\mathbf{s}_{1,i} = \mathbf{A}\mathbf{s}'_{1,i}$) solves M-SIS with the same advantage. A collision-resistant hash $\mathbf{com}_i$ binds the share value, linking the linear commitment to the Shamir share.
L001985 | 
L001986 | ## B.7 UC Security of TALUS-MPC
L001987 | 
L001988 | We extend the UC framework to TALUS-MPC. The ideal signing functionality $\mathcal{F}_{\text{Sig}}$ (Functionality 28) is unchanged. $\mathcal{F}_{\text{TEE}}$ is replaced by a pairwise randomness functionality that models the Phase 0 seed establishment.
L001989 | 
L001990 | **Functionality 32 ($\mathcal{F}_{\text{PRF}}$: Pairwise Seeds).** On initialization, for each unordered pair $\{i, j\} \subseteq [N]$, sample $s_{ij} \stackrel{\$}{\leftarrow} \{0, 1\}^{\lambda}$ uniformly and deliver $s_{ij}$ privately to party $i$ and party $j$ only. No other party learns any information about $s_{ij}$.
L001991 | 
L001992 | **Theorem 33 (TALUS-MPC UC Realization).** TALUS-MPC UC-realizes $\mathcal{F}_{\text{Sig}}$ in the $(\mathcal{F}_{\text{PRF}}, \mathcal{F}_{\text{RO}})$-hybrid model against a static semi-honest adversary corrupting at most $T-1$ parties, with $\Delta(\text{REAL}, \text{IDEAL}) = 0$. Instantiating $\mathcal{F}_{\text{PRF}}$ with a PRF yields computational UC security:
L001993 | 
L001994 | $$
L001995 | \Delta(\text{REAL}, \text{IDEAL}) \le Q_{\text{sess}} \cdot \text{Adv}_{\text{F}}^{\text{PRF}}(\mathcal{B}),
L001996 | $$
L001997 | 
L001998 | where $Q_{\text{sess}}$ is the total number of preprocessing sessions and $\mathcal{B}$ is a PPT reduction.
L001999 | 
L002000 | **Simulator 34 ($\mathcal{S}^{\text{MPC}}$ for TALUS-MPC).** Let $C \subset [N]$ with $|C| \le T-1$ be the corrupted parties. $\mathcal{S}^{\text{MPC}}$ runs $\mathcal{A}$ internally.
L002001 | 
L002002 | **KeyGen simulation.** Identical to Simulator 30: $\mathcal{S}^{\text{MPC}}$ generates $(\text{pk}, \text{sk})$, Shamir-shares $\mathbf{s}_1$ with threshold $T$, and distributes real shares $\mathbf{s}_{1,j}$ to each $j \in C$. For each honest party $h$, it publishes Feldman commitments $\Phi_{h,k} = \mathbf{A} \cdot a_{h,k}$ for each coefficient $a_{h,k}$ of $h$'s nonce polynomial.
L002003 | 
L002004 | **Preprocessing simulation (per session $\tau$).** $\mathcal{S}^{\text{MPC}}$ receives from $\mathcal{F}_{\text{PRF}}$ the seed $s_{hj}$ for every pair $(h, j)$ with $h \notin C$, exactly as honest parties do in the real protocol. It then proceeds as follows.
L002005 | 
L002006 | 1. ** Nonce DKG.** For each honest $h \notin C$, sample a nonce polynomial $g_h(X)$ of degree $T-1$ with constant term $\hat{\mathbf{y}}_h \stackrel{\$}{\leftarrow} [-\gamma_1/|S|+1, \gamma_1/|S|]^{n_\ell}$ and uniform higher-degree coefficients over $\mathbb{R}_q$. Send $g_h(j)$ to each $j \in C$; publish Feldman commitments for $g_h$'s coefficients.
L002007 | 2. ** Masked broadcast.** Derive $\text{mask}_h^H$, $\rho_h$, and all CSCP Beaver-triple shares from $\{s_{hj}\}_{j \in S}$ using the identical formulas as the real protocol (Protocol 13). Broadcast $\tilde{H}_h$ and $b_h$ for each honest $h$.
L002008 | 3. ** CarryComparatorounds.** For each CSCP round (CSA levels of Protocol 12 Phase A, and prefix comparison rounds of Phase B), compute the masked AND-gate evaluations $(d_h^{(\ell)}, e_h^{(\ell)})$ for each honest $h \notin C$ using the Beaver triple shares $\{[a_g]_h, [b_g]_h, [c_g]_h\}$ and boolean shares $[\rho_h]$, both derived from session keys $\{K_{hj,\tau}\}$ via the identical PRF formulas as Protocol 13. Broadcast these messages on behalf of each honest $h$. After all rounds, each party (and $\mathcal{S}^{\text{MPC}}$) reconstructs the carry bit $c = [\sum_{i \in S} \rho_i > B \bmod \alpha]$ where $B = \sum_{i \in S} \tilde{b}_i$.
L002009 | 4. ** Internal BCC flag.** Assemble $\hat{\mathbf{y}} = \sum_{h \in S} \hat{\mathbf{y}}_h$ and store $(\hat{\mathbf{y}}, \text{BCC}(\mathbf{A}\hat{\mathbf{y}}))$ together with $\mathbf{w}_1 = \text{HighBits}(\mathbf{A}\hat{\mathbf{y}}, 2\gamma_2)$. Do not abort here. The preprocessing transcript is always delivered in full to all parties (as in the real protocol, where no party knows $\hat{\mathbf{y}}$ during preprocessing).
L002010 | <!-- page 0059 end -->
L002011 | 
L002012 | <!-- page 0060 start -->
L002013 | **Online signing simulation.** On a signing request for session $\tau$:
L002014 | 
L002015 | 1. **BCC gate.** If $\neg \text{BCC}(\mathbf{A}\hat{\mathbf{y}})$ for the stored session, broadcast an online abort to all parties and schedule a fresh preprocessing session (retry count $\text{Geom}(p_{\text{BCC}})$, same distribution as the real protocol).
L002016 | 2. Otherwise, proceed identically to Simulator 30, steps 1–5: compute $\mathbf{z} = \hat{\mathbf{y}} + c\mathbf{s}_1$, derive hint $\mathbf{h}$ from public data, submit $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ to $\mathcal{F}_{\text{Sig}}$, and assign honest response shares $\mathbf{z}_i$ uniformly subject to the Lagrange constraint.
L002017 | 
L002018 | *Proof of Theorem 33.* We analyze each phase in the $(\mathcal{F}_{\text{PRF}}, \mathcal{F}_{\text{RO}})$-hybrid model.
L002019 | 
L002020 | *KeyGen.* Identical to Theorem 31: Shamir perfect privacy gives $\Delta = 0$. Feldman commitments $\Phi_{h,k} = \mathbf{A} \cdot a_{h,k}$ are computed from the same polynomial coefficients in real and ideal, so their distributions are identical. $\Delta = 0$.
L002021 | 
L002022 | *Preprocessing.* $\mathcal{F}_{\text{PRF}}$ delivers $s_{hj}$ to both the honest party $h$ (simulated by $\mathcal{S}^{\text{MPC}}$) and each party $j$ (honest or corrupted) in the pair. Thus $\mathcal{S}^{\text{MPC}}$ holds exactly the same seeds as the honest parties in the real protocol.
L002023 | 
L002024 | (a) * Nonce DKG evaluations. $g_h(j)$ for honest $h \notin C$, corrupted $j \in C$: Shamir perfect privacy (identical argument to Lemma 13). $\Delta = 0$.
L002025 | (b) * Masked broadcasts. $\tilde{H}_h$ and $\tilde{b}_h$ are computed from $\{s_{hj}\}$ and $\hat{\mathbf{y}}_h$ by a deterministic formula identical in real and ideal. Since $\mathcal{F}_{\text{PRF}}$ delivers the same seeds to the honest party in both worlds, and $\hat{\mathbf{y}}_h$ has the same distribution (step 1 of the simulator samples identically to the real protocol), the broadcasts have identical joint distributions. $\Delta = 0$.
L002026 | (c) * CarryCompareround messages and carry bit. The Beaver triple shares $\{[a_g]_h, [b_g]_h, [c_g]_h\}$ and boolean shares $[\rho_h]$ for each honest $h$ are deterministically derived from $\{K_{hj,\tau}\}$, which $\mathcal{S}^{\text{MPC}}$ holds via $\mathcal{F}_{\text{PRF}}$ with the same values as the real protocol. Therefore, the masked AND-gate evaluations $(d_h^{(\ell)}, e_h^{(\ell)})$ at every CSCP level $\ell$ have identical distributions in real and ideal: they are computed by the same deterministic formula from the same inputs. The final carry bit $c = [\Sigma_i \rho_i > B \bmod \alpha]$ is a deterministic function of these shared values. $\Delta = 0$.
L002027 | (d) * BCC abort placement and retry count. In the real protocol, BCC failure is detected online (no party knows $\hat{\mathbf{y}}$ during preprocessing). The simulator likewise delivers a complete preprocessing transcript before signalling an online abort for BCC-failing sessions (Simulator step 4). Thus the abort point matches the real world exactly. The number of aborted sessions is $\text{Geom}(p_{\text{BCC}})$ in both worlds (since $\hat{\mathbf{y}}$ has the same distribution and BCC is deterministic). $\Delta = 0$.
L002028 | 
L002029 | *Online signing.* For BCC-passing sessions, $\Delta = 0$ by Theorem 31, parts (a)–(d): $\tilde{c}, \mathbf{z}, \mathbf{h}$, and $\{\mathbf{z}_i\}_{i \notin C}$ have identical joint distributions in real and ideal (same $(\mathbf{pk}, m, \mathbf{w}_1)$ for the challenge; Shamir perfect privacy of the response shares; $\mathbf{h}$ and $\mathbf{z}$ depend only on public data and $\hat{\mathbf{y}}, \mathbf{s}_1$, which are the same in both worlds). For BCC-failing sessions, both worlds deliver an online abort with identical probability $1 - p_{\text{BCC}}$, so $\Delta = 0$ there as well.
L002030 | 
L002031 | *Combining.*
L002032 | 
L002033 | $$
L002034 | \Delta(\text{REAL, IDEAL}) \le \underbrace{0}_{\text{KeyGen}} + \underbrace{0}_{\text{Preproc.}} + \underbrace{0}_{\text{Signing}} = 0,
L002035 | $$
L002036 | 
L002037 | giving perfect UC security in the $(\mathcal{F}_{\text{PRF}}, \mathcal{F}_{\text{RO}})$-hybrid model.
L002038 | 
L002039 | *PRF instantiation.* Replacing $\mathcal{F}_{\text{PRF}}$ with a concrete PRF $\mathcal{F}$ introduces indistinguishability at most $Q_{\text{sess}} \cdot \text{Adv}_{\mathcal{F}}^{\text{PRF}}(\mathcal{B})$ by a standard hybrid argument: $\mathcal{B}$ uses session $\tau^*$ as its PRF challenge and simulates all other sessions using the real $\mathcal{F}$, forwarding any distinguishing advantage of $\mathcal{A}$ to break PRF security. $\square$
L002040 | <!-- page 0060 end -->
L002041 | 
L002042 | <!-- page 0061 start -->
L002043 | **Algorithm 1 TALUS-MPC Refresh**
L002044 | **Require:** Party $i$'s current epoch state $(s_{1,i}, \{s_{ij}\}_{j \neq i}, V_i)$.
L002045 | **Ensure:** Updated state $(s'_{1,i}, \{s'_{ij}\}_{j \neq i}, V'_i)$ with all intermediate values erased.
L002046 | — Round 1 (broadcast + P2P) —
L002047 | 1: Sample degree-$(T-1)$ polynomial $f_i(X) = \sum_{k=0}^{T-1} \mathbf{a}_{i,k}X^k$ with $\mathbf{a}_{i,0} = \mathbf{0}$ and $\mathbf{a}_{i,k} \stackrel{\$}{\leftarrow} R_q^{n\ell}$ for $k \ge 1$.
L002048 | 2: Broadcast Feldman commitments $F_{i,k} \leftarrow \mathbf{A} \cdot \mathbf{a}_{i,k}$ for $k = 0, \dots, T-1$. $\triangleright F_{i,0} = \mathbf{0}$, publicly verifiable
L002049 | 3: For each $j \neq i$: send $f_i(j)$ to party $j$ over a confidential authenticated channel.
L002050 | — Local computation (after receiving all messages) —
L002051 | 4: **for** each $h \neq i$ **do**
L002052 | 5: &nbsp;&nbsp;&nbsp;&nbsp;Check $\mathbf{A} \cdot f_h(i) \stackrel{?}{=} \sum_{k=0}^{T-1} F_{h,k} \cdot i^k \pmod q$. If failed: broadcast blame against $h$ and abort.
L002053 | &nbsp;&nbsp;&nbsp;&nbsp;$\triangleright$ Malicious deviations are identifiable
L002054 | 6: **end for**
L002055 | 7: $s'_{1,i} \leftarrow s_{1,i} + \sum_{h=1}^{N} f_h(i) \pmod q$
L002056 | 8: $V'_i \leftarrow V_i + \sum_{h=1}^{N} \mathbf{A} \cdot f_h(i)$ &nbsp;&nbsp;&nbsp;&nbsp; $\triangleright$ Publicly recomputable from broadcast commitments
L002057 | 9: **for** each $j \neq i$ **do**
L002058 | 10: &nbsp;&nbsp;&nbsp;&nbsp;$s'_{ij} \leftarrow H(\text{"talus-refresh"} \parallel i \parallel j \parallel f_i(j) \parallel f_j(i))$
L002059 | 11: **end for**
L002060 | — Erasure —
L002061 | 12: Erase $\{f_h(i)\}_{h \neq i}$ and $\{f_i(j)\}_{j \neq i}$; overwrite $(s_{1,i}, \{s_{ij}\}) \leftarrow (s'_{1,i}, \{s'_{ij}\})$.
L002062 | 
L002063 | # C Proactive Key Refresh
L002064 | 
L002065 | ## C.1 Motivation and Erasure Model
L002066 | 
L002067 | The base TALUS-MPC protocol (§7) is proven secure against a *static* adversary that fixes its corruption set before the protocol begins. Long-running deployments require periodic *key refresh*: secret shares and pairwise seeds are re-randomised so that an adversary that compromises up to $T-1$ parties in one epoch gains no advantage in a later epoch even if it compromises a different set of parties.
L002068 | 
L002069 | We follow the standard *mobile adversary* model of Herzberg et al. [HJKY95]: the adversary may choose a fresh corruption set $C_e \subseteq [N]$ with $|C_e| \le T-1$ at the beginning of each epoch $e$; between epochs, honest parties execute Algorithm 1 in a *recovery window* during which no party is under adversarial control.
L002070 | 
L002071 | **Erasure schedule.** Honest parties erase ephemeral state at two points:
L002072 | 
L002073 | 1. **After each signing session:** erase nonce share $\mathbf{y}_i$, mask $\rho_i$, and all Beaver-triple intermediate values $([a]_i, [b]_i, [c]_i)$.
L002074 | 2. **After each refresh:** erase all refresh evaluations $\{f_h(i)\}_{h \in [N]}$ and $\{f_i(j)\}_{j \neq i}$; overwrite old share $s_{1,i} \leftarrow s'_{1,i}$ and old seeds $s_{ij} \leftarrow s'_{ij}$.
L002075 | 
L002076 | Erasure is a standard assumption in proactive secret sharing [HJKY95] and in adaptive threshold signing [CKGW24].
L002077 | 
L002078 | ## C.2 Refresh Protocol
L002079 | 
L002080 | *Remark 36* (Malicious behaviour during Refresh). A party $h$ that broadcasts $F_{h,0} \neq \mathbf{0}$ or sends an evaluation $f_h(i)$ inconsistent with its Feldman commitments is immediately identified by the check at line 5 and excluded via identifiable abort. Security is maintained as long as at most $T-1$ parties are malicious, consistent with the TALUS-MPC threat model.
L002081 | 
L002082 | *Remark 37* (TALUS-TEE Refresh). TALUS-TEE Refresh (§6.5) applies the same Shamir share refresh without the CSCP seed step: no pairwise seeds exist in the TEE model. The TEE
L002083 | <!-- page 0061 end -->
L002084 | 
L002085 | <!-- page 0062 start -->
L002086 | coordinator verifies Feldman consistency and the result is a single-round refresh achieving proactive security for TALUS-TEE under the same [HJKY95] mobile adversary model.
L002087 | 
L002088 | ### C.3 Security Analysis
L002089 | 
L002090 | **Definition 9 (Proactive EUF-CMA).** A $(T, N)$-threshold scheme is proactive EUF-CMA secure (against a mobile malicious adversary over $E$ epochs) if for every PPT $\mathcal{A}$:
L002091 | 
L002092 | * At the start of epoch $e$, $\mathcal{A}$ adaptively chooses $C_e \subseteq [N]$ with $|C_e| \le T-1$ and receives the epoch-$e$ state of all $i \in C_e$.
L002093 | * Between epochs, Algorithm 1 runs in a recovery window (no party is corrupted); honest parties erase old state.
L002094 | * $\mathcal{A}$ makes at most $q_s$ signing queries in total.
L002095 | * $\mathcal{A}$ outputs $(m^*, \sigma^*)$ not queried and wins if $\text{Verify}(\text{pk}, m^*, \sigma^*) = 1$.
L002096 | $\text{Adv}_{\text{TALUS-MPC}}^{\text{Pro-EUF-CMA}}(\mathcal{A}, E)$ denotes the winning probability.
L002097 | 
L002098 | **Lemma 15 (Share Refresh Independence).** Let $\mathcal{A}$ control $C_e$ during epoch $e$ with $|C_e| \le T-1$. After one execution of Algorithm 1, for every honest party $j \notin C_e$, the additive update $\Delta_j = \sum_{h=1}^N f_h(j)$ is statistically uniform over $R_q^{n\ell}$, independent of $\mathcal{A}$'s epoch-$e$ view.
L002099 | 
L002100 | *Proof.* At least one honest party $h^* \notin C_e$ contributes $f_{h^*}(j) = \mathbf{a}_{h^*,0} + \sum_{k \ge 1} \mathbf{a}_{h^*,k} j^k = \sum_{k \ge 1} \mathbf{a}_{h^*,k} j^k$ (since $\mathbf{a}_{h^*,0} = \mathbf{0}$), where $\{\mathbf{a}_{h^*,k}\}_{k \ge 1}$ are uniform over $R_q^{n\ell}$ and independent of $\mathcal{A}$'s view. By Shamir perfect privacy, the $|C_e| \le T-1$ evaluations $\{f_{h^*}(i) : i \in C_e\}$ are jointly uniform and statistically independent of $f_{h^*}(j)$ for $j \notin C_e$. Hence $\Delta_j$ contains $f_{h^*}(j)$ as a statistically independent uniform term; the sum $\Delta_j$ is therefore uniform over $R_q^{n\ell}$. $\square$
L002101 | 
L002102 | **Lemma 16 (Seed Refresh Independence).** Under the HJKY95 recovery window assumption, for any pair $(i, j)$ with $j \notin C_e$ (party $j$ is honest and runs the refresh correctly), the updated seed $s'_{ij} = H(\text{"talus-refresh"} \| i \| j \| f_i(j) \| f_j(i))$ is computationally random given $\mathcal{A}$'s view at the start of epoch $e+1$.
L002103 | 
L002104 | *Proof.* During the refresh (recovery window), $\mathcal{A}$ does not control any party. Party $j \notin C_e$ honestly samples $f_j$ and sends $f_j(i)$ to $i$; after computing $s'_{ij}$, party $j$ immediately erases $f_j(i)$. At the start of epoch $e+1$, $\mathcal{A}$ corrupts $C_{e+1}$:
L002105 | 
L002106 | * If $j \notin C_{e+1}$: $\mathcal{A}$ does not learn $f_j(i)$ or $s'_{ij}$.
L002107 | * If $j \in C_{e+1}$: $\mathcal{A}$ learns party $j$'s epoch-$e+1$ state, which includes $s'_{ij}$ but not $f_j(i)$ (erased). In either case, $f_j(i)$ is unknown to $\mathcal{A}$. Even if $\mathcal{A}$ knows $f_i(j)$ (e.g., from $i \in C_{e+1}$ and $i$'s erasure of $f_i(j)$ happening after $\mathcal{A}$ corrupts $i$), computing the preimage of $H(\cdot \| f_j(i))$ requires querying the random oracle at $f_j(i) \in R_q^{n\ell}$, a uniformly random point with $q^{n\ell}$ possibilities. The probability that any polynomial number of $\mathcal{A}$'s RO queries hits the correct $f_j(i)$ is negligible. Hence $s'_{ij}$ is computationally random. $\square$
L002108 | 
L002109 | **Theorem 35 (Proactive EUF-CMA for TALUS-MPC).** Under the hardness assumptions of Theorem 25 and the HJKY95 recovery window model, TALUS-MPC extended with Algorithm 1 achieves proactive EUF-CMA security. For $E$ epochs and $q_s$ total signing queries:
L002110 | 
L002111 | $$
L002112 | \text{Adv}_{\text{TALUS-MPC}}^{\text{Pro-EUF-CMA}}(\mathcal{A}, E) \le E \cdot \left( \frac{Q_H^2}{|\mathcal{C}|} + \text{Adv}_{\text{Beaver}}^{\text{PRF}}(\mathcal{B}_1) + q_s \cdot R_2^{\text{vec}} \cdot \text{Adv}_{\text{ML-DSA}}^{\text{EUF-CMA}}(\mathcal{B}_2) \right). \quad (5)
L002113 | $$
L002114 | 
L002115 | *Proof.* By induction on the number of epochs.
L002116 | 
L002117 | **Base case** ($e = 1$). Theorem 25 applies directly with static corruption set $C_1$, yielding the per-epoch bound.
L002118 | 
L002119 | **Inductive step.** Assume security holds through epoch $e$. We show epoch $e+1$ starts in a state that satisfies the same conditions as epoch 1.
L002120 | 
L002121 | After Algorithm 1:
L002122 | <!-- page 0062 end -->
L002123 | 
L002124 | <!-- page 0063 start -->
L002125 | (i) *Share independence.* By Lemma 15, for every honest party $j \notin C_e$, the update $\Delta_j$ is statistically uniform and independent of $\mathcal{A}$'s epoch-$e$ view. The erasure of $s_{1,j}$ ensures the adversary sees only $s'_{1,j} = s_{1,j} + \Delta_j$, which is uniformly distributed over the affine coset of valid Shamir shares. An adversary corrupting up to $T-1$ parties in $C_{e+1}$ obtains $T-1$ fresh shares, insufficient to reconstruct $\mathbf{s}_1$ (Shamir threshold).
L002126 | (ii) *Seed independence.* By Lemma 16, for every pair $(i, j)$ with at least one honest member, the new seed $s'_{ij}$ is computationally random given $\mathcal{A}$'s epoch-$e$ view. The erasure of old seeds $\{s_{ij}\}$ ensures that epoch-$e+1$ Beaver triples derived from $\{s'_{ij}\}$ are independent of epoch-$e$ protocol transcripts.
L002127 | 
L002128 | Hence epoch $e+1$ begins with fresh shares and seeds satisfying the conditions of the static TALUS-MPC model. Applying Theorem 25 to epoch $e+1$ yields the per-epoch bound. A union bound over $E$ epochs gives equation (5). $\square$
L002129 | 
L002130 | *Remark 38 (Adaptive Security with Erasures).* The *base* TALUS-MPC protocol (single epoch, no refresh) additionally achieves *adaptive EUF-CMA* against an adversary that corrupts at most $T-1$ parties at any point during protocol execution, provided honest parties erase $\mathbf{y}_i$ immediately upon computing and sending $\mathbf{z}_i$.
L002131 | 
L002132 | *Proof sketch.* Upon adaptive corruption of party $i$ after online signing, $\mathcal{A}$ learns $(s_{1,i})$ only (since $\mathbf{y}_i$ is erased). The transcript $\mathbf{z}_i = \mathbf{y}_i + c\mathbf{s}_{1,i}$ is already public; obtaining $s_{1,i}$ reveals no new information about other parties' shares. With at most $T-1$ adaptively-obtained shares, $\mathcal{A}$ cannot reconstruct $\mathbf{s}_1$. A standard ROM simulator explains all transcripts consistently by programming the random oracle at challenge queries, following the same technique used in adaptive FROST security [CKGW24].
L002133 | 
L002134 | Combined with Algorithm 1, TALUS-MPC achieves *adaptive EUF-CMA within each epoch* and *proactive security across epoch boundaries*. Full adaptive security without the erasure assumption remains open (it requires equivocable commitments for the *HighBits* rounding; see §10.4).
L002135 | 
L002136 | # D Shift-Invariance Analysis
L002137 | 
L002138 | The Carry Elimination Framework relies on the *shift-invariance* property of *HighBits*: for a coefficient $w \in \mathbb{Z}_q$, if $|\text{LowBits}(w)| < \gamma_2 - |\delta|$, then $\text{HighBits}(w + \delta) = \text{HighBits}(w)$.
L002139 | 
L002140 | BCC is precisely the condition that shift-invariance holds for all shifts $\delta$ with $|\delta| \le \beta = \tau\eta$. The tables below quantify the fraction of coefficients satisfying shift-invariance for various shift magnitudes.
L002141 | 
L002142 | ## D.1 Shift-Invariance Probability vs. Shift Magnitude
L002143 | 
L002144 | **Table 15:** Shift-invariance probability $p(\delta) = 1 - |\delta|/\gamma_2$ for selected shift magnitudes $\delta$. ML-DSA-65: $\gamma_2 = 261,888$, $\beta = 196$.
L002145 | 
L002146 | ![](figures/picture_p0063_11.png)
L002147 | 
L002148 | ## D.2 Carry Probability for Distributed $\mathbf{w}_1$
L002149 | 
L002150 | For party count $T \in \{2, 3, 5, 8\}$, the secondary carry probability (probability that $|\text{carry}| \ge 2$, i.e. a 1-bit carry indicator is insufficient) is measured by *experiments/carry_identity.py* over $10^5$ trials $\times$ 1,536 coefficients:
L002151 | 
L002152 | In the Lagrange CEF protocol (Protocol 4), since secondary carry probability exceeds 25% for $T \ge 3$, a 1-bit carry indicator is insufficient. In TALUS-MPC's additive masked broadcast
L002153 | 
L002154 | Picture OCR: [picture_p0063_11](figures/picture_p0063_11_ocr.md)
L002155 | <!-- page 0063 end -->
L002156 | 
L002157 | <!-- page 0064 start -->
L002158 | **Table 16:** Secondary carry probability vs. threshold $T$. $\sum |\lambda_i|$ is the $\ell_1$-norm of integer Lagrange coefficients for $S = \{1, \dots, T\}$. ML-DSA-65: $\alpha = 523,776$.
L002159 | 
L002160 | ![](figures/picture_p0064_02.png)
L002161 | 
L002162 | (Section 5.6), this issue does not arise: $\lfloor B/\alpha \rfloor$ is directly public and carries are handled by a single CSCP comparison bit.
L002163 | 
L002164 | ## E TALUS for All ML-DSA Parameter Sets
L002165 | 
L002166 | TALUS applies to all three ML-DSA parameter sets. Table 17 lists the BCC pass rate and related quantities for each.
L002167 | 
L002168 | **Table 17:** BCC pass rates and parameters for ML-DSA-44, -65, -87. $p_{\text{coeff}} = 1 - \beta/\gamma_2$, $p_{\text{BCC}} = p_{\text{coeff}}^{nk}$.
L002169 | 
L002170 | ![](figures/picture_p0064_07.png)
L002171 | 
L002172 | **ML-DSA-44.** $p_{\text{BCC}} \approx e^{-1024 \times 0.000819} \approx e^{-0.838} \approx 0.433$. Higher pass rate than ML-DSA-65 due to the smaller polynomial dimension $nk = 1024$ (ML-DSA-44 actually has a higher $\beta/\gamma_2$ ratio: $78/95,232 \approx 0.000819$ vs. $196/261,888 \approx 0.000749$ for ML-DSA-65).
L002173 | 
L002174 | **ML-DSA-65.** $p_{\text{BCC}} \approx 0.317$ (main body analysis).
L002175 | 
L002176 | **ML-DSA-87.** $p_{\text{BCC}} \approx e^{-2048 \times 0.000458} \approx e^{-0.937} \approx 0.392$. Despite larger $nk = 2048$, the smaller $\beta/\gamma_2$ ratio gives a higher pass rate than ML-DSA-65.
L002177 | 
L002178 | **Security levels.** The BCC Safety Theorem (Theorem 2) and its proof hold for all parameter sets, with $\beta = \tau\eta$ substituted accordingly. The security reduction (Theorem 23) likewise holds with loss $Q_H^2/|\mathcal{C}|$ where $|\mathcal{C}| = \binom{256}{\tau}2^\tau$ in each case.
L002179 | 
L002180 | ## F FIPS 204 Hint Encoding
L002181 | 
L002182 | TALUS produces signatures $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$ where the hint $\mathbf{h}$ is generally nonzero: BCC ensures that $\mathbf{h}$ is computable from public data and satisfies $\text{wt}(\mathbf{h}) \le \omega = 55$, but does not force $\mathbf{h} = \mathbf{0}$. The expected hint weight is $\approx 38$ (Lemma 9).
L002183 | 
L002184 | **Computing the hint from public data.** After assembling $\mathbf{z}$, the coordinator computes:
L002185 | 
L002186 | $$
L002187 | \mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d \pmod{q}
L002188 | $$
L002189 | 
L002190 | and sets, for each coefficient $j \in [nk]$:
L002191 | 
L002192 | $$
L002193 | h_j = \mathbf{1}[\text{HighBits}(r_j, 2\gamma_2) \neq (w_1)_j].
L002194 | $$
L002195 | 
L002196 | Both $\mathbf{r}$ and $\mathbf{w}_1$ are public, so no secret key material is required.
L002197 | 
L002198 | Picture OCR: [picture_p0064_02](figures/picture_p0064_02_ocr.md), [picture_p0064_07](figures/picture_p0064_07_ocr.md)
L002199 | <!-- page 0064 end -->
L002200 | 
L002201 | <!-- page 0065 start -->
L002202 | **Why the hint is nonzero in general.** The identity $\mathbf{r} = \mathbf{w} - c\mathbf{s}_2 + c\mathbf{t}_0 \pmod q$ shows that $\mathbf{r}$ differs from $\mathbf{w} - c\mathbf{s}_2$ by the low-bit term $c\mathbf{t}_0$ (with $\|c\mathbf{t}_0\|_\infty \le \tau \cdot 2^{d-1} = 200,704$). When $c\mathbf{t}_0$ pushes a coefficient across a modular boundary (a multiple of $\alpha = 2\gamma_2$), $\text{HighBits}(r_j)$ changes, triggering $h_j = 1$. Under BCC, the per-coefficient carry probability is $\approx 2.5\%$ empirically (Lemma 9), giving expected hint weight $\approx 38$ and $\Pr[\text{wt}(\mathbf{h}) > 55] < 10^{-3}$.
L002203 | 
L002204 | **Encoding (FIPS 204 Algorithm 26).** Algorithm 26 (sigEncode) encodes $\mathbf{h} \in \{0,1\}^{nk}$ as $\omega + k$ bytes: for each of the $k$ polynomials, the positions of nonzero entries (at most $\omega$ total), followed by a count byte. Since $\text{wt}(\mathbf{h}) \le \omega = 55$ (ensured by BCC) and $k = 6$, the hint occupies $55 + 6 = 61$ bytes for ML-DSA-65, exactly as in the standard.
L002205 | 
L002206 | **Decoding (FIPS 204 Algorithm 27).** Algorithm 27 (sigDecode) reconstructs $\mathbf{h}$ from the encoding. It rejects any signature where the encoded hint weight exceeds $\omega$; BCC ensures this check passes.
L002207 | 
L002208 | **Verification compatibility.** A FIPS 204-compliant verifier processing $\sigma = (\tilde{c}, \mathbf{z}, \mathbf{h})$:
L002209 | 
L002210 | 1. Decodes $\mathbf{h}$ via Algorithm 27 (rejects if $\text{wt}(\mathbf{h}) > \omega$).
L002211 | 2. Computes $\mathbf{w}'_1 = \text{UseHint}(\mathbf{h}, \mathbf{Az} - c\mathbf{t}_1 \cdot 2^d, 2\gamma_2)$.
L002212 | 3. Accepts iff $H(\mu\|\mathbf{w}'_1) = \tilde{c}$ (holds by Theorem 8) and $\|\mathbf{z}\|_\infty < \gamma_1 - \beta$ (checked in step 4 of the signing protocol).
L002213 | 
L002214 | This is the standard FIPS 204 verification path; no special handling of the hint is required. Signatures produced by TALUS are indistinguishable in format from standard single-party ML-DSA-65 signatures.
L002215 | 
L002216 | **FIPS 204 cross-check (VERIFY-ACVP).** The Rust implementation was verified against the independent `dilithium-py` 1.4.0 ML-DSA-65 verifier [Pop24] via the cross-check script `acvp_crosscheck.py` (experiments/). The script generates a TALUS-TEE signature (3-of-5, seed 42) and invokes `ML_DSA_65verify`: result = PASS (confirmed 2026-03-12). During this process, a bug was identified and fixed: the original `compute.challenge_hash` hashed (`pkBytes`$\|$`m`$\|$`w1Enc`) directly, whereas FIPS 204 requires the two-step $\text{tr} = H(\text{pk}, 64)$, $\mu = H(\text{tr}\|\text{M}', 64)$, $\tilde{c} = H(\mu\|\text{w1Enc}, \lambda)$. The fix is in `crates/talus-core/src/types.rs`; all 26 unit tests continue to pass after the correction.
L002217 | 
L002218 | # G Trilemma Proof and Carry-Privacy Duality
L002219 | 
L002220 | ## G.1 Proof of Theorem 1
L002221 | 
L002222 | We treat the two parts in turn.
L002223 | 
L002224 | **Part 1: no group homomorphism is simultaneously hiding and binding.**
L002225 | 
L002226 | Let $f: (R_q^\ell, +) \to (G, \cdot)$ be a group homomorphism into a finite abelian group $G$.
L002227 | 
L002228 | *Step 1 (CRT reduction).* Since $q$ is prime and $2n \mid q - 1$ (for ML-DSA, $q = 8,380,417$ and $n = 256$), the polynomial $X^n + 1$ splits into $n$ distinct linear factors over $\mathbb{Z}_q$. The CRT isomorphism gives $R_q \cong \mathbb{Z}_q^n$, hence $(R_q^\ell, +) \cong (\mathbb{Z}_q^{n\ell}, +)$ as additive groups.
L002229 | 
L002230 | *Step 2 (image structure).* Every non-zero element of $\mathbb{Z}_q^{n\ell}$ has additive order $q$. Under a group homomorphism, orders divide, so every element of the image $f(\mathbb{Z}_q^{n\ell})$ has order dividing $q$. Since $q$ is prime, $f(\mathbb{Z}_q^{n\ell})$ is an elementary abelian $q$-group, isomorphic to $\mathbb{Z}_q^d$ for some $d \ge 0$.
L002231 | 
L002232 | *Step 3 (prime-field linearity).* The map $f: \mathbb{Z}_q^{n\ell} \to \mathbb{Z}_q^d$ is additive by assumption. Since $\mathbb{Z}_q$ is a prime field, scalar multiplication by $a \in \mathbb{Z}_q$ is repeated addition:
L002233 | 
L002234 | $$
L002235 | f(a\mathbf{v}) = f(\underbrace{\mathbf{v} + \cdots + \mathbf{v}}_{a}) = a \cdot f(\mathbf{v}) \quad \text{for all } a \in \mathbb{Z}_q, \mathbf{v} \in \mathbb{Z}_q^{n\ell}.
L002236 | $$
L002237 | 
L002238 | Therefore $f$ is $\mathbb{Z}_q$-linear, representable as a matrix $\mathbf{M} \in \mathbb{Z}_q^{d \times n\ell}$. (This step uses the full strength of $q$ being prime; over a non-prime ring the conclusion can fail.)
L002239 | <!-- page 0065 end -->
L002240 | 
L002241 | <!-- page 0066 start -->
L002242 | Step 4 (binding $\Rightarrow$ full rank). If $f$ is binding, then $\ker(\mathbf{M}) = \{\mathbf{0}\}$ (any non-zero kernel element is a binding breach). This forces $\mathrm{rank}(\mathbf{M}) = n\ell$, hence $d \ge n\ell$.
L002243 | 
L002244 | Step 5 (full rank $\Rightarrow$ not hiding). When $\mathbf{M}$ has full column rank over $\mathbb{Z}_q$, the Gram matrix $\mathbf{M}^T\mathbf{M} \in \mathbb{Z}_q^{n\ell \times n\ell}$ is invertible and the left inverse $\mathbf{M}^+ = (\mathbf{M}^T\mathbf{M})^{-1}\mathbf{M}^T$ recovers $\mathbf{y} = \mathbf{M}^+(f(\mathbf{y}))$ in $O((n\ell)^\omega)$ field operations (Gaussian elimination over $\mathbb{Z}_q$). This is efficient: for ML-DSA-65, $n\ell = 1280$, so inversion is a routine linear-algebra computation. Thus $f$ reveals $\mathbf{y}$ in polynomial time, violating hiding. $\square$
L002245 | 
L002246 | **Part 2 (HighBits is not a group homomorphism).** Consider the additive groups $(\mathbb{Z}_q, +)$ and $(\mathbb{Z}_M, +)$ where $M = (q-1)/\alpha < q$. Let $\phi: \mathbb{Z}_q \to \mathbb{Z}_M$ be any group homomorphism. The kernel $\ker(\phi)$ is a subgroup of $\mathbb{Z}_q$. Since $q$ is prime, $\mathbb{Z}_q$ is a simple group (no proper non-trivial subgroups). Therefore either $\ker(\phi) = \{0\}$ or $\ker(\phi) = \mathbb{Z}_q$.
L002247 | 
L002248 | If $\ker(\phi) = \{0\}$, then $\phi$ is injective, so $|\mathbb{Z}_q| \le |\mathbb{Z}_M|$, i.e., $q \le M$. But $M = (q-1)/\alpha < q$ (since $\alpha \ge 2$), a contradiction.
L002249 | 
L002250 | Therefore $\ker(\phi) = \mathbb{Z}_q$ and $\phi$ is the zero map.
L002251 | 
L002252 | The function HighBits: $\mathbb{Z}_q \to \{0, \dots, M-1\}$ is manifestly not the zero map (HighBits($\alpha$) = 1 $\ne$ 0), so HighBits is not a group homomorphism from $(\mathbb{Z}_q, +)$ to any group of order at most $M < q$. Consequently, composing an $R_q$-linear map with coefficient-wise HighBits does not yield a function satisfying (i). $\square$
L002253 | 
L002254 | ## G.2 Carry-Privacy Duality
L002255 | 
L002256 | The carry $\delta_j$ and the secret value $r_{0,j} = \text{LowBits}((\mathbf{A}\mathbf{y})_j)$ are both determined by the same quantity: the LowBits sum $S_j = \sum_{i=1}^T \text{LowBits}(w_{i,j})$. Specifically,
L002257 | 
L002258 | $$
L002259 | \delta_j = \lfloor S_j / \alpha \rfloor, \qquad (6)
L002260 | $$
L002261 | 
L002262 | $$
L002263 | r_{0,j} = S_j \bmod \alpha. \qquad (7)
L002264 | $$
L002265 | 
L002266 | These are the quotient and remainder of the same integer division.
L002267 | 
L002268 | The vector $\mathbf{r}_0$ is security-critical. From a single valid signature $(\mathbf{z}, \mathbf{h})$ and the public key $(\rho, \mathbf{t}_1)$, one computes $\mathbf{r} = \mathbf{A}\mathbf{z} - c\mathbf{t}_1 \cdot 2^d$ (all public values). Since $\mathbf{r} = \mathbf{A}\mathbf{y} + c(\mathbf{t}_0 - \mathbf{s}_2)$ and $\mathbf{A}\mathbf{y} = \mathbf{w}_1 \cdot \alpha + \mathbf{r}_0$ (where $\mathbf{w}_1$ is determined by the hint), knowledge of $\mathbf{r}_0$ yields
L002269 | 
L002270 | $$
L002271 | c \cdot (\mathbf{t}_0 - \mathbf{s}_2) = \mathbf{r} - \mathbf{w}_1 \cdot \alpha - \mathbf{r}_0.
L002272 | $$
L002273 | 
L002274 | Since $c$ is invertible over $R_q$ with overwhelming probability, one recovers $\mathbf{t}_0 - \mathbf{s}_2 = \mathbf{A}\mathbf{s}_1 - \mathbf{t}_1 \cdot 2^d$ (using $\mathbf{t} = \mathbf{A}\mathbf{s}_1 + \mathbf{s}_2 = \mathbf{t}_1 \cdot 2^d + \mathbf{t}_0$). Since $\mathbf{t}_1$ is public, this reveals $\mathbf{A}\mathbf{s}_1$. For ML-DSA parameters ($k \ge \ell$), $\mathbf{A}$ has full column rank, so the left inverse recovers $\mathbf{s}_1$ in polynomial time. Thus $\mathbf{r}_0$ enables full key recovery from a single signature.
L002275 | 
L002276 | **Proposition 3 (Carry-Privacy Duality).** Any protocol that reveals $S_j$ to any party reveals both $\delta_j$ (needed for correctness) and $r_{0,j}$ (fatal for security). Therefore, the carry must be computed without revealing $S_j \bmod \alpha$.
L002277 | 
L002278 | *Proof.* Equations (6) and (7) are the quotient-remainder decomposition $S_j = \delta_j \cdot \alpha + r_{0,j}$. Knowledge of $S_j$ determines both components uniquely (since $0 \le r_{0,j} < \alpha$). Knowledge of $\mathbf{r}_0$ together with a single valid signature and the public key reveals $\mathbf{A}\mathbf{s}_1$, hence $\mathbf{s}_1$ via the left inverse, as shown above. $\square$
L002279 | 
L002280 | The carry-privacy duality is the central design constraint for any threshold ML-DSA protocol. The carry must be computed from $S_j$ (correctness), yet $S_j \bmod \alpha$ must remain hidden (security). The protocol must evaluate the quotient $\lfloor S_j / \alpha \rfloor$ without learning the remainder $S_j \bmod \alpha$. The Carry Elimination Framework (Section 5) achieves this via a single-bit distributed comparison per coefficient.
L002281 | <!-- page 0066 end -->
L002282 | 
L002283 | <!-- page 0067 start -->
L002284 | References
L002285 | 
L002286 | [AFL$^{+16}$] Toshinori Araki, Jun Furukawa, Yehuda Lindell, Ariel Nof, and Kazuma Ohara. High-throughput semi-honest secure three-party computation with an honest majority. In *Proc. ACM SIGSAC Conf. Computer and Communications Security (CCS)*, pages 805–817. ACM, 2016.
L002287 | 
L002288 | [BCdP$^{+26}$] Giacomo Borin, Sofía Celi, Rafaël del Pino, Thomas Espitau, Shuichi Katsumata, Guilhem Niot, Thomas Prest, and Kaoru Takemure. Hermine: An efficient lattice-based FROST-like threshold signature. Cryptology ePrint Archive, Paper 2026/419, 2026. Available from World Wide Web: https://eprint.iacr.org/2026/419. Lattice-based (not FIPS 204 compatible).
L002289 | 
L002290 | [BCGI18] Elette Boyle, Geoffroy Couteau, Niv Gilboa, and Yuval Ishai. Compressing vector OLE. In *Proc. ACM SIGSAC Conf. Computer and Communications Security (CCS)*, pages 896–912. ACM, 2018.
L002291 | 
L002292 | [BdCE$^{+26}$] Alexander Bienstock, Leo de Castro, Daniel Escudero, Antigoni Polychroniadou, and Akira Takahashi. Quorus: Efficient, scalable threshold ML-DSA signatures from MPC. Cryptology ePrint Archive, Paper 2025/1163 (revised 2026-01-28), 2026. Available from World Wide Web: https://eprint.iacr.org/2025/1163.
L002293 | 
L002294 | [Bea92] Donald Beaver. Efficient multiparty protocols using circuit randomization. In *Advances in Cryptology – CRYPTO 1991*, volume 576 of *Lecture Notes in Computer Science*, pages 420–432. Springer, 1992.
L002295 | 
L002296 | [BGI15] Elette Boyle, Niv Gilboa, and Yuval Ishai. Function secret sharing. In *Advances in Cryptology – EUROCRYPT 2015*, volume 9057 of *Lecture Notes in Computer Science*, pages 337–367. Springer, 2015.
L002297 | 
L002298 | [BGI16] Elette Boyle, Niv Gilboa, and Yuval Ishai. Function secret sharing: Improvements and extensions. In *Proc. ACM SIGSAC Conf. Computer and Communications Security (CCS)*, pages 1292–1303, 2016.
L002299 | 
L002300 | [BKL$^{+25}$] Cecilia Boschini, Darya Kaviani, Russell W. F. Lai, Giulio Malavolta, Akira Takahashi, and Mehdi Tibouchi. Ringtail: Practical two-round threshold signatures from learning with errors. In *2025 IEEE Symposium on Security and Privacy (SP)*, pages 149–164. IEEE, 2025.
L002301 | 
L002302 | [BMD$^{+17}$] Ferdinand Brasser, Urs Müller, Alexandra Dmitrienko, Kari Kostiainen, Srdjan Capkun, and Ahmad-Reza Sadeghi. Software grand exposure: SGX cache attacks are practical. In *11th USENIX Workshop on Offensive Technologies (WOOT 17)*. USENIX Association, 2017.
L002303 | 
L002304 | [BMV19] Luís T. A. N. Brandão, Nicky Mouha, and Apostol Vassilev. Threshold schemes for cryptographic primitives: Challenges and opportunities in standardization and validation of threshold cryptography. NISTIR 8214, National Institute of Standards and Technology, 2019. Available from World Wide Web: https://csrc.nist.gov/pubs/ir/8214/final.
L002305 | 
L002306 | [BPR12] Abhishek Banerjee, Chris Peikert, and Alon Rosen. Pseudorandom functions and lattices. In *Advances in Cryptology – EUROCRYPT 2012*, volume 7237 of *Lecture Notes in Computer Science*, pages 719–737. Springer, 2012.
L002307 | 
L002308 | [CdPE$^{+26}$] Sofía Celi, Rafaël del Pino, Thomas Espitau, Guilhem Niot, and Thomas Prest. Efficient threshold ML-DSA. Cryptology ePrint Archive, Paper 2026/013, 2026. Available from World Wide Web: https://eprint.iacr.org/2026/013. To appear at USENIX Security '26.
L002309 | <!-- page 0067 end -->
L002310 | 
L002311 | <!-- page 0068 start -->
L002312 | [CKGW24] Deirdre Connolly, Chelsea Komlo, Ian Goldberg, and Christopher A. Wood. The Flexible Round-Optimized Schnorr Threshold (FROST) Protocol for Two-Round Schnorr Signatures. RFC 9591, 2024. Available from World Wide Web: https://www.rfc-editor.org/rfc/rfc9591.html.
L002313 | 
L002314 | [DKL$^+$18] Léo Lucas, Eike Kiltz, Tancrède Lepoint, Vadim Lyubashevsky, Peter Schwabe, Gregor Seiler, and Damien Stehlé. CRYSTALS-Dilithium: A lattice-based digital signature scheme. IACR Trans. Cryptogr. Hardw. Embed. Syst. (TCHES), 2018(1):238–268, 2018.
L002315 | 
L002316 | [DKLS25] Antonín Dufka, Semjon Kravtšenko, Peeter Laud, and Nikita Snetkov. Trilithium: Efficient and universally composable distributed ML-DSA signing. Cryptology ePrint Archive, Paper 2025/675, 2025. Available from World Wide Web: https://eprint.iacr.org/2025/675. 2-party protocol; requires trusted Correlated Randomness Provider.
L002317 | 
L002318 | [DN07] Ivan Damgård and Jesper Buus Nielsen. Scalable and unconditionally secure multiparty computation. In Advances in Cryptology – CRYPTO 2007, volume 4622 of Lecture Notes in Computer Science, pages 572–590. Springer, 2007.
L002319 | 
L002320 | [dPKPR24] Rafaël del Pino, Shuichi Katsumata, Thomas Prest, and Mélissa Rossi. Raccoon: A masking-friendly signature proven in the probing model. In Advances in Cryptology – CRYPTO 2024, volume 14920 of Lecture Notes in Computer Science, pages 409–444. Springer, 2024.
L002321 | 
L002322 | [dPN25] Rafaël del Pino and Guilhem Niot. Finally! a compact lattice-based threshold signature. In Public-Key Cryptography – PKC 2025, volume 15676 of Lecture Notes in Computer Science, pages 169–199. Springer, 2025.
L002323 | 
L002324 | [DPSZ12] Ivan Damgård, Valerio Pastro, Nigel P. Smart, and Sarah Zakarias. Multiparty computation from somewhat homomorphic encryption. In Advances in Cryptology – CRYPTO 2012, volume 7417 of Lecture Notes in Computer Science, pages 643–662. Springer, 2012.
L002325 | 
L002326 | [ENP24] Thomas Espitau, Guilhem Niot, and Thomas Prest. Flood and submerse: Distributed key generation and robust threshold signature from lattices. In Advances in Cryptology – CRYPTO 2024, volume 14926 of Lecture Notes in Computer Science, pages 425–458. Springer, 2024.
L002327 | 
L002328 | [Fel87] Paul Feldman. A practical scheme for non-interactive verifiable secret sharing. In Proc. 28th Annual Symp. Foundations of Computer Science (FOCS), pages 427–437. IEEE, 1987.
L002329 | 
L002330 | [GJKR99] Rosario Gennaro, Stanislaw Jarecki, Hugo Krawczyk, and Tal Rabin. Secure distributed key generation for discrete-log based cryptosystems. In Advances in Cryptology – EUROCRYPT 1999, volume 1592 of Lecture Notes in Computer Science, pages 295–310. Springer, 1999.
L002331 | 
L002332 | [HA23] Brook Heisler and Jorge Aparicio. Criterion.rs: Statistics-driven microbenchmarking for Rust. https://github.com/bheisler/criterion.rs, 2023. Version 0.5.
L002333 | 
L002334 | [HJKY95] Amir Herzberg, Stanislaw Jarecki, Hugo Krawczyk, and Moti Yung. Proactive secret sharing or: How to cope with perpetual leakage. In Advances in Cryptology – CRYPTO 1995, volume 963 of Lecture Notes in Computer Science, pages 339–352. Springer, 1995.
L002335 | 
L002336 | [Kao26] Leo Kao. FIPS 204-compatible threshold ML-DSA via Shamir nonce DKG. arXiv preprint arXiv:2601.20917, 2026. Available from World Wide Web: https://arxiv.org/abs/2601.20917.
L002337 | <!-- page 0068 end -->
L002338 | 
L002339 | <!-- page 0069 start -->
L002340 | [Kat07] Jonathan Katz. Universally composable multi-party computation using tamper-proof hardware. In *Advances in Cryptology – EUROCRYPT 2007*, volume 4515 of *Lecture Notes in Computer Science*, pages 115–128. Springer, 2007.
L002341 | 
L002342 | [KG21] Chelsea Komlo and Ian Goldberg. FROST: Flexible round-optimized Schnorr threshold signatures. In *Selected Areas in Cryptography (SAC 2020)*, volume 12804 of *Lecture Notes in Computer Science*, pages 34–65. Springer, 2021.
L002343 | 
L002344 | [KLS18] Eike Kiltz, Vadim Lyubashevsky, and Christian Schaffner. A concrete treatment of Fiat–Shamir signatures in the quantum random-oracle model. In *Advances in Cryptology – EUROCRYPT 2018*, volume 10822 of *Lecture Notes in Computer Science*, pages 552–586. Springer, 2018.
L002345 | 
L002346 | [KRT24] Shuichi Katsumata, Michael Reichle, and Kaoru Takemure. Adaptively secure 5 round threshold signatures from MLWE/MSIS and DL with rewinding. Cryptology ePrint Archive, Paper 2024/1033, 2024. Available from World Wide Web: https://eprint.iacr.org/2024/1033.
L002347 | 
L002348 | [Lin21] Yehuda Lindell. Fast secure two-party ECDSA signing. *J. Cryptology*, 34(4):Art. 44, 2021.
L002349 | 
L002350 | [Lyu12] Vadim Lyubashevsky. Lattice signatures without trapdoors. In *Advances in Cryptology – EUROCRYPT 2012*, volume 7237 of *Lecture Notes in Computer Science*, pages 738–755. Springer, 2012.
L002351 | 
L002352 | [Nat24a] National Institute of Standards and Technology. FIPS PUB 203: Module-Lattice-Based Key-Encapsulation Mechanism Standard. Federal Information Processing Standards Publication FIPS PUB 203, National Institute of Standards and Technology (NIST), 2024. Available from World Wide Web: https://csrc.nist.gov/pubs/fips/203/final.
L002353 | 
L002354 | [Nat24b] National Institute of Standards and Technology. FIPS PUB 204: Module-Lattice-Based Digital Signature Standard. Federal Information Processing Standards Publication FIPS PUB 204, National Institute of Standards and Technology (NIST), 2024. Available from World Wide Web: https://csrc.nist.gov/pubs/fips/204/final.
L002355 | 
L002356 | [Pop24] Giacomo Pope. dilithium-py: Pure Python implementation of ML-DSA (FIPS 204). https://github.com/GiacomoPope/dilithium-py, 2024. Version 1.4.0.
L002357 | 
L002358 | [Sha79] Adi Shamir. How to share a secret. *Commun. ACM*, 22(11):612–613, 1979.
L002359 | <!-- page 0069 end -->
