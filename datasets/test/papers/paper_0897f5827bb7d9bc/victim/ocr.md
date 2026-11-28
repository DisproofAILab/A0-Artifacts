L000001 | # OCR: 10.1145_3576915.3623149.pdf
L000002 | 
L000003 | - Job: `20260525T160224Z-70894255f8cc-3b8ff00fdde3`
L000004 | - PDF SHA-256: `70894255f8cc00266f2924ceaf9e7d626c3852e147a21a6600ac30b764c5dfe6`
L000005 | - Model: `rednote-hilab/dots.mocr`
L000006 | - Prompt mode: `prompt_layout_all_en`
L000007 | - Started: 2026-05-25T17:00:56.028598Z
L000008 | - Completed: 2026-05-25T17:04:16.102733Z
L000009 | - Pages: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 of 15
L000010 | 
L000011 | <!-- page 0001 start -->
L000012 | # P004
L000013 | 
L000014 | Erkan Tairi
L000015 | 
L000016 | TU Wien
L000017 | Christian Doppler Laboratory
L000018 | Blockchain Technologies for the
L000019 | Internet of Things
L000020 | Vienna, Austria
L000021 | erkan.tairi@tuwien.ac.at
L000022 | 
L000023 | Pedro Moreno-Sanchez*
L000024 | 
L000025 | IMDEA Software Institute
L000026 | VISA Research
L000027 | Madrid, Spain
L000028 | pedro.moreno@imdea.org
L000029 | 
L000030 | Clara Schneidewind
L000031 | 
L000032 | MPI-SP
L000033 | Bochum, Germany
L000034 | clara.schneidewind@mpi-sp.org
L000035 | 
L000036 | ## ABSTRACT
L000037 | 
L000038 | The scalability and interoperability challenges in current cryptocurrencies have motivated the design of cryptographic protocols that enable efficient applications on top and across widely used cryptocurrencies such as Bitcoin or Ethereum. Examples of such protocols include (virtual) payment channels, atomic swaps, oracle-based contracts, deterministic wallets, and coin mixing services. Many of these protocols are built upon minimal core functionalities supported by a wide range of cryptocurrencies. Most prominently, adaptor signatures (AS) have emerged as a powerful tool for constructing blockchain protocols that are (mostly) agnostic to the specific logic of the underlying cryptocurrency. Even though AS-based protocols are built upon the same cryptographic principles, there exists no modular and faithful way to reason about their security. Instead, all the works analyzing such protocols focus on reproving how adaptor signatures are used to cryptographically link transactions while considering highly simplified blockchain models that do not capture security-relevant aspects of transaction execution in blockchain-based consensus.
L000039 | 
L000040 | To help this, we present LedgerLocks, a framework for the secure design of AS-based blockchain applications in the presence of a realistic blockchain. LedgerLocks defines the concept of AS-locked transactions, transactions whose publication is bound to the knowledge of a cryptographic secret. We argue that AS-locked transactions are the common building block of AS-based blockchain protocols and we define $\mathcal{G}_{\text{LedgerLocks}}$, a realistic ledger model in the Universal Composability framework with built-in support for AS-locked transactions. As LedgerLocks abstracts from the cryptographic realization of AS-locked transactions, it allows protocol designers to focus on the blockchain-specific security considerations instead.
L000041 | 
L000042 | ## CCS CONCEPTS
L000043 | 
L000044 | * Security and privacy → Cryptography.
L000045 | 
L000046 | *This work has been done while in employment of IMDEA Software Institute.
L000047 | 
L000048 | [Source PDF for picture_p0001_13.png](https://dl.acm.org/doi/pdf/10.1145/3576915.3623149#page=1)
L000049 | 
L000050 | This work is licensed under a Creative Commons Attribution International 4.0 License.
L000051 | 
L000052 | CCS '23, November 26-30, 2023, Copenhagen, Denmark
L000053 | © 2023 Copyright held by the owner/author(s).
L000054 | ACM ISBN 979-8-4007-0050-7/23/11.
L000055 | https://doi.org/10.1145/3576915.3623149
L000056 | 
L000057 | ## KEYWORDS
L000058 | 
L000059 | Adaptor Signatures, Universal Composability, Security
L000060 | 
L000061 | ## ACM Reference Format:
L000062 | 
L000063 | Erkan Tairi, Pedro Moreno-Sanchez, and Clara Schneidewind. 2023. P004. In *Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (CCS '23), November 26-30, 2023, Copenhagen, Denmark*. ACM, New York, NY, USA, 15 pages. https://doi.org/10.1145/3576915.3623149
L000064 | 
L000065 | ## 1 INTRODUCTION
L000066 | 
L000067 | Blockchain-based cryptocurrencies such as Bitcoin, enable mutually distrusting users to perform financial transactions without relying on a trusted third party. However, for their large-scale adoption, cryptocurrencies face major interoperability and scalability challenges. These challenges can be tackled with the help of cryptographic protocols that form a more flexible application layer on top of the core cryptocurrency functionalities. Prominent examples are atomic swaps [31] for users to trade their coins across different cryptocurrencies or payment channels [1] to perform an unlimited number of fast bilateral payments while publishing only a small number of transactions on the blockchain.
L000068 | 
L000069 | To ease the interoperability across cryptocurrencies, these protocols are usually realized upon simple core operations supported by most cryptocurrencies (e.g., payment authorization with a digital signature from the sender). This endeavor has been facilitated by the recent discovery of *adaptor signatures (AS)* [1, 16], which allow for conditioning the creation of a digital signature on the knowledge of a cryptographic secret.
L000070 | 
L000071 | Despite the multitude of cryptographic blockchain protocols relying on adaptor signatures [2, 5, 10, 17, 19, 22-25, 31], the security analysis of these protocols is usually incomplete. This is due to the fact that the security of these protocols does not only rely on the correct usage of cryptographic primitives used in the message exchanges between protocol participants but also on the guarantees that stem from the underlying blockchain consensus. In spite of that, all current works proposing new AS-based blockchain protocols study their security in the context of highly simplified ledger models, defined in an ad-hoc manner [1, 3, 4, 19, 24, 28, 31].
L000072 | 
L000073 | However, the subtleties of the ledger model have a significant influence on the blockchain protocol security and neglecting these aspects can easily result in undetected security issues as we will
L000074 | 
L000075 | Picture OCR: picture_p0001_13
L000076 | 
L000077 | [Begin picture OCR: picture_p0001_13]
L000078 | # CC BY
L000079 | 
L000080 | [Creative Commons badge omitted. The paper is licensed under CC BY 4.0.]
L000081 | [End picture OCR: picture_p0001_13]
L000082 | <!-- page 0001 end -->
L000083 | 
L000084 | <!-- page 0002 start -->
L000085 | ![](figures/picture_p0002_02.png)
L000086 | 
L000087 | **Figure 1: Overview of the LedgerLocks framework.** Cryptographic protocols for creating AS-locked transactions in the state of the art (in green) are modeled by an ideal functionality $\mathcal{G}_{\text{LedgerLocks}}$.
L000088 | 
L000089 | show in §2. Consequently, it is highly desirable to build an infrastructure that facilitates the reasoning about AS-based blockchain protocols in the presence of a realistic ledger.
L000090 | 
L000091 | Towards this goal, we propose LedgerLocks, a framework for separating the reasoning about ledger-specific aspects of AS-based blockchain protocols from the cryptographic operations. We observe that adaptor signatures are used in these protocols to encode a generic building block that we call *AS-locked transactions*. AS-locked transactions are transactions whose publication on the blockchain is bound to the knowledge of a cryptographic secret in two ways: (i) knowing the cryptographic secret is a prerequisite for a party holding the AS-locked transaction to publish it on the ledger, and (ii) the publication of the AS-locked transaction on the ledger reveals the secret to all parties holding the AS-locked transaction. By synthesizing this building block and integrating it into a realistic ledger functionality, we can describe many blockchain protocols in terms of this functionality without the cryptographic interactions between the protocol participants. We illustrate this approach in Figure 1: In the state of the art, AS-based blockchain protocols are mainly given through the exchange of cryptographic messages among the participants. These interactions shall ensure that the protocol participants can construct valid transactions to be published on the blockchain (given through a simplified ledger functionality $\mathcal{G}_L$) in compliance with the protocol goals. The cryptographic reasoning for showing the security of these interactions is essentially the same throughout the state-of-the-art protocols (denoted by the green parts of protocols $\text{App}_1$ to $\text{App}_n$). In LedgerLocks, we define a realistic ledger functionality $\mathcal{G}_{\text{LedgerLocks}}$ that supports generic AS-locked transactions and, thus, subsumes the cryptographic aspects of these protocols. In this way, AS-based blockchain protocols can be described in terms of AS-locked transactions without further need for cryptographic interactions between the protocol participants. Consequently, the subsequent security analysis of such protocols does not require cryptographic reasoning but can focus on the ledger-specific security arguments. Lifting the burden of concurrently reasoning about both cryptographic and ledger-specific security aspects paves the ground for the security analysis of blockchain protocols in realistic ledger models.
L000092 | 
L000093 | Constructing $\mathcal{G}_{\text{LedgerLocks}}$ comes with multiple technical challenges: The logic of protocols using AS-locked transactions usually relies on relating these transactions through the structure of their
L000094 | 
L000095 | cryptographic conditions. Therefore, for truly modular reasoning we need a general model of cryptographic conditions that integrates with $\mathcal{G}_{\text{LedgerLocks}}$ and is adaptable to the protocol needs. Further, to show that $\mathcal{G}_{\text{LedgerLocks}}$ is realizable by adaptor signatures in the presence of such a model of cryptographic conditions, a novel composable notion of adaptor signature security is needed. Finally, to facilitate flexible reasoning in a faithful ledger model, we need to model $\mathcal{G}_{\text{LedgerLocks}}$ to expose provably realistic ledger behavior while supporting a generic notion of AS-locked transactions.
L000096 | 
L000097 | In this work, we overcome these challenges as follows:
L000098 | 
L000099 | * We model cryptographic conditions as a standalone (global) ideal functionality $\mathcal{G}_{\text{Cond}}$, which encodes operations over conditions, such as their composition. $\mathcal{G}_{\text{Cond}}$ can be easily extended to account for other operations in a modular fashion, that is, without modifying the several other functionalities using it in a shared manner to keep conditions consistent across them (§5).
L000100 | * We model (two-party) adaptor signatures as an ideal functionality $\mathcal{F}_{\text{AdaptSig}}$ and prove that it is UC-realized by any two-party adaptor signature with aggregatable public keys generated from an identification scheme [16], a class encompassing all the digital signatures used in current AS-based applications (§6).
L000101 | * Based on the ledger functionality $\mathcal{G}_{\text{Ledger}}$ from Badertscher et al. [8], which has been proven to be realizable by the Bitcoin backbone protocol [8] as well as the proof of stake-based protocol Ouroboros Genesis [7], we propose $\mathcal{G}_{\text{LedgerLocks}}$, an ideal functionality that models a ledger with generic AS-locked transactions. We provide a protocol $\Pi_{\text{LedgerLocks}}$ that UC-realizes $\mathcal{G}_{\text{LedgerLocks}}$ in the presence of $\mathcal{G}_{\text{Ledger}}$ from [8] and $\mathcal{F}_{\text{AdaptSig}}$ (§7).
L000102 | * We demonstrate the flexibility of our framework, by using it to describe an enhanced atomic swap protocol $\Pi_{\text{AtomicSwap}}$ and a multi-hop payment protocol $\Pi_{\text{MultiHop}}$ over payment channels $\Pi_{\text{Channel}}$, all of them protocols relying on AS-locked transactions. To this end, we instantiate $\mathcal{G}_{\text{LedgerLocks}}$ with support for transaction timelocks, which are crucial for atomic swap and multi-hop payment security. The description of $\Pi_{\text{AtomicSwap}}$, $\Pi_{\text{Channel}}$ and $\Pi_{\text{MultiHop}}$ does not involve additional cryptography, and hence, can focus on the delicate task of adjusting the protocol timelocks to provide security in the presence of realistic blockchains as modeled by $\mathcal{G}_{\text{LedgerLocks}}$ (§8).
L000103 | 
L000104 | ## 2 STATE-OF-THE-ART BLOCKCHAIN PROTOCOL ANALYSIS
L000105 | 
L000106 | In this section, we overview the existing approaches to analyzing the security of (AS-based) blockchain protocols with an emphasis on the ledger modeling. For this, we first give background on the workings of realistic ledgers and then illustrate the impact of the ledger model on the security analysis using the examples of an atomic swap and a multi-hop off-chain payment protocol. Finally, we discuss the ledger models used in literature and their limitations.
L000107 | 
L000108 | **Blockchain workings.** In cryptocurrencies built upon a tamper-resistant distributed ledger (the blockchain), network participants conduct transactions by broadcasting them to the network. Specific network nodes, so-called *miners*, group valid transactions into blocks and append them to the blockchain. To ensure fairness, the miner selection process is randomized based on a resource in the
L000109 | 
L000110 | Picture OCR: picture_p0002_02
L000111 | 
L000112 | [Begin picture OCR: picture_p0002_02]
L000113 | State of the Art
L000114 | 
L000115 | This Work
L000116 | [End picture OCR: picture_p0002_02]
L000117 | <!-- page 0002 end -->
L000118 | 
L000119 | <!-- page 0003 start -->
L000120 | possession of miners (usually their computational power or financial stakes). With a majority of the resource being owned by honest miners, it is guaranteed that the system will progress safely: Eventually, the system will reach consensus on a stable prefix of the blockchain and valid transactions are guaranteed to be eventually included in such a stable prefix.
L000121 | 
L000122 | The resulting transaction execution model comes with several peculiarities: Transactions submitted by honest users are not necessarily guaranteed to be included in the blockchain but could still be outrun by (adversarial) transactions that invalidate them, e.g., by consuming the same assets. Also, transactions are already public before their inclusion in the blockchain, possibly leaking sensitive information to a (miner-controlling) attacker.
L000123 | 
L000124 | **Atomic swaps.** An atomic swap (Figure 2) involves two ledgers $\mathbf{A}$ (blue), $\mathbf{B}$ (orange) and two users Alice (A) and Bob (B), holding assets in $\mathbf{A}$ and $\mathbf{B}$, respectively. A correct atomic swap protocol ensures that Alice receives Bob's assets on $\mathbf{B}$ and Bob receives Alice's assets on $\mathbf{A}$ if both parties are honest. An atomic swap protocol is considered secure if an honest party always either (i) receives the other party's assets; or (ii) keeps their own assets. To set up such an atomic swap, Alice locally creates a cryptographic secret $x$. Moreover, Alice and Bob deposit their assets into a shared account $(\mathbf{AB})$ in the respective chain (through deposit transaction $\mathbf{dtx}_A$ and $\mathbf{dtx}_B$). The assets in a shared account are set up such that they can be released by the intended receiver showing the secret value $x$ or refunded to the original owner. This functionality is achieved by Alice and Bob jointly creating AS-locked transactions $\mathbf{ctx}_A$ and $\mathbf{ctx}_B$, which can only be submitted upon the knowledge of secret $x$ and whose publication will release $x$ to the other party. Further, they create the refund transactions $\mathbf{rtx}_A$ and $\mathbf{rtx}_B$ that allow Alice and Bob to retrieve back their assets in case the other party stops collaborating.
L000125 | 
L000126 | After a successful setup, Alice, who knows the secret $x$, can claim Bob's assets in $\mathbf{B}$ (using $\mathbf{ctx}_A$). Then, Bob can read $x$ from $\mathbf{B}$ and use it to claim the assets in the shared account on $\mathbf{A}$ (using $\mathbf{ctx}_B$). Alternatively (e.g., if the other user fails to cooperate), Alice and Bob can refund their assets by publishing $\mathbf{rtx}_A$ or $\mathbf{rtx}_B$, respectively. Alice's refund transaction $\mathbf{rtx}_A$ is equipped with a *timelock* that ensures that it can only be published after time $t$. This restriction prevents Alice from simultaneously publishing $\mathbf{rtx}_A$ and $\mathbf{ctx}_A$ to retrieve the assets on both chains. Instead, if Alice has not claimed Bob's assets (through $\mathbf{ctx}_A$) until time right before $t$, Bob can publish $\mathbf{rtx}_B$ to be refunded before $\mathbf{rtx}_A$ becomes valid at time $t$.
L000127 | 
L000128 | **Ledger model and atomic swap security.** Although the idea behind the atomic swap protocol seems simple, it is only secure when assuming a highly simplified ledger model. More precisely, its security relies on the assumption that $\mathbf{rtx}_B$ will be included immediately after Bob sent it to the network. In practice, the ledger only
L000129 | 
L000130 | ![](figures/picture_p0003_07.png)
L000131 | 
L000132 | Figure 2: Transactions in an atomic swap protocol.
L000133 | 
L000134 | ![](figures/picture_p0003_09.png)
L000135 | 
L000136 | Figure 3: Atomic swap in a ledger with delayed inclusion (top). Attack in an atomic swap in a realistic ledger (bottom).
L000137 | 
L000138 | guarantees, that $\mathbf{rtx}_B$ will be included in the blockchain within a time delay $\Delta$. During this time, other transactions (even if submitted later) may be included in the blockchain, invalidate $\mathbf{rtx}_B$ and, thus, prevent its inclusion. Specifically, a malicious Alice could send $\mathbf{ctx}_B$ right after observing $\mathbf{rtx}_B$ on the network. As a consequence, $\mathbf{ctx}_B$ could be included in the blockchain first, canceling $\mathbf{rtx}_B$.
L000139 | 
L000140 | To secure the atomic swap protocol in the presence of such ledgers, Bob's behavior in the protocol needs to be adapted as illustrated in Figure 3 (top): Right before time $t - 2\Delta$, Bob needs to initiate the refund of their assets by publishing $\mathbf{rtx}_B$ (denoted by a dotted arrow). Like this, Bob knows right before time $t - \Delta$ whether the refund was successful or whether Alice managed to outrun Bob with $\mathbf{ctx}_A$. In the latter case, Bob learns $x$ and publishes $\mathbf{ctx}_B$, which is guaranteed to be included before $t$, the time starting from which Alice could publish $\mathbf{rtx}_A$.
L000141 | 
L000142 | Interestingly, even the adapted protocol is insecure when considering another subtlety of realistic ledger workings: Once submitted to the network, a transaction becomes public to the miners, even before being included in the blockchain. Considering that and despite her advantage of exclusively knowing secret $x$, Alice is subject to an attack (Figure 3, bottom). When Alice claims Bob's assets (by publishing $\mathbf{ctx}_A$), a malicious Bob can learn $x$ and still outrun $\mathbf{ctx}_A$ with $\mathbf{rtx}_B$. Then, Bob could claim Alice's assets (publishing $\mathbf{ctx}_B$) before Alice could refund her assets using $\mathbf{rtx}_A$ at time $t$.
L000143 | 
L000144 | This issue can be mitigated when introducing an additional timelock for Bob's refund transaction $\mathbf{rtx}_B$ but it would stay undetected when relying on a ledger model that does not leak transactions to the attacker upon their submission to the network.
L000145 | 
L000146 | **Multi-hop payment security.** The described issues do not only apply to atomic swaps but extend to a wide range of (AS-based) blockchain protocols. One example is off-chain payments in payment channel networks such as described in [24]. Payment channel networks, like Bitcoin's Lightning Network [26], form a layer for fast peer-to-peer payments on top of cryptocurrencies by relying on two-party payment channels. In a *payment channel*, users lock funds in a shared account and exchange guarantees for the ownership
L000147 | 
L000148 | Picture OCR: picture_p0003_07
L000149 | 
L000150 | [Begin picture OCR: picture_p0003_07]
L000151 | A $(x)$
L000152 | 
L000153 | $dtx_A$
L000154 | 
L000155 | $AB$
L000156 | 
L000157 | $dtx_B$
L000158 | 
L000159 | B
L000160 | 
L000161 | $x$
L000162 | 
L000163 | $ctx_A$
L000164 | 
L000165 | $AB$
L000166 | 
L000167 | $ctx_B$
L000168 | 
L000169 | $rtx_B$
L000170 | 
L000171 | $t$
L000172 | 
L000173 | $rtx_A$
L000174 | [End picture OCR: picture_p0003_07]
L000175 | 
L000176 | Picture OCR: picture_p0003_09
L000177 | 
L000178 | [Begin picture OCR: picture_p0003_09]
L000179 | A $(x)$
L000180 | 
L000181 | $dtx_A$
L000182 | 
L000183 | AB
L000184 | 
L000185 | AB
L000186 | 
L000187 | $t - 2\Delta - 1:$
L000188 | 
L000189 | $rtx_B$
L000190 | 
L000191 | $t - \Delta - 1:$
L000192 | 
L000193 | $ctx_B$
L000194 | 
L000195 | $x$
L000196 | 
L000197 | $\Delta$
L000198 | 
L000199 | $\Delta$
L000200 | 
L000201 | A $(x)$
L000202 | 
L000203 | $dtx_A$
L000204 | 
L000205 | AB
L000206 | 
L000207 | AB
L000208 | 
L000209 | $dtx_B$
L000210 | 
L000211 | B
L000212 | 
L000213 | $x$
L000214 | 
L000215 | $t$
L000216 | 
L000217 | $rtx_A$
L000218 | 
L000219 | $ctx_A$
L000220 | 
L000221 | $ctx_B$
L000222 | 
L000223 | $x$
L000224 | 
L000225 | $\Delta$
L000226 | 
L000227 | B
L000228 | 
L000229 | $x$
L000230 | 
L000231 | $rtx_B$
L000232 | 
L000233 | $ctx_B$
L000234 | 
L000235 | $x$
L000236 | 
L000237 | $\Delta$
L000238 | 
L000239 | $\Delta$
L000240 | [End picture OCR: picture_p0003_09]
L000241 | <!-- page 0003 end -->
L000242 | 
L000243 | <!-- page 0004 start -->
L000244 | ![](figures/picture_p0004_02.png)
L000245 | 
L000246 | **Figure 4: Setup for a multi-hop payment from sender $S$ to receiver $R$.** Dotted boxes denote payment channels between users, with the funds of the left participant in white, funds of the right participant in green, and locked funds in black. The distribution of locked funds is controlled using transactions $\text{ctx}_i$ and $\text{rtx}_i$.
L000247 | 
L000248 | distribution (channel state) of these funds. In this way, collaborative channel users can perform offchain payments by updating the channel state without making transactions on the blockchain. The channel parties can always close the channel (e.g. when the other party stops collaborating) by publishing transactions on the blockchain to obtain the funds according to the latest channel state.
L000249 | 
L000250 | Users that do not share a payment channel can still securely exchange offchain payments as long as they are connected via a path in a payment channel network as illustrated in Figure 4. For preparing a payment, the users $u_i$ on a payment path between sender $S$ (= $u_0$) and receiver $R$ (= $u_n$) lock channel funds for the payment such that the payment later can be enforced atomically. To this end, the users $u_i$ ($0 \le i < n$) prepare conditional offchain payments based on some condition $c_i$ to their successors $u_{i+1}$ on the payment path. These conditional offchain payments are realized through AS-locked transactions $\text{ctx}_i$ on the channel funds that can be published once the channel is closed. The conditions $c_i$ are set up such that if user $u_{i+1}$ claims $\text{ctx}_i$, this will reveal a secret $x_i$ to $u_i$ allowing them to satisfy $c_{i-1}$ and claim $\text{ctx}_{i-1}$ in turn. Once all conditional payments are set up, $S$ initiates the payment by revealing a secret $s_R$ to $R$ that allows them to open $c_{n-1}$. Next, the payment gets propagated through the payment path: Collaborative users $u_i$ and $u_{i+1}$ can update their payment channels offchain after revealing the secret that would enable $\text{ctx}_i$. If $u_i$ is not collaborating, $u_{i+1}$ can close the channel and use $\text{ctx}_i$ to enforce the conditional payment based on the last channel state.
L000251 | 
L000252 | To ensure that a malicious sender cannot indefinitely lock the funds of intermediaries on the path, the users, in addition to $\text{ctx}_i$ prepare a refund transaction $\text{rtx}_i$ that allows $u_i$ to retrieve back their funds after time $t_i$. As for the atomic swap protocol, such a refund option introduces additional challenges in the design of a secure protocol: If user $u_{i+1}$ is not responding, honest $u_i$ needs to close the channel and invoke the refund using $\text{rtx}_i$. However, even after successful channel closure while waiting for $\text{rtx}_i$ to be included in the blockchain, $u_{i+1}$ may still decide to publish $\text{ctx}_i$ instead. In this case $u_i$ needs to observe $\text{ctx}_i$ on the blockchain, learn $x_i$ and use it to continue the payment (either offchain or onchain). For this, it needs to be ensured that $\text{ctx}_{i-1}$ is still valid at this point and so that $\text{rtx}_{i-1}$ has not been published yet.
L000253 | 
L000254 | This illustrates how the protocol design is closely intertwined with the precise guarantees that the underlying ledger provides: (i) The protocol transactions need to have timelocks that respect the ledger inclusion times. In particular, timelock $t_i$ of $\text{rtx}_i$ needs to be adjusted such that $t_i < t_{i-1} + 2\Delta + \Delta_{\text{close}}$ (for $t_{i-1}$ being the timelock of $\text{rtx}_{i-1}$ and $\Delta_{\text{close}}$ being the channel closing time) to ensure that $u_i$ after closing their outgoing channel and publishing $\text{rtx}_i$ at $t_i$,
L000255 | 
L000256 | when learning (latest) at $t_i + \Delta$ whether $\text{rtx}_i$ or $\text{ctx}_i$ got included in the blockchain there is still enough time to close their ingoing channel and publish $\text{ctx}_{i-1}$ on the blockchain (which may take up to $\Delta_{\text{close}} + \Delta$). (ii) The honest participant strategies need to respect the timing constraints. It is e.g., crucial that honest participants frequently poll the blockchain for the inclusion of payment channel closing transactions and to react on the publication of a claim transaction $\text{ctx}$ onchain in well-defined time windows to obtain the desired correctness guarantees.
L000257 | 
L000258 | If the ledger model is not accounting for the exact ledger behavior concerning the attacker's delay and learning capabilities, wrong protocols can easily be proven secure. E.g., consider a version of the multi-hop payment protocol where receiver $R$ accepts $S$'s payment too late: After setting up the payment, if $R$ receives $s_R$ only after $t_n + \Delta_{\text{close}}$, $R$ is not guaranteed anymore to receive the payment: If $u_{n-1}$ does not collaborate in updating the channel, $R$ needs to close the channel with $u_{n-1}$ (taking up to $\Delta_{\text{close}}$) and then publish $\text{ctx}_n$ at time $t < t_n$. At $t_n$, however, a malicious $u_{n-1}$ already submitted $\text{rtx}_n$ to outrun $\text{ctx}_n$ resulting in $u_{n-1}$ being refunded while still learning $s_R$. With the knowledge of $s_R$, $u_{n-1}$ completes the payment and receives the funds meant for $R$. Similar to the atomic swap example, such an attack could not be detected in the presence of a ledger model with instant transaction inclusion or without modeling that the attacker may learn transaction details (such as $x_i$) before the transaction's inclusion in the blockchain.
L000259 | 
L000260 | **Ledger models in the state of the art.** As highlighted by the examples in the last paragraph, there are several realistic ledger features whose modeling comes with immediate security implications: Foremost, this is a realistic attacker model that accounts for both the *attacker knowledge* (e.g., the knowledge of transactions after they got submitted but before they got included in the blockchain) and the *attacker capabilities* (e.g., to influence the order and time of transaction inclusion). Related to the attacker capabilities, the concrete *inclusion time guarantees* for honest users are crucial for secure protocol design (e.g., for the correct adjustment of timeouts).
L000261 | 
L000262 | The importance of a realistic ledger model for the security analysis of blockchain protocols is also emphasized by [20] who propose a formal security analysis of Bitcoin's Lightning Network in the presence of the ledger model $\mathcal{G}_{\text{Ledger}}$ from [8]. The authors showcase that for precisely specifying the Lightning Network protocol, it is inevitable to rely on the exact timing guarantees obtained from the ledger in [8]. Further, they prove that the simplified models that are used in the security analysis of [12–15, 31] do not only not fail to reflect the guarantees of realistic ledgers but that it is impossible to design a ledger that could provide such guarantees.
L000263 | 
L000264 | However, as summarized in Table 1, the state-of-the-art still analyses blockchain protocols in the presence of simplified ledger models, which disregard security-relevant ledger features. These works consider either (i) (provable unrealizable) ledgers $\mathcal{L}_{\text{inst}}$ with immediate inclusion guarantees [12–15, 31]; or (ii) ledgers $\mathcal{L}_{\Delta}$ that let the attacker delay the inclusion of a transaction up to delay $\Delta$ [1, 2, 4, 5, 19, 27, 28, 30, 32]. Even in protocols from the second category, the exact way that the attacker can exercise their power to delay transactions stays vague. E.g., in [1], it is stated that upon a message being posted by the user, the ledger should “wait until round $\tau_1 \le \tau_0 + \Delta$ (the exact value of $\tau_1$ is determined by the
L000265 | 
L000266 | Picture OCR: picture_p0004_02
L000267 | 
L000268 | [Begin picture OCR: picture_p0004_02]
L000269 | $S$
L000270 | 
L000271 | $u_1$
L000272 | 
L000273 | $u_2$
L000274 | 
L000275 | $R$
L000276 | [End picture OCR: picture_p0004_02]
L000277 | <!-- page 0004 end -->
L000278 | 
L000279 | <!-- page 0005 start -->
L000280 | ![](figures/picture_p0005_02.png)
L000281 | 
L000282 | **Table 1: Overview of features of ledger models used for the analysis of blockchain protocols.** $X^*$ denotes that the corresponding ledger feature is underspecified, $X^\dagger$ indicates that the realizability of $\mathcal{L}_\Delta$ is unknown.
L000283 | 
L000284 | adversary)”. This description leaves open at which point in time and based on which information the adversary determines the inclusion time $\tau_1$. However, as shown for the example of atomic swap and multi-hop payments, leaving these aspects underspecified may result in the security analysis missing relevant attacks.
L000285 | 
L000286 | 3 TECHNICAL OVERVIEW
L000287 | 
L000288 | In this section, we overview the LedgerLocks framework. For enabling modular reasoning about the security of blockchain protocols, LedgerLocks relies on the Universal Composability (UC) framework of Canetti [11]. In the UC framework, the security of protocols is defined in terms of *ideal functionalities*, which describe the idealized secure protocol behavior. Slightly simplified, a protocol is considered secure (w.r.t. an ideal functionality) if an adversarial environment cannot distinguish whether it interacts with the protocol or with the ideal functionality. This security notion is sufficiently strong to enable modular security reasoning. More precisely, once protocol $\Pi$ is proven secure w.r.t. an ideal functionality $\mathcal{F}$, the security of protocols using $\Pi$ as a subroutine can be analyzed assuming $\mathcal{F}$ as subroutine instead.
L000289 | 
L000290 | The LedgerLocks framework provides ideal functionalities to characterize the security of cryptographic conditions ($\mathcal{G}_{Cond}$), adaptor signatures ($\mathcal{F}_{AdaptSig}$), and lock-enabling ledgers ($\mathcal{G}_{LedgerLocks}$). Figure 5 depicts how these ideal functionalities connect to finally expose an interface for modularly defining AS-based blockchain protocols (such as an atomic swap protocol $\Pi_{AtomicSwap}$) based on lock-enabling ledgers and cryptographic conditions.
L000291 | 
L000292 | In the following, we describe in more detail the different components of the LedgerLocks framework (as highlighted by the different background colors in Figure 5). To this end, Figure 6 gives a more granular account of the individual components from Figure 5.
L000293 | 
L000294 | **Conditions.** We first define the ideal functionality $\mathcal{G}_{Cond}$ for representing (secure) cryptographic conditions (§5). Intuitively, a cryptographic condition describes the properties as given by a hard relation $R$. Concretely, a condition is identified by a public statement and we say that the condition is satisfied if the corresponding witness is provided. Due to the hardness of the relation, without prior knowledge, it is hard to come up with a witness satisfying a given condition. A typical example is the discrete logarithm (DLOG) assumption over certain cyclic groups ($\mathbb{G}, g, q$) (with generator $g$ and order $q$), where given a group element (the statement) $Y = g^y$, it is hard to compute the exponent $y$ (the witness).
L000295 | 
L000296 | At first sight, it may seem counter-intuitive to define conditions as a standalone ideal functionality. The reason for doing so is that
L000297 | 
L000298 | ![](figures/picture_p0005_11.png)
L000299 | 
L000300 | **Figure 5: Overview of the infrastructure of LedgerLocks.** Dark-gray components indicate novel functionalities and protocols introduced in this work. The $\ll$ relation denotes that a protocol $\Pi$ (left) realizes a functionality $\mathcal{F}/\mathcal{G}$ (right) in the UC framework.
L000301 | 
L000302 | the prerequisites for a party to craft a witness related to a statement often emerge from a cryptographic protocol for the condition creation. As an example, consider the following scenario. Alice plays a simple guessing game with Bob. If Bob can guess a number between 1 and 10 then he gets a prize from Alice. To implement this based on DLOG, Alice prepares ten secret witnesses $(y_i^{\text{mask}})_{i \in (1,10)}$ and sends the corresponding statements $\overrightarrow{Y^{\text{mask}}} = (g^{y_i^{\text{mask}}})_{i \in (1,10)}$ to Bob. Bob himself prepares one witness $y^{\text{win}}$ and ten witnesses $(y_i^{\text{blank}})_{i \in (1,10)}$. For the guess $j$, Bob prepares $\overrightarrow{Y^{\text{guess}}} = (Y_i^{\text{guess}})_{i \in (1,10)}$ such that for $i \neq j$, $Y_i^{\text{guess}} = (Y_i^{\text{mask}}) y_i^{\text{blank}}$ and $Y_j^{\text{guess}} = g^{y^{\text{win}}}$. At this point, Bob knows the witness for $Y_j^{\text{guess}}$, while he cannot know the witness for any statement $Y_i^{\text{guess}}$ with $i \neq j$, since for this, Bob would require Alice's secret masking values $(y_i^{\text{mask}})_{i \in (1,10)}$. Bob proves in zero-knowledge to Alice that $\overrightarrow{Y^{\text{guess}}}$ is well-formed. Now, Alice chooses a number $m$ and prepares a payment to Bob based on $Y_m^{\text{guess}}$. Alice at this point, cannot know which condition Bob can open, only that Bob can open exactly one out of the ten provided conditions. If Alice and Bob chose the same number ($j = m$), Bob can complete the payment, otherwise, the money stays with Alice.
L000303 | 
L000304 | For reasoning about the above-described guessing game, we need to capture that there are ten conditions out of which Bob can open exactly one. However, the creation of conditions with this property involves a protocol itself. This condition-creation protocol is independent of more advanced protocols relying on conditions with the respective property. In summary, by modeling conditions as a separate functionality, we can modularize reasoning about condition creation (e.g., $\overrightarrow{Y^{\text{guess}}}$) and protocols using these conditions (e.g., the payment from Alice to Bob based on $Y_m^{\text{guess}}$).
L000305 | 
L000306 | Technically, this means that we can extend the functionality $\mathcal{G}_{Cond}$ with further types of conditions without reproving any of the results in Sections 6 and 8. For the scope of this work, we present three different forms of conditions: 1) Plain conditions (which we call *individual conditions*), which users can create on their own by creating a fresh witness and the corresponding statement for a given hard relation. 2) Composed conditions, which combine two existing conditions. The concrete composition operation depends on the underlying hard relation and is specified as a parameter $f_{\text{merge}}$ to the functionality $\mathcal{G}_{Cond}$. 3) 1-out-of-n conditions, which enable a party $P$ together with a set of users $U$ to jointly create a vector of statements, such that $P$ can (without the collaboration of
L000307 | 
L000308 | Picture OCR: picture_p0005_02
L000309 | 
L000310 | [Begin picture OCR: picture_p0005_02]
L000311 | <table><thead><tr><th>Ledger Features</th><th>$\mathcal{L}_{inst}$</th><th>$\mathcal{L}_{\Delta}$</th><th>$\mathcal{G}_{Ledger} / \mathcal{G}_{LedgerLocks}$</th></tr></thead><tbody><tr><td>Attacker knowledge</td><td>X</td><td>X<sup>*</sup></td><td>✓</td></tr><tr><td>Attacker capabilities</td><td>X</td><td>X<sup>*</sup></td><td>✓</td></tr><tr><td>Inclusion time guarantees</td><td>X</td><td>✓</td><td>✓</td></tr><tr><td>Realizability</td><td>X</td><td>X<sup>†</sup></td><td>✓</td></tr></tbody></table>
L000312 | [End picture OCR: picture_p0005_02]
L000313 | 
L000314 | Picture OCR: picture_p0005_11
L000315 | 
L000316 | [Begin picture OCR: picture_p0005_11]
L000317 | §5
L000318 | 
L000319 | $\mathcal{G}_{\text{Cond}}$
L000320 | 
L000321 | $\mathcal{F}_{\text{AdaptSig}}$
L000322 | 
L000323 | $\Pi_{\text{AdaptSig}}$
L000324 | 
L000325 | §6
L000326 | 
L000327 | $\Pi_{\text{AtomicSwap}}$
L000328 | 
L000329 | $\mathcal{G}_{\text{Ledger}}$
L000330 | 
L000331 | $\mathcal{G}_{\text{LedgerLocks}}$
L000332 | 
L000333 | $\mathcal{G}_{\text{LedgerLocks}} + \mathcal{G}_{\text{Ledger}}$
L000334 | 
L000335 | §7
L000336 | 
L000337 | $\Pi_{\text{LedgerLocks}}$
L000338 | 
L000339 | $\mathcal{G}_{\text{Cond}}$
L000340 | [End picture OCR: picture_p0005_11]
L000341 | <!-- page 0005 end -->
L000342 | 
L000343 | <!-- page 0006 start -->
L000344 | ![](figures/picture_p0006_02.png)
L000345 | 
L000346 | **Figure 6: Detailed overview of the different components of the LedgerLocks infrastructure.** White arrow-shaped boxes indicate parametrization; black ones instantiation.
L000347 | 
L000348 | all users in $U$) only know the witness for exactly one out of these statements. The described guessing game included the creation of a 1-out-of-10 condition for DLOG with $P = \text{Bob}$ and $U = \{\text{Alice}\}$.
L000349 | 
L000350 | Note that we fix the hard relation $R$ (as well as $f_{\text{merge}}$) as a parameter to $\mathcal{G}_{\text{Cond}}$. This is needed to enable composability with the adaptor signature functionality $\mathcal{F}_{\text{AdaptSig}}$, which is also defined w.r.t. to $R$. In §5, we show how to provably realize $\mathcal{G}_{\text{Cond}}$ for the DLOG relation with the protocol $\Pi_{\text{Cond}}$.
L000351 | 
L000352 | Within our LedgerLocks framework, we treat $\mathcal{G}_{\text{Cond}}$ as a *global subroutine* [6]. In the UC framework, a global subroutine $\mathcal{G}$ is an ideal functionality that can be securely used by some protocol $\Pi$, even if $\Pi$ relies on another functionality $\mathcal{F}$, which makes use of $\mathcal{G}$ as a subroutine. One can think of $\mathcal{G}$ as constituting some safely shared state between $\Pi$ and $\mathcal{F}$. An example for this usage of $\mathcal{G}_{\text{Cond}}$ is shown in Figure 6: Here, the protocol $\Pi_{\text{AtomicSwap}}$ uses the functionalities $\mathcal{G}_{\text{Cond}}$ (for creating conditions) and $\mathcal{G}_{\text{LedgerLocks}}$ again uses $\mathcal{G}_{\text{Cond}}$ as a subroutine (for checking conditions). Having $\mathcal{G}_{\text{Cond}}$ as a global subroutine, intuitively allows us to define higher-level functionalities relative to a shared, stateful notion of conditions.
L000353 | 
L000354 | **Adaptor signatures.** In §6, we define $\mathcal{F}_{\text{AdaptSig}}$, an ideal functionality for adaptor signatures. Following the two-party adaptor signatures scheme defined by Erwig et al. [16], our ideal functionality $\mathcal{F}_{\text{AdaptSig}}$ allows two parties to jointly create a verification key, sign a message and pre-sign a message with respect to a given condition. Moreover, each user on its own can adapt a pre-signature into a valid signature if they can satisfy the corresponding condition. Finally, they can also extract the witness $y$ for a condition $Y$ if, for any given message $m$, they can provide a valid pre-signature $\hat{\sigma}$ on $m$ with condition $Y$ and the corresponding full signature $\sigma$ obtained through adaptation with $y$.
L000355 | 
L000356 | In contrast to the adaptor signature scheme whose security is characterized in terms of game-based security definitions, modeling adaptor signatures as an ideal functionality comes with the benefits of composable reasoning in the UC framework. In particular, it enables modular reasoning with respect to conditions, since our model of $\mathcal{F}_{\text{AdaptSig}}$ relies on $\mathcal{G}_{\text{Cond}}$ to handle conditions. This means that for signature adaption $\mathcal{F}_{\text{AdaptSig}}$ queries $\mathcal{G}_{\text{Cond}}$ for determining whether the correct witness to open a condition was provided. Similar to $\mathcal{G}_{\text{Cond}}$, $\mathcal{F}_{\text{AdaptSig}}$ is parameterized by a hard relation $R$, and additionally a function $f_{\text{adapt}}$, which transforms a
L000357 | 
L000358 | pre-signature $\hat{\sigma}$ and a witness $y$ into a corresponding full signature $\sigma$. This parametrization enables $\mathcal{F}_{\text{AdaptSig}}$ to use conditions as provided by $\mathcal{G}_{\text{Cond}}$ in a truly modular fashion. Without fixing $f_{\text{adapt}}$, it would be required to make assumptions on the way that protocols relying on $\mathcal{F}_{\text{AdaptSig}}$ use $\mathcal{G}_{\text{Cond}}$ for condition generation. We include a more detailed discussion of this aspect in §6.
L000359 | 
L000360 | In practice, the parametrization by $f_{\text{adapt}}$ does not pose a restriction. Indeed, we can show that $\mathcal{F}_{\text{AdaptSig}}$ is realizable for a big class of adaptor signatures (and corresponding adaptation functions). Erwig et al. [16] showed a generic transformation from signature schemes built from an identification scheme to two-party signature schemes (with aggregatable public keys), and then from there to two-party adaptor signature schemes. This transformation requires an adaptation function $f_{\text{adapt}}$ with certain generic properties. We can show that all adaptor signature instances resulting from the transformation realize $\mathcal{F}_{\text{AdaptSig}}$ for the same $f_{\text{adapt}}$ function as used in the transformation. More precisely, we give a generic wrapper protocol $\Pi_{\text{AdaptSig}}$ around the algorithmic interface of two-party adaptor signature schemes (as defined in [16]) and prove this protocol to realize $\mathcal{F}_{\text{AdaptSig}}$ by reduction to the game-based security properties for adaptor signatures. Since (virtually all) the concrete adaptor signature constructions proposed so far are identification scheme-based signature schemes, our proof shows all of these schemes to realize $\mathcal{F}_{\text{AdaptSig}}$.
L000361 | 
L000362 | **Lock-enabling ledger.** In §7, we define $\mathcal{G}_{\text{LedgerLocks}}$, an ideal functionality for a distributed ledger with AS-locked transactions. In the design of $\mathcal{G}_{\text{LedgerLocks}}$, we follow the technique in [8]: The authors in [8] provide $\mathcal{G}_{\text{Ledger}}$, an ideal functionality modeling the subtleties of real-world blockchain consensus, in particular, realistic guarantees about the inclusion of transactions into the ledger. Moreover, they give $\Pi_{\text{Ledger}}$, a description of the Bitcoin backbone protocol and prove that it UC-realizes $\mathcal{G}_{\text{Ledger}}$.
L000363 | 
L000364 | $\mathcal{G}_{\text{Ledger}}$ and $\Pi_{\text{Ledger}}$ are generic in that they do not fix the concrete transaction format or ledger logic. Instead, both of them are parametrized with a predicate `isValidTx`, which based on the internal ledger state determines whether a transaction is valid.
L000365 | 
L000366 | In this manner, the UC-realization proof holds for any instantiation of this predicate. Moreover, one can leverage the results in [8] by extending $\mathcal{G}_{\text{Ledger}}$ in two ways: (i) instantiating `isValidTx` predicate to account for the specific transaction formats and ledger logics;
L000367 | 
L000368 | Picture OCR: picture_p0006_02
L000369 | 
L000370 | [Picture OCR empty: picture_p0006_02]
L000371 | <!-- page 0006 end -->
L000372 | 
L000373 | <!-- page 0007 start -->
L000374 | and (ii) extending the API of $\mathcal{G}_{\text{Ledger}}$ to account for further ledger features. Our ideal functionality $\mathcal{G}_{\text{LedgerLocks}}$ follows this blueprint to model multi-party account-based transaction authorization.
L000375 | 
L000376 | In more detail, $\mathcal{G}_{\text{LedgerLocks}}$ allows multiple parties to create a joint account. Transactions are associated with the set of all accounts, which need to provide authorization for transaction publication on the ledger. In addition to full authorization, accounts can lock a transaction on a condition, in which case any account owner can complete the authorization by providing an adequate witness. If such a AS-locked transaction is published on the ledger, honest account owners learn the corresponding witness, while a malicious owner learns the witness already upon transaction submission.
L000377 | 
L000378 | We build $\mathcal{G}_{\text{LedgerLocks}}$ from $\mathcal{G}_{\text{Ledger}}$ by 1) requiring the transaction format to include the list of accounts to authorize the transaction; 2) adding additional state and interfaces for the new operations; and 3) instantiating the valid predicate to check for correct transaction authorization. The operation for releasing a AS-locked transaction thereby makes use of $\mathcal{G}_{\text{Cond}}$ to determine whether a provided witness satisfies the condition of the corresponding transaction. To stay general, we do not fully fix the transaction format and the isValidTx predicate but introduce another predicate CheckBase, which performs additional transaction validity checks. In this way, we can modularly add further functionality to $\mathcal{G}_{\text{LedgerLocks}}$, e.g., support for timelocks as we will show in §8.
L000379 | 
L000380 | Finally, we show how to realize $\mathcal{G}_{\text{LedgerLocks}}$ with a protocol $\Pi_{\text{LedgerLocks}}$, which uses $\mathcal{G}_{\text{Ledger}}$ and $\mathcal{F}_{\text{AdaptSig}}$. Thanks to our modeling of $\mathcal{G}_{\text{Cond}}$ as global ideal functionality, the whole construction and proof are independent of the concrete realization of conditions.
L000381 | 
L000382 | **Using the framework.** We show how to use our LedgerLocks framework using an oracle-based atomic swap protocol that relies on AS-locked transactions as a case study. An oracle-based atomic swap works as the swap protocol described in §2 with the only difference that a third party (the oracle) needs to agree to the swap being executed. To this end, the condition locking the claim transactions is composed of a condition $Y$ chosen by Alice and a condition $Y_O$ chosen by the oracle so that the oracle needs to communicate its witness for $Y_O$ to Alice for enabling the swap.
L000383 | 
L000384 | To express this protocol (denoted by $\Pi_{\text{AtomicSwap}}$), we (partially) instantiate the CheckBase predicate of $\mathcal{G}_{\text{LedgerLocks}}$ to encode a timelock check. Since $\mathcal{G}_{\text{LedgerLocks}}$ is an extension of $\mathcal{G}_{\text{Ledger}}$, we inherit its guarantees concerning the transaction inclusion time. Based on these guarantees, we can create timelocks that ensure that (1) Alice can successfully claim Bob's assets before Bob can refund and (2) Bob has always enough time to claim Alice's assets if Alice has claimed Bob's assets before, avoiding the attacks from §2. Note that $\Pi_{\text{AtomicSwap}}$ does not only rely on $\mathcal{G}_{\text{LedgerLocks}}$ but also on $\mathcal{G}_{\text{Cond}}$ for the condition creation. The swap conditions are created by composing two conditions $Y$ and $Y_O$. Since LedgerLocks is fully modular with respect to $\mathcal{G}_{\text{Cond}}$, it is not even necessary to fix the protocol to create $Y_O$.
L000385 | 
L000386 | This example shows the flexibility of the LedgerLocks framework to use conditions in a way parametric to the other functionalities. To show this beyond the atomic swaps, we use LedgerLocks to express a multi-hop payment protocol over payment channels in the full version [29]. These examples also demonstrate how the ledger
L000387 | 
L000388 | functionality can be easily extended to account for new ledger features, avoiding repetitive proofs for the ledger core functionality.
L000389 | 
L000390 | **Privacy.** Adaptor signatures come with privacy advantages that cannot easily be captured within UC-based security definitions. For completeness, we discuss privacy in §6 and give (game-based) definitions for adaptor signature privacy and a resulting privacy notion achieved by lock-enabling ledgers in the full version [29].
L000391 | 
L000392 | 4 PRELIMINARIES
L000393 | 
L000394 | We review adaptor signatures and defer their full definition and other basic cryptographic primitives to the full version [29]. We define a two-party adaptor signature scheme with respect to a standard two-party signature scheme with aggregatable public keys $\Sigma_2$ and a hard relation $R$. We first recall the notion of a hard relation.
L000395 | 
L000396 | **Definition 1 (Hard Relation).** Let $R$ be a relation with statement/witness pairs $(Y, y)$. Let $L_R$ be the associated language $L_R := \{Y \mid \exists y \text{ s.t. } (Y, y) \in R\}$. We say that $R$ is a hard if: 1) There exists a PPT sampling algorithm $\text{GenR}(1^\lambda)$ that on input the security parameter $\lambda$ outputs a statement/witness pair $(Y, y) \in R$. 2) The relation is poly-time decidable. 3) For all PPT adversaries $\mathcal{A}$ there exists a negligible function $\text{negl}$, such that:
L000397 | 
L000398 | $$
L000399 | \Pr \left[ (Y, y^*) \in R \mid \begin{array}{l} (Y, y) \leftarrow \text{GenR}(1^\lambda), \\ y^* \leftarrow \mathcal{A}(Y) \end{array} \right] \le \text{negl}(\lambda),
L000400 | $$
L000401 | 
L000402 | In an adaptor signature scheme, for any statement $Y \in L_R$, a signer holding a secret key can produce a *pre-signature* w.r.t. $Y$ on any message $m$. Such a pre-signature can be *adapted* into a valid full signature on $m$ if and only if the adaptor knows a witness for $Y$. Moreover, if such a valid signature is produced, it must be possible to extract the witness for $Y$ given the pre-signature and the adapted signature. Next, we formally define the two-party adaptor signature scheme with aggregatable public keys.
L000403 | 
L000404 | **Definition 2 (Two-Party Adaptor Signature Scheme with Aggregatable Public Keys [16]).** A two-party adaptor signature scheme with aggregatable public keys is defined w.r.t. a hard relation $R$ and a two-party signature scheme with aggregatable public keys $\Sigma_2 = (\text{Setup}, \text{KGen}, \Pi_{\text{Sig}}, \text{KAgg}, \text{Vf})$. It is run between parties $P_0, P_1$ and consists of a tuple $\Xi_2^{R,\Sigma} = (\Pi_{\text{PreSig}}, \text{Adapt}, \text{PreVf}, \text{Ext})$ of efficient protocols and algorithms defined as follows:
L000405 | 
L000406 | $\Pi_{\text{PreSig}}(\text{sk}_i, \text{sk}_{1-i}) (\text{pk}_0, \text{pk}_1, m, Y)$: is an interactive protocol with input secret key $\text{sk}_i$ from party $P_i$ with $i \in \{0, 1\}$ and common message $m \in \{0, 1\}^*$, public keys $\text{pk}_0, \text{pk}_1$ and statement $Y \in L_R$, outputs a pre-signature $\hat{\sigma}$.
L000407 | 
L000408 | $\text{PreVf}(\text{apk}, m, Y, \hat{\sigma})$: is a DPT algorithm with input an aggregated public key apk, a message $m \in \{0, 1\}^*$, a statement $Y \in L_R$ and a pre-signature $\hat{\sigma}$, outputs bit $b$.
L000409 | 
L000410 | $\text{Adapt}(\text{apk}, \hat{\sigma}, y)$: is a DPT algorithm with input an aggregated public key apk, pre-signature $\hat{\sigma}$ and witness $y$, outputs a signature $\sigma$.
L000411 | 
L000412 | $\text{Ext}(\text{apk}, \sigma, \hat{\sigma}, Y)$: is a DPT algorithm with input an aggregated public key apk, a signature $\sigma$, pre-signature $\hat{\sigma}$ and statement $Y \in L_R$, outputs a witness $y$ s.t. $(Y, y) \in R$, or $\perp$.
L000413 | 
L000414 | In addition to the standard signature correctness, an adaptor signature scheme has to satisfy *pre-signature correctness*. Informally, it says that an honestly generated pre-signature w.r.t. a statement $Y \in L_R$ is valid and can be adapted into a valid signature from which a witness for $Y$ can be extracted.
L000415 | <!-- page 0007 end -->
L000416 | 
L000417 | <!-- page 0008 start -->
L000418 | ![](figures/picture_p0008_02.png)
L000419 | 
L000420 | Figure 7: Ideal functionality $\mathcal{G}_{\text{Cond}}^{R, f_{\text{merge}}}$.
L000421 | 
L000422 | We review the security properties of a two-party adaptor signature scheme with aggregatable public keys: *Unforgeability* resembles two-party existential unforgeability under chosen message attacks (2-EUF-CMA) but additionally requires that producing a forgery $\sigma$ for some message $m$ is hard even given a pre-signature on $m$ w.r.t. a random statement $Y \in L_R$. Allowing the adversary to learn a pre-signature on the forgery message $m$ is crucial as for our applications unforgeability needs to hold even in case the adversary learns a pre-signature for $m$ without knowing a witness for $Y$.
L000423 | 
L000424 | *Pre-signature adaptability* requires that any valid pre-signature w.r.t. $Y$ (possibly produced by a malicious signer) can be adapted into a valid signature using the witness $y$ with $(Y, y) \in R$.
L000425 | 
L000426 | Finally, *witness extractability* guarantees that a valid signature/pre-signature pair $(\sigma, \hat{\sigma})$ for a message/statement pair $(m, Y)$ can be used to extract the corresponding witness $y$ of $Y$.
L000427 | 
L000428 | We formally define these properties in the full version [29]. Combining the three properties described above, we can define a secure adaptor signature scheme as follows.
L000429 | 
L000430 | **Definition 3 (Secure Two-Party Adaptor Signature Scheme).** A two-party adaptor signature scheme with aggregatable public keys $\Xi_2^{R,\Sigma}$ is secure if it is 2-aEUF-CMA secure, two-party pre-signature adaptable and two-party witness extractable.
L000431 | 
L000432 | Finally, we review the Universal Composability (UC) framework, which we use in our framework LedgerLocks. We briefly overview the notion of secure realization in UC framework [11]. Intuitively, a protocol realizes an ideal functionality if any distinguisher, i.e., the environment, cannot distinguish between a real run of the protocol and a simulated interaction with the ideal functionality.
L000433 | 
L000434 | Let $\pi$ be a protocol. The output of an environment $\mathcal{E}$ interacting with protocol $\pi$ and an adversary $\mathcal{A}$, on input the security parameter $1^\lambda$ and auxiliary input $z$, is denoted as $\text{EXEC}_{\pi, \mathcal{A}, \mathcal{E}}(1^\lambda, z)$. Let $\phi_F$ be the ideal protocol for an ideal functionality $\mathcal{F}$, i.e., $\phi_F$ is a trivial protocol in which the parties simply forward their inputs to the
L000435 | 
L000436 | ![](figures/picture_p0008_11.png)
L000437 | 
L000438 | Figure 8: Protocol $\Pi_{\text{Cond}}^{R_{\text{DLOG}}}$.
L000439 | 
L000440 | ideal functionality $\mathcal{F}$. The output of an environment $\mathcal{E}$ interacting with protocol $\phi_F$ and an adversary $\mathcal{S}$ (also called the simulator), on input the security parameter $1^\lambda$ and auxiliary input $z$, is denoted as $\text{EXEC}_{\phi_F, \mathcal{S}, \mathcal{E}}(1^\lambda, z)$.
L000441 | 
L000442 | The main security notion of the UC framework informally says that if a protocol $\pi$ UC-realizes an ideal functionality $\mathcal{F}$, then any attack that can be carried out against the real-world protocol $\pi$ can also be carried out against the ideal protocol $\phi_F$.
L000443 | 
L000444 | **Definition 4 (UC Security).** We say a protocol $\pi$ UC-realizes an ideal functionality $\mathcal{F}$, if for every adversary $\mathcal{A}$ there exists an adversary $\mathcal{S}$ such that
L000445 | 
L000446 | $$
L000447 | \left\{ \text{EXEC}_{\pi, \mathcal{A}, \mathcal{E}}(1^{\lambda}, z) \right\}_{z \in \{0,1\}^*} \approx_c \left\{ \text{EXEC}_{\phi_F, \mathcal{S}, \mathcal{E}}(1^{\lambda}, z) \right\}_{z \in \{0,1\}^*}
L000448 | $$
L000449 | 
L000450 | (where $\approx_c$ denotes computational indistinguishability).
L000451 | 
L000452 | 5 GLOBAL CONDITIONS
L000453 | 
L000454 | In existing blockchain protocols, adaptor signatures and their associated conditions are analyzed within monolithic protocol descriptions. Here, we advocate for handling conditions in a modular fashion instead, using a standalone global functionality $\mathcal{G}_{\text{Cond}}$.
L000455 | 
L000456 | **Global conditions functionality.** We illustrate the (global) ideal functionality $\mathcal{G}_{\text{Cond}}$ for conditions in Figure 7. $\mathcal{G}_{\text{Cond}}$ is parameterized by a hard relation $R$ and merging function $f_{\text{merge}}$. $\mathcal{G}_{\text{Cond}}$ provides three interfaces: The individual conditions interface acts as a bulletin board for conditions created outside the ideal functionality, and just stores the input condition/opening (i.e., statement/witness) pair in the list $\mathcal{L}$. The merged conditions interface models the creation of a condition as the composition of two other conditions, where the concrete composition operations are given by $f_{\text{merge}}$. This function is split into an operation $+$ on witnesses and an operation $\cdot$ on statements, which need to satisfy that $(Y_1 \cdot Y_2, y_1 + y_2) \in R$ if both $(Y_1, y_1), (Y_2, y_2) \in R$. The open condition interface allows checking if a condition/opening pair is valid (i.e., is in $\mathcal{L}$).
L000457 | 
L000458 | **Global conditions protocol.** We describe the global conditions protocol $\Pi_{\text{Cond}}$ in Figure 8 for DLOG. The protocol is parameterized with a group description $(\mathbb{G}, g, q)$ and the discrete logarithm (DLOG) relation $R_{\text{DLOG}}$ over it, i.e., $(Y, y) \in R_{\text{DLOG}} \iff Y = g^y$. We
L000459 | 
L000460 | Picture OCR: picture_p0008_02
L000461 | 
L000462 | [Begin picture OCR: picture_p0008_02]
L000463 | Ideal Functionality $\mathcal{G}_{\text{Cond}}^{R, f_{\text{merge}}}$
L000464 | 
L000465 | The functionality interacts with an adversary $\mathcal{S}$ and set of parties $\mathcal{P} = \{P_1, \dots, P_n\}$. Additionally, the functionality maintains a list $\mathcal{L}$ that is indexed by conditions and stores their corresponding openings. The functionality is parameterized by a hard relation $R$ and a function $f_{\text{merge}}$ for which the following invariant holds: $(Y_1, y_1) \in R \wedge (Y_2, y_2) \in R \implies (f_{\text{merge}}(\text{stmt}, R, (Y_1, Y_2)), f_{\text{merge}}(\text{wit}, R, y_1, y_2)) \in R$
L000466 | 
L000467 | **Individual Conditions:** Upon receiving (create-ind-cond, sid, $(Y, y)$) from some party $P$, check if $(Y, y) \in R$. If not, then ignore this request. Else, set $\mathcal{L}[Y] := y$ and send (created-ind-cond, sid, $Y$) to $P$ and $\mathcal{S}$.
L000468 | 
L000469 | **Merged Conditions:** Upon receiving (create-merged-cond, sid, $(Y_1, Y_2)$) from some party $P$ check if $\mathcal{L}[Y_1] = \perp$ or $\mathcal{L}[Y_2] = \perp$ and then ignore the request. Otherwise, set $Y^* := f_{\text{merge}}(\text{stmt}, R, (Y_1, Y_2))$, set $y^* := f_{\text{merge}}(\text{wit}, R, (\mathcal{L}[Y_1], \mathcal{L}[Y_2]))$, set $\mathcal{L}[Y^*] := y^*$ and send (created-merged-cond, sid, $Y^*$) to $P$ and $\mathcal{S}$.
L000470 | 
L000471 | **Open Conditions:** Upon receiving (open-cond, sid, $(Y^*, y^*)$) from some party $P^*$, set $b := (\mathcal{L}[Y^*] \stackrel{?}{=} y^*)$ and send (opened-cond, sid, $b$) to $P^*$ and $\mathcal{S}$.
L000472 | [End picture OCR: picture_p0008_02]
L000473 | 
L000474 | Picture OCR: picture_p0008_11
L000475 | 
L000476 | [Begin picture OCR: picture_p0008_11]
L000477 | **Protocol** $\Pi_{\text{Cond}}^{R_{\text{DLOG}}}$
L000478 | 
L000479 | The protocol is parameterized by group description $(\mathbb{G}, g, q)$, and the corresponding discrete logarithm (DLOG) relation $R_{\text{DLOG}}$ over it, i.e., $(Y, y) \in R_{\text{DLOG}} \iff Y = g^y$.
L000480 | 
L000481 | **Individual Conditions:** Party $P$ upon receiving (create-ind-cond, sid, $(Y, y)$) from $\mathcal{E}$, checks if $(Y, y) \in R_{\text{DLOG}}$. If not, then ignores the request. Otherwise, returns $(Y, y)$.
L000482 | 
L000483 | **Merged Conditions:** Party $P$ upon receiving (create-and-cond, sid, $(Y_1, Y_2)$) from $\mathcal{E}$, compute $Y^* := Y_1 \cdot Y_2$ and return $Y^*$.
L000484 | 
L000485 | **Open Conditions:** Party $P$ upon receiving (open-cond, sid, $(Y^*, y^*)$) from $\mathcal{E}$, return $((Y^*, y^*) \stackrel{?}{\in} R_{\text{DLOG}})$.
L000486 | 
L000487 | **Definition of $f_{\text{merge}}$:**
L000488 | 
L000489 | $$
L000490 | f_{\text{merge}}(stmt, R, (Y_1, Y_2)) := Y_1 \cdot Y_2
L000491 | $$
L000492 | 
L000493 | $$
L000494 | f_{\text{merge}}(wit, R, (y_1, y_2)) := y_1 + y_2
L000495 | $$
L000496 | [End picture OCR: picture_p0008_11]
L000497 | <!-- page 0008 end -->
L000498 | 
L000499 | <!-- page 0009 start -->
L000500 | ![](figures/picture_p0009_02.png)
L000501 | 
L000502 | Figure 9: Ideal functionality $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$.
L000503 | 
L000504 | assume that the group $\mathbb{G}$ is a DLOG-hard group here. The function $f_{\text{merge}}$ defines the witness operation (+) as addition and the statement operation (·) as the group operation.
L000505 | 
L000506 | In the case of individual conditions, the protocol checks if the input condition/opening pair (i.e., statement/witness pair for $R_{\text{DLOG}}$) is valid, and in such case, returns it. In the case of merged conditions, the protocol multiplies the inputted condition to form the merged condition, which gets returned by this process. Lastly, for opening conditions, the protocol validates the membership of input condition/opening (i.e., statement/witness) pair in the relation $R_{\text{DLOG}}$, and returns the output bit $b$.
L000507 | 
L000508 | **Security.** The security of our construction is established with the following theorem. We provide a proof in the full version [29].
L000509 | 
L000510 | **Theorem 1.** Let $\mathbb{G}$ be a DLOG-hard group, then the protocol $\Pi_{\text{Cond}}^{R_{\text{DLOG}}}$ UC-realizes the ideal functionality $\mathcal{G}_{\text{Cond}}^{R, f_{\text{merge}}}$, for $R = R_{\text{DLOG}}$ and $f_{\text{merge}}$ as defined in Figure 8.
L000511 | 
L000512 | **Extensions.** Our model can be extended to account for further protocols to create and verify conditions. As an example, in the full version [29] we show an extension to account for additional combinations of conditions, e.g., 1-out-of-n. Note that the existing interfaces of $\mathcal{G}_{\text{Cond}}$ would stay unaffected by such extensions and, hence, proofs conducted with respect to the current version of
L000513 | 
L000514 | $\mathcal{G}_{\text{Cond}}$ remain valid. Moreover, it might be interesting to analyze constructions for other hard relations such as the RSA assumption (e.g., used in Guillou-Quisquater-based adaptor signature [16]) or the $R_{\text{SIS}}$ relation (as used in Dilithium-based adaptor signature [18]).
L000515 | 
L000516 | 6 UC ADAPTOR SIGNATURES
L000517 | 
L000518 | We first define an ideal functionality for adaptor signatures, which accounts for multiple keys per session and models two-party key generation (with public key aggregation) and signing. Then, we show that any two-party adaptor signature scheme with aggregatable public keys $\Xi_2^{R, \Sigma}$ securely realizes our ideal functionality.
L000519 | 
L000520 | **Two-party adaptor signature functionality.** Our functionality $\mathcal{F}_{\text{AdaptSig}}$ (c.f. Figure 9) extends the digital signature functionality in [21] to adaptor signatures by considering a hard relation $R$ and a deterministic adaptation function $f_{\text{adapt}}$. Furthermore, it accounts for multiple keys per session and models 2-party key generation (with public key aggregation) and the 2-party signing protocol.
L000521 | 
L000522 | The functionality captures the expected correctness and security properties of a two-party adaptor signature as described in §4. More precisely, it captures completeness and consistency, along with (two-party) unforgeability and witness extractability. Pre-signature correctness and adaptability are captured with the help of the function $f_{\text{adapt}}$ and global conditions functionality $\mathcal{G}_{\text{Cond}}$.
L000523 | 
L000524 | Picture OCR: picture_p0009_02
L000525 | 
L000526 | [Begin picture OCR: picture_p0009_02]
L000527 | Ideal Functionality $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$
L000528 | 
L000529 | The functionality is parameterized by a hard relation $R$ and an adaptation function $f_{\text{adapt}}$. It maintains the list $\mathcal{K}$ that stores all generated keys; the list $Q$ that stores tuples $(m, \sigma, v, f)$ representing message, signature, key and a verification flag, and the list $\mathcal{P}$ that stores tuples $(m, \hat{\sigma}, \sigma, v, Y, y, f)$ representing message, pre-signature, signature, key, condition, witness, and pre-verification flag. All lists are indexed by a session identifier and are initially set to $\emptyset$.
L000530 | 
L000531 | **Key Generation:** Upon receiving (keygen, sid) from $P_0$ and $P_1$, verify that $sid = (P_0, P_1, sid')$ for some $sid'$. If not, ignore the request. Else, send (keygen, sid) to $S$. Upon receiving (verification-key, sid, $v$) from $S$, add $v$ into $\mathcal{K}[sid]$ and send (verification-key, sid, $v$) to $P_0$ and $P_1$.
L000532 | 
L000533 | **Adaptation:** Upon receiving (adapt, sid, $\hat{\sigma}$, $v$, $y$) from some party $P$, check if there is an entry $\ell := (m, \hat{\sigma}, \perp, v, Y, \perp, 1) \in \mathcal{P}[sid]$. If not, then ignore this request. Else, send (open-cond, sid, $(Y, y)$) to $\mathcal{G}_{\text{Cond}}^{R, f_{\text{merge}}}$. Upon receiving (opened-cond, sid, $b$), if $b = 0$, then abort. Else set $\sigma := f_{\text{adapt}}(\hat{\sigma}, y)$ and update $\ell$ as $(m, \hat{\sigma}, \sigma, v, Y, y, 1)$ in $\mathcal{P}[sid]$, add $(m, \sigma, v, 1)$ into $Q[sid]$, and send (adapted-signature, sid, $\sigma$) to $P$. (This guarantees pre-signature adaptability: any valid pre-signature $\hat{\sigma}$ can be adapted into a valid full signature $\sigma$ using the witness $y$.)
L000534 | 
L000535 | **Extraction:** Upon receiving (extract, sid, $\sigma$, $\hat{\sigma}$, $v$) from some party $P$, check if there is an entry $(m, \hat{\sigma}, \sigma, v, Y, y, 1)$ in $\mathcal{P}[sid]$. If not, then send (witness, sid, $\perp$) to $P$, otherwise, send (witness, sid, $y$) to $P$. (This guarantees witness extractability: any valid signature/pre-signature pair $(\sigma, \hat{\sigma})$ can be used to extract the corresponding witness $y$.)
L000536 | 
L000537 | **(Pre-)Signature Generation:** Upon receiving (sign, sid, $m, v, Y, \text{type}$) from $P_0$ and $P_1$, verify that $sid = (P_0, P_1, sid')$ for some $sid'$ and $v \in \mathcal{K}[sid]$. If not, ignore the request. Else, send (sign, sid, $m, v, Y, \text{type}$) to $S$. Upon receiving (signature, sid, $m, \sigma$) from $S$,
L000538 | 
L000539 | * if type = signature and $(m, \sigma, v, 0) \notin Q[sid]$, then add $(m, \sigma, v, 1)$ into $Q[sid]$;
L000540 | 
L000541 | * if type = pre-signature and $(m, \sigma, \perp, v, Y, \perp, 0) \notin \mathcal{P}[sid]$, then add $(m, \hat{\sigma} := \sigma, \perp, v, Y, \perp, 1)$ into $\mathcal{P}[sid]$.
L000542 | 
L000543 | If any of the above checks fail, then output an error and halt. Otherwise, output (signature, sid, $\sigma$) to $P_0$ and $P_1$.
L000544 | 
L000545 | **(Pre-)Signature Verification:** Upon receiving (verify, sid, $m, \sigma, v, Y, \text{type}$) from some party $P$, send (verify, sid, $m, \sigma, v, Y, \text{type}$) to $S$. Upon receiving (verified, sid, $m, \phi$) from $S$, do the following:
L000546 | 
L000547 | * If $v \in \mathcal{K}[sid]$, and $(m, \sigma, v, 1) \in Q[sid]$ (if type = signature) or $(m, \hat{\sigma} := \sigma, \cdot, v, Y, \cdot, 1) \in \mathcal{P}[sid]$ (if type = pre-signature), then set $f = 1$. (This condition guarantees completeness: if the verification key $v$ is registered before and $\sigma$ is a legitimately generated (pre-)signature for $m$, then the verification succeeds.)
L000548 | 
L000549 | * Else, if $v \in \mathcal{K}[sid]$, the signers are not corrupted, and $(m, \sigma', v, 1) \notin Q[sid]$ (if type = signature) or $(m, \sigma', \cdot, v, Y, \cdot, 1) \notin \mathcal{P}[sid]$ (if type = pre-signature) for any $\sigma'$, then set $f = 0$ and add $(m, \sigma, v, 0)$ into $Q[sid]$ (if type = signature) or add $(m, \hat{\sigma} := \sigma, \perp, v, Y, \perp, 0)$ into $\mathcal{P}[sid]$ (if type = pre-signature). (This condition guarantees unforgeability: if $v$ is one of the registered keys, the signers are not corrupted and never (pre-)signed $m$, then the verification fails.)
L000550 | 
L000551 | * Else, if there exists $(m, \sigma, v, f') \in Q[sid]$ (if type = signature) or $(m, \hat{\sigma} := \sigma, \cdot, v, Y, \cdot, f') \in \mathcal{P}[sid]$ (if type = pre-signature), then set $f = f'$. (This guarantees consistency: all verification requests with identical parameters will result in the same answer.)
L000552 | 
L000553 | * Else, set $f = \phi$, add $(m, \sigma, v, \phi)$ into $Q[sid]$ (if type = signature) or add $(m, \hat{\sigma} := \sigma, \perp, v, Y, \perp, \phi)$ into $\mathcal{P}[sid]$ (if type = pre-signature). Output (verified, sid, $m, f$) to $P$.
L000554 | [End picture OCR: picture_p0009_02]
L000555 | <!-- page 0009 end -->
L000556 | 
L000557 | <!-- page 0010 start -->
L000558 | The parametrization with $f_{adapt}$ is required to stay fully modular with respect to $\mathcal{G}_{Cond}$. By using $\mathcal{G}_{Cond}$ in a modular fashion, we do not make any assumption about the creation of conditions, and in particular about which protocol parties know the witness for a condition. However, for parties knowing the witness $y$, the presignature $\hat{\sigma}$ and the corresponding adapted signature $\sigma = f_{adapt}(\hat{\sigma}, y)$ are distinctly connected. For showing that a protocol $\Pi_{AdaptSig}$ UC-realizes $\mathcal{F}_{AdaptSig}$ without assuming any knowledge about which party knows $y$, we need to ensure that signatures created via $\mathcal{F}_{AdaptSig}$'s adaptation interface cannot be distinguished from those created through the adaptation algorithm (even for parties knowing $y$). If we would let the simulator choose $\sigma$ at this point (as one would usually do in such cases), the simulator could not be guaranteed to know $y$, nor to complete the signature adequately (without leaking $y$ or making an assumption on condition generation). Consequently, we need to let $\mathcal{F}_{AdaptSig}$ compute the correct signature based on $y$, to which end we must fix $f_{adapt}$.
L000559 | 
L000560 | **Two-party adaptor signature protocol and security.** We describe how to translate a two-party adaptor signature scheme with aggregatable public keys (from identification scheme) $\Xi_2^{R,\Sigma}$ into a protocol $\Pi_{AdaptSig}$ in the full version [29]. Note that the construction is parametric with respect to $\mathcal{G}_{Cond}$ where $\mathcal{G}_{Cond}$ needs to support the relation $R$ of $\Xi_2^{R,\Sigma}$. The security is established with the following theorem, which we prove in the full version [29].
L000561 | 
L000562 | **Theorem 2.** Let $\Xi_2^{R,\Sigma}$ be a secure two-party adaptor signature scheme with aggregatable public keys (from identification scheme) that is composed of a hard relation $R$ and a secure two-party signature scheme $\Sigma_2$, then $\Pi_{AdaptSig}$ UC-realizes the ideal functionality $\mathcal{F}_{AdaptSig}$.
L000563 | 
L000564 | **Modeling privacy of adaptor signatures in UC.** We note that our adaptor signature functionality from Figure 9 does not model any privacy property. We discuss the reason for it here and refer to the full version [29] for game-based privacy notions.
L000565 | 
L000566 | Capturing a privacy property (e.g., that the freshly computed signatures and adapted ones are indistinguishable or that the signature does not reveal any information about the corresponding witness used) for two-party adaptor signatures is difficult because it inherently only holds against a third party not involved in (pre-)signature generation and only sees the final signature. However, in the UC security proof we need to consider that the parties actually involved in the two-party (pre-)signing are adversarial, hence, such a third-party privacy notion is not provable.
L000567 | 
L000568 | More technically, in order to model such a privacy notion we need the simulator $S$ to produce a valid full signature $\sigma$ without having access to the corresponding witness $y$. One potential way to achieve this is inside the adaptation interface of $\mathcal{F}_{AdaptSig}$ to make a call to the simulator $S$, and let $S$ return a fresh full signature $\sigma'$ that is independent of the witness $y$. Then, we can argue that $\sigma'$ is indistinguishable from a full signature $\sigma$, which is obtained by adapting a pre-signature $\hat{\sigma}$ with the witness $y$. However, since we are in the two-party adaptor signatures setting, it means that during the simulation we have to assume that one of the two parties involved in (pre-)signature generation is corrupted. Though, if one of the (pre-)signers is adversarial, then it is trivial for the adversary to distinguish different protocol runs, and hence, different signatures, since it is itself involved in the protocol execution.
L000569 | 
L000570 | 7 LOCK-ENABLING LEDGER
L000571 | 
L000572 | We model a realistic ledger supporting AS-locked transactions as an ideal functionality $\mathcal{G}_{LedgerLocks}$. Figure 10 shows how $\mathcal{G}_{LedgerLocks}$ is constructed from the base ledger $\mathcal{G}_{Ledger}$ defined in [8].
L000573 | 
L000574 | **Lock-enabling ledger functionality.** We formally describe functionality $\mathcal{G}_{LedgerLocks}$ in Figure 11. $\mathcal{G}_{LedgerLocks}$ builds upon $\mathcal{G}_{Ledger}$ by adding interfaces, introducing an additional state, and refining the transaction validation check (by instantiating the predicate isValidTx). $\mathcal{G}_{LedgerLocks}$ keeps three lists to model account management ($\mathcal{L}_{AccId}$), authorization ($\mathcal{L}_{Auths}$) and locking of transactions ($\mathcal{L}_{TxsCond}$). The new validity predicate CheckCond operates on transactions of the form $(\mathcal{A}, tx')$ where $\mathcal{A}$ denotes the set of accounts controlling the transaction $tx'$. For checking the validity of a transaction, it checks $\mathcal{L}_{Auths}$ for authorization of all accounts in $\mathcal{A}$ and invokes CheckBase for further validity checks. In addition to the interfaces for submitting and reading transactions provided by $\mathcal{G}_{Ledger}$, $\mathcal{G}_{LedgerLocks}$ provides five interfaces: The account generation interface allows multiple parties to jointly generate an account (added to $\mathcal{L}_{AccId}$). Although the ideal functionality models multi-party account generation, we note that in our protocol in Figure 12, we only consider two-party account generation as this is sufficient for our envisioned applications. Moreover, a transaction can have several accounts associated to it, contributing to the generality of the ideal functionality definition. In particular, this allows for modeling UTXO-style cryptocurrencies, where a transaction refers to multiple inputs, which may be controlled by different accounts.
L000575 | 
L000576 | The transaction locking interface allows the parties owning an account to jointly create an authorization for a transaction, which is locked under a specified condition and can only be released using the opening information for this condition. This authorization is recorded in $\mathcal{L}_{TxsCond}$. The transaction release interface allows a party controlling the respective account and knowing the opening information of the condition to submit a locked transaction to the ledger, moving the transaction from $\mathcal{L}_{TxsCond}$ to $\mathcal{L}_{Auths}$. The witness signaling interface allows the account parties to extract the condition witness from the published AS-locked transaction.
L000577 | 
L000578 | One subtlety in our model here is that witness signaling is only enabled when the previously released transaction is added to the ledger. Only then we can guarantee that any party (involved in its creation) would have seen both the AS-locked transaction and the released transaction. We model this by checking whether the
L000579 | 
L000580 | ![](figures/picture_p0010_13.png)
L000581 | 
L000582 | Figure 10: Realization of $\mathcal{G}_{LedgerLocks}$ from $\mathcal{G}_{Ledger}$, $\mathcal{F}_{AdaptSig}$.
L000583 | 
L000584 | Picture OCR: picture_p0010_13
L000585 | 
L000586 | [Begin picture OCR: picture_p0010_13]
L000587 | R
L000588 | 
L000589 | $f_{\text{merge}}$
L000590 | 
L000591 | $G_{\text{Cond}}$
L000592 | 
L000593 | R
L000594 | 
L000595 | $f_{\text{adapt}}$
L000596 | 
L000597 | $F_{\text{AdaptSig}}$
L000598 | 
L000599 | verify
L000600 | 
L000601 | $G_{\text{Ledger}}$
L000602 | 
L000603 | CheckAdapt($tx^*$, state)
L000604 | 
L000605 | CheckBase($tx$, state)
L000606 | 
L000607 | open-cond
L000608 | 
L000609 | open-cond
L000610 | 
L000611 | $G_{\text{LedgerLocks}}$
L000612 | 
L000613 | $\Pi_{\text{LedgerLocks}}$
L000614 | 
L000615 | presign
L000616 | 
L000617 | adapt
L000618 | 
L000619 | extract
L000620 | 
L000621 | $tx^* = (tx, \vec{\sigma})$
L000622 | 
L000623 | submit
L000624 | 
L000625 | read
L000626 | 
L000627 | $G_{\text{LedgerLocks}}$
L000628 | 
L000629 | $G_{\text{Ledger}}$
L000630 | 
L000631 | CheckCond($tx$, state)
L000632 | 
L000633 | CheckBase($tx$, state)
L000634 | 
L000635 | submit
L000636 | 
L000637 | read
L000638 | 
L000639 | $G_{\text{Cond}}$
L000640 | 
L000641 | $F_{\text{AdaptSig}}$
L000642 | 
L000643 | $G_{\text{Cond}}$
L000644 | 
L000645 | $G_{\text{Ledger}}$
L000646 | 
L000647 | $G_{\text{LedgerLocks}}$
L000648 | 
L000649 | $G_{\text{Cond}}$
L000650 | [End picture OCR: picture_p0010_13]
L000651 | <!-- page 0010 end -->
L000652 | 
L000653 | <!-- page 0011 start -->
L000654 | ![](figures/picture_p0011_02.png)
L000655 | 
L000656 | **Figure 11: Ideal functionality $\mathcal{G}_{\text{LedgerLocks}}$.** Here, $\text{pt}_P$ is $P$'s pointer into the state, as defined for $\mathcal{G}_{\text{Ledger}}$ [8]. Moreover, $\text{inState}(\text{tx}, \text{state}) := \exists B \in \text{state}, \text{tx} \in \text{Blockify}^{-1}(B)$, where Blockify is a predicate to parse transactions into a block [8].
L000657 | 
L000658 | released transaction is in the ledger's view of the party invoking the witness signaling interface, which can be accessed by the ledger state variable, as defined in $\mathcal{G}_{\text{Ledger}}$. While an honest user is only guaranteed to learn the witness upon inclusion of the transaction in the ledger, a malicious user may learn the witness already upon the transaction's submission to the ledger. As motivated in §2, this situation may occur if the attacker controls both the user participating in the creation of the AS-locked transaction and a miner. We reflect this subtlety in the release interface: If any of the transaction's account owners is corrupted, the witness is immediately sent to the adversary. As shown in §2, modeling this behavior is crucial for an accurate security analysis of blockchain protocols.
L000659 | 
L000660 | **Lock-enabling ledger protocol.** Our lock-enabling ledger protocol $\Pi_{\text{LedgerLocks}}$ is defined in the $(\mathcal{F}_{\text{AdaptSig}}, \mathcal{G}_{\text{Ledger}})$-hybrid model and given in Figure 12. During account generation, parties obtain verification keys by making calls to the key generation interface of $\mathcal{F}_{\text{AdaptSig}}$. Analogously, authorization of transactions and locking of
L000661 | 
L000662 | transactions happen with a call to the signing interface of $\mathcal{F}_{\text{AdaptSig}}$, where in the latter case, only a pre-signature $\hat{\sigma}$ that is conditioned on $Y$ is computed, whereas in the former a full signature $\sigma$ over the transaction is computed. Releasing of transactions happens by calling the adaptation interface of $\mathcal{F}_{\text{AdaptSig}}$ with the witness (i.e., opening) $y$ of the corresponding condition (i.e., statement) $Y$ used during the locking procedure. Lastly, witness signaling calls the extraction interface of $\mathcal{F}_{\text{AdaptSig}}$, which returns witness $y$.
L000663 | 
L000664 | Finally, the validation predicate $\text{CheckAdapt}$ verifies the signatures attached to the transactions. Note that the instantiation of $\mathcal{G}_{\text{Ledger}}$ used for $\Pi_{\text{LedgerLocks}}$ differs from the one that $\mathcal{G}_{\text{LedgerLocks}}$ extends. More specifically, $\mathcal{G}_{\text{Ledger}}$ used in $\Pi_{\text{LedgerLocks}}$ operates on transactions of the form $\text{tx}^* = (\text{tx}, \vec{\sigma})$ that (in addition to the account identities of $\text{tx}$) hold the signatures $\vec{\text{Sig}}$ that $\text{CheckAdapt}$ verifies via $\mathcal{F}_{\text{AdaptSig}}$. To hide this difference in format from a distinguishing environment, $\Pi_{\text{LedgerLocks}}$ wraps the corresponding interfaces of $\mathcal{G}_{\text{Ledger}}$ for reading and submitting.
L000665 | 
L000666 | Picture OCR: picture_p0011_02
L000667 | 
L000668 | [Begin picture OCR: picture_p0011_02]
L000669 | The functionality interacts with an adversary $\mathcal{S}$ and a set of parties $\mathcal{P} = \{P_1, \dots, P_n\}$. It maintains a set of corrupted parties in $\mathcal{C}$. It uses $\mathcal{L}_{\text{AccId}}$ with entries of the form (AccountId, $(P_1, \dots, P_m)$), $\mathcal{L}_{\text{Auths}}$ with entries of the form (AccountId, tx), and $\mathcal{L}_{\text{TxsCond}}$ with entries of the form (sid, tx, $Y$, $\{y, \perp\}$). Moreover, we inherit the **read** and **submit** interfaces from $\mathcal{G}_{\text{Ledger}}$ of [8]
L000670 | 
L000671 | **Account Generation:** Upon receiving (create-account, sid, $(P_1, \dots, P_m)$) from $P$ do the following:
L000672 | 
L000673 | * For each $P_i$ in $(P_1, \dots, P_m)$: Send (acc-req, sid, $(P_1, \dots, P_m, P)$) to $P_i$ and receive (acc-rep, sid, $b_i$). If any $b_i = 0$, then ignore the request.
L000674 | 
L000675 | * Send (account-req, sid, $(P_1, \dots, P_m, P)$) to $\mathcal{S}$, and upon receiving a reply (account-rep, sid, AccountId), add (AccountId, $(P_1, \dots, P_m, P)$) in $\mathcal{L}_{\text{AccId}}$ and return (create-account, sid, AccountId) to all $P_1, \dots, P_m$ and $P$.
L000676 | 
L000677 | **Authorize TX:** Upon receiving (auth-tx, sid, tx, AccountId) from $P$, do the following:
L000678 | 
L000679 | * Extract the pair $\alpha := (\text{AccountId}, \{P^*\})$ from $\mathcal{L}_{\text{AccId}}$. If it does not exist, then ignore the request.
L000680 | 
L000681 | * Set auth-flag := 1. For $P_i \in \{P^*\} \setminus \{P\}$: Send (auth-req, sid, tx, $\alpha$) to $P_i$ and $\mathcal{S}$, and receive (auth-rep, sid, $b_i$) from $P_i$. If $b_i = 0$, set auth-flag := 0.
L000682 | 
L000683 | * If auth-flag = 1, store (AccountId, tx) in $\mathcal{L}_{\text{Auths}}$.
L000684 | 
L000685 | * Return (auth-tx, sid, auth-flag) to $P$.
L000686 | 
L000687 | **Lock TX:** Upon receiving (lock-tx, sid, tx, AccountId, $Y$) from $P$, do the following:
L000688 | 
L000689 | * Extract the pair $\alpha := (\text{AccountId}, \{P^*\})$ from $\mathcal{L}_{\text{AccId}}$. If it does not exist, then ignore the request.
L000690 | 
L000691 | * Set lock-flag := 1. For $P_i \in \{P^*\} \setminus \{P\}$: Send (lock-req, sid, tx, $\alpha, Y$) to $P_i$ and $\mathcal{S}$, and receive (lock-rep, sid, $b_i$) from $P_i$. If $b_i = 0$, set lock-flag := 0.
L000692 | 
L000693 | * If lock-flag = 1, store (AccountId, tx, $Y, \perp$) in $\mathcal{L}_{\text{TxsCond}}$.
L000694 | 
L000695 | * Return (lock-tx, sid, lock-flag) to $P$.
L000696 | 
L000697 | **Release TX:** Upon receiving (release-tx, sid, tx, AccountId, $Y, y$) from some party $P$, do the following:
L000698 | 
L000699 | * Extract the pair (AccountId, $\{P^*\}$) from $\mathcal{L}_{\text{AccId}}$. If it does not exist, then ignore the request.
L000700 | 
L000701 | * If $P \notin \{P^*\}$, then ignore the request.
L000702 | 
L000703 | * Extract the entry (AccountId, tx, $Y, \perp$) from $\mathcal{L}_{\text{TxsCond}}$. If it does not exist, then ignore the request.
L000704 | 
L000705 | * Invoke $\mathcal{G}_{\text{Cond}}^R$ on input (open-cond, sid, $(Y, y)$) and receive (opened-cond, sid, $b$).
L000706 | 
L000707 | * If $b = 1$, then replace (AccountId, tx, $Y, \perp$) with (AccountId, tx, $Y, y$) in $\mathcal{L}_{\text{TxsCond}}$, and store (AccountId, tx) in $\mathcal{L}_{\text{Auths}}$.
L000708 | 
L000709 | * Invoke (submit, sid, tx). Moreover, if $\exists P \in \{P^*\}$, such that $P \in \mathcal{C}$, then send (release-tx, sid, $y$) to $\mathcal{S}$.
L000710 | 
L000711 | * Return (release-tx, sid, $b$) to $P$.
L000712 | 
L000713 | **Signal Witness:** Upon receiving (signal-tx, sid, AccountId, tx, $Y$) from party $P$, do the following:
L000714 | 
L000715 | * Extract the pair (AccountId, $\{P^*\}$) from $\mathcal{L}_{\text{AccId}}$. If it does not exist, then ignore the request.
L000716 | 
L000717 | * If $P \notin \{P^*\}$, then ignore the request.
L000718 | 
L000719 | * Set $state_i := state|_{min\{ptp, |state|\}}$. Check if inState(tx, $state_i$). Otherwise, ignore the request.
L000720 | 
L000721 | * Extract the entry (AccountId, tx, $Y, w$) from $\mathcal{L}_{\text{TxsCond}}$, where $w := y$ or $w := \perp$. Otherwise, ignore the request.
L000722 | 
L000723 | * Return (signal-tx, sid, $w$) to $P$.
L000724 | 
L000725 | **Validate Predicate:** Our predicate CheckCond(tx, state) instantiates isValidTx(tx, state) from [8] as follows:
L000726 | 
L000727 | * Parse $tx := (\mathbb{A}, tx')$. Then, for AccountId$_i \in \mathbb{A}$: Set $b_{1,i} := ((\text{AccountId}_i, tx) \in \mathcal{L}_{\text{Auths}})$.
L000728 | 
L000729 | * Set $b_2 := \text{CheckBase}(tx, state)$.
L000730 | 
L000731 | * Return $b_{1,1} \wedge \dots \wedge b_{1,|\mathbb{A}|} \wedge b_2$.
L000732 | [End picture OCR: picture_p0011_02]
L000733 | <!-- page 0011 end -->
L000734 | 
L000735 | <!-- page 0012 start -->
L000736 | ![](figures/picture_p0012_02.png)
L000737 | 
L000738 | Figure 12: Protocol $\Pi_{\text{LedgerLocks}}^{R}$ in the $(\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}, \mathcal{G}_{\text{Ledger}})$-hybrid world.
L000739 | 
L000740 | **Security.** The security of conditional ledger is captured with the theorem below, which we prove in the full version [29].
L000741 | 
L000742 | **Theorem 3.** The protocol $\Pi_{\text{LedgerLocks}}$ UC-realizes $\mathcal{G}_{\text{LedgerLocks}}$, in the $(\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}, \mathcal{G}_{\text{Ledger}})$-hybrid model.
L000743 | 
L000744 | 8 LEDGERLOCKS APPLICATIONS
L000745 | 
L000746 | We demonstrate how to use LedgerLocks for modeling AS-based blockchain protocols. To this end, we first give a concrete example of an oracle-enabled atomic swap protocol that we express with the help of LedgerLocks. Finally, we provide a general recipe for working with LedgerLocks to model and analyze blockchain protocols that are based on adaptor signatures.
L000747 | 
L000748 | 8.1 Case Study: Oracle-enabled Atomic Swaps
L000749 | 
L000750 | In the following, we consider the oracle-enabled atomic swap protocol, as described in §3. We provide the full protocol description in the full version [29]. Here, for illustrative purposes, Figures 14 and 15 show different phases of the protocol.
L000751 | 
L000752 | The key feature of LedgerLocks is that for describing an AS-based blockchain protocol such as the atomic swap protocol considered here, we only need to rely on the functionality $\mathcal{G}_{\text{Cond}}$ and instances of $\mathcal{G}_{\text{LedgerLocks}}$ representing the blockchains involved in the protocol. In particular, we do not need to make use of (adaptor) signatures because their utility is abstracted by the corresponding interfaces of $\mathcal{G}_{\text{LedgerLocks}}$. For the given protocol, we use two instances of $\mathcal{G}_{\text{LedgerLocks}}$ (called $\mathcal{A}$ and $\mathcal{B}$ here in the following) representing the
L000753 | 
L000754 | Picture OCR: picture_p0012_02
L000755 | 
L000756 | [Begin picture OCR: picture_p0012_02]
L000757 | **Protocol** $\Pi_{\text{LedgerLocks}}^{R}$
L000758 | 
L000759 | Each party has a list $\mathcal{K}$ with entries $(P, \text{vk})$, a list $\mathcal{P}$ with entries $(\text{tx}, \text{vk}, Y, \hat{\sigma})$, and a list $\mathcal{Q}$ with entries $(\text{tx}, \text{vk}, \sigma)$.
L000760 | 
L000761 | **Account Generation:** Party $P$ upon receiving (create-account, sid, $P'$) from $\mathcal{E}$:
L000762 | 
L000763 | * Party $P$: Compute $sid' := (\text{sid}, P, P')$, send ($sid'$) to $P'$, and invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (keygen, $sid'$). Receive (verification-key, sid, $\text{vk}$) from $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$, and store ($P', \text{vk}$) in $\mathcal{K}$.
L000764 | 
L000765 | * Party $P'$: Receive $sid'$ from $P$. Invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (keygen, $sid'$) and receive (verification-key, sid, $\text{vk}$). Store $(P, \text{vk})$ in $\mathcal{K}$.
L000766 | 
L000767 | **Authorize TX:** Party $P$ upon receiving (auth-tx, sid, tx, $P_0, P_1, \text{vk}$) from $\mathcal{E}$:
L000768 | 
L000769 | * Party $P$: Send (auth-req, sid, tx, $\{P_0, P_1\}$) to $P_0$ and $P_1$ and receive (auth-rep, sid, $f_b$) from each $P_b$. If $f_b = 0$, abort.
L000770 | 
L000771 | * Party $P$: Compute $sid' := (\text{sid}, P_0, P_1)$ and send ($sid'$, $\text{vk}$) to $P_0$ and $P_1$.
L000772 | 
L000773 | * Party $P_b$ (symmetrically party $P_{1-b}$): Receive ($sid'$, $\text{vk}$) from $P$. Parse $sid' := (\text{sid}, P_b, P_{1-b})$. Extract ($P_{1-b}, \text{vk}$) from $\mathcal{K}$, and otherwise abort. Invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (sign, $sid'$, tx, $\text{vk}$, $\perp$, signature) and receive (signature, $sid'$, $\sigma$). Store (tx, $\text{vk}$, $\sigma$) in $\mathcal{Q}$, and send $\sigma$ to $P$.
L000774 | 
L000775 | * Party $P$: Receive $\sigma$ from $P_b$ and $P_{1-b}$, store (tx, $\text{vk}$, $\sigma$) in $\mathcal{Q}$.
L000776 | 
L000777 | **Lock TX:** Party $P$ upon receiving (lock-tx, sid, tx, $Y, P_0, P_1, \text{vk}$) from $\mathcal{E}$:
L000778 | 
L000779 | * Party $P$: Send (pre-auth-req, sid, tx, $\{P_0, P_1\}$) to $P_0$ and $P_1$ and receive (auth-rep, sid, $f_b$) from each $P_b$. If $f_b = 0$, abort.
L000780 | 
L000781 | * Party $P$: Compute $sid' := (\text{sid}, P_0, P_1)$ and send ($sid'$, $\text{vk}$) to $P_0$ and $P_1$.
L000782 | 
L000783 | * Party $P_b$ (symmetrically party $P_{1-b}$): Receive ($sid'$, $\text{vk}$) from $P$. Parse $sid' := (\text{sid}, P_b, P_{1-b})$. Extract ($P_{1-b}, \text{vk}$) from $\mathcal{K}$, otherwise, abort. Invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (sign, $sid'$, tx, $\text{vk}$, $Y$, pre-signature) and receive (signature, $sid'$, $\hat{\sigma}$). Store (tx, $\text{vk}$, $Y$, $\hat{\sigma}$) in $\mathcal{P}$, and send $\hat{\sigma}$ to $P$.
L000784 | 
L000785 | * Party $P$: Receive $\hat{\sigma}$ from $P_b$ and $P_{1-b}$, and store (tx, $\text{vk}$, $Y$, $\hat{\sigma}$) in $\mathcal{P}$.
L000786 | 
L000787 | **Release TX:** Party $P$ upon receiving (release-tx, sid, tx, $Y, y, P, P', \text{vk}$) from $\mathcal{E}$:
L000788 | 
L000789 | * Party $P$: Compute $sid' := (\text{sid}, P, P')$, extract entry (tx, $\text{vk}$, $Y, \hat{\sigma}$) from $\mathcal{P}$, invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (adapt, $sid'$, $\hat{\sigma}$, $\text{vk}$, $y$), receive (adapted-signature, $sid'$, $\sigma$), and store (tx, $\text{vk}$, $\sigma$) in $\mathcal{Q}$.
L000790 | 
L000791 | * Invoke $\mathcal{G}_{\text{Ledger}}$ on input (submit, sid, (tx, $\sigma$)).
L000792 | 
L000793 | **Signal Witness:** Party $P$ upon receiving (signal-tx, sid, tx, $Y, \text{vk}$) from $\mathcal{E}$:
L000794 | 
L000795 | * Extract the entry (tx, $\text{vk}$, $Y, \hat{\sigma}$) from $\mathcal{P}$, otherwise abort.
L000796 | 
L000797 | * Invoke $\mathcal{G}_{\text{Ledger}}$ on input (read, sid) and receive the current state.
L000798 | 
L000799 | * Check if inState$((\text{vk}_1, \dots, \text{vk}_n), \text{tx}'), (\sigma_1, \dots, \sigma_n), \text{state}$) and $\text{vk}_i = \text{vk}$ for some $\text{vk}_i$, otherwise abort.
L000800 | 
L000801 | * Invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (extract, $\sigma_i, \hat{\sigma}, \text{vk}$), receive (witness, sid, $y$) and return $y$.
L000802 | 
L000803 | **Ledger Read:** Party $P$ upon receiving (read, sid) from $\mathcal{E}$, do the following:
L000804 | 
L000805 | * Invoke $\mathcal{G}_{\text{Ledger}}$ on input (read, sid) and receive the current state $state := \text{st}_1 || \dots || \text{st}_n$.
L000806 | 
L000807 | * $state' := \text{st}_1$. Then, for $\text{st}_2, \dots, \text{st}_n$: Extract $(\text{tx}_1, (\sigma_{1,1}, \dots, \sigma_{1,n})), \dots, (\text{tx}_m, (\sigma_{m,1}, \dots, \sigma_{m,n}'))$.
L000808 | 
L000809 | * Define new block content $\vec{x}' := \text{tx}_1 || \dots || \text{tx}_m$. Set $state' := state' || \text{Blockify}(\vec{x}')$ and return (read, sid, $state'$).
L000810 | 
L000811 | **Submit TX:** Party $P$ upon receiving (submit, sid, tx) from $\mathcal{E}$:
L000812 | 
L000813 | * Parse $tx := ((\text{vk}_1, \dots, \text{vk}_n), \text{tx}'), (\sigma_1, \dots, \sigma_n)$. For each pair $(\text{vk}_i, \sigma_i)$, invoke $\mathcal{F}_{\text{AdaptSig}}^{R, f_{\text{adapt}}}$ on input (verify, sid, tx, $\sigma_i, \text{vk}_i, \perp$, signature), receive (verified, sid, tx, $f_i$), and set $b_{1,i} := f_i$.
L000814 | 
L000815 | * Set $b_2 := \text{CheckBase}((\text{vk}_1, \dots, \text{vk}_n), \text{tx}'), \text{state}$ and return $b_{1,1} \wedge \dots \wedge b_{1,n} \wedge b_2$.
L000816 | [End picture OCR: picture_p0012_02]
L000817 | <!-- page 0012 end -->
L000818 | 
L000819 | <!-- page 0013 start -->
L000820 | two blockchains between which assets shall be swapped. Thanks to the generality of LedgerLocks, $\mathcal{G}_{\text{LedgerLocks}}$ can easily be instantiated to support additional blockchain features such as scripting capabilities by instantiating the CheckBase predicate. For modeling the atomic swap protocol from §3, the underlying blockchains need to support timelocks. A timelock of a transaction ensures that this particular transaction can only be included starting from a certain *blockheight*. The blockheight denotes the number of blocks in the blockchain and can be accessed through the variable state of $\mathcal{G}_{\text{LedgerLocks}}$ (which is inherited from $\mathcal{G}_{\text{Ledger}}$). To obtain $\mathsf{A}$ and $\mathsf{B}$ with timelock support from $\mathcal{G}_{\text{LedgerLocks}}$, we fix their transaction format to pairs of the form $(\text{tx''}, \text{tl})$, where $\text{tl}$ denotes the timelock and by defining their CheckBase predicate as follows to support the timelock check:
L000821 | 
L000822 | $$
L000823 | \text{CheckBase}((\mathsf{A}, (\text{tx''}, \text{tl})), \text{state}) := |\text{state}| \ge \text{tl} \\ \wedge \text{CheckBase}^{\mathcal{C}}((\mathsf{A}, \text{tx''}), \text{state})
L000824 | $$
L000825 | 
L000826 | For generality, we again only specify checks for the desired feature and leave further validity checks to another ledger-specific predicate $\text{CheckBase}^{\mathcal{C}}$.
L000827 | 
L000828 | Figure 14 shows the setup phase of the atomic swap protocol. Both parties initially know the oracle condition $Y_O$, which is assumed to be registered in $\mathcal{G}_{\text{Cond}}$. In the first step, Alice constructs the locking condition $Y^*$ by merging a newly created individual condition $Y$ and the oracle condition $Y_O$ using $\mathcal{G}_{\text{Cond}}$. Next, Alice and Bob create joint accounts on the two ledgers $\mathsf{A}$ and $\mathsf{B}$. Based on these accounts, both of them prepare three kinds of transactions: (1) a deposit transaction $dtx$ (which spends funds of the corresponding party to the joint account), (2) a claim transaction $ctx$ (which transfers the deposit from the joint account to the other user), and (3) a refund transaction $rtx$ (which transfers the deposit back to the original owner). Importantly, $ctx_A$ and $rtx_B$ (along with $ctx_B$ and $rtx_A$, respectively) are conflicting transactions, which can only be spent with authorization from the joint account. Conflicting means that only one out of them can be published in the ledger. To establish an order on the transaction execution, the refund transactions are equipped with a timelock $h$. These timelocks will ensure that Alice will always have enough time to safely claim $ctx_A$ and that Bob will always have enough time to claim $ctx_B$ once $ctx_A$ has been claimed. The corresponding property is checked by the predicate safe, which is formally defined in Figure 13. The safe predicate accounts for the fact that $\mathsf{A}$ and $\mathsf{B}$ are independent blockchains that can provide different inclusion guarantees and proceed at different block creation rates. Inherited from $\mathcal{G}_{\text{Ledger}}$, the relevant behavior of a $\mathcal{G}_{\text{LedgerLocks}}$ instance $\mathcal{C}$ is determined by the parameters $\text{windowsize}^{\mathcal{C}}$ (the maximum amount of blocks that an honest user can be lacking behind the current state of the blockchain), $\text{minTime}^{\mathcal{C}}_{\text{window}}$ (the minimal amount of time for including $\text{windowsize}^{\mathcal{C}}$ blocks) and $\text{maxTime}^{\mathcal{C}}_{\text{window}}$ (the maximal amount
L000829 | 
L000830 | $$
L000831 | \begin{aligned} \text{ub}_{\mathcal{C}_1 \to \mathcal{C}_2}(n) &= \left[ \left[ \frac{n}{\text{windowsize}^{\mathcal{C}_1}} \right] \cdot \frac{\text{maxTime}^{\mathcal{C}_1}_{\text{window}}}{\text{minTime}^{\mathcal{C}_2}_{\text{window}}} \right] \cdot \text{windowsize}^{\mathcal{C}_2} \\ \text{safe}(h_A, h_B, n_A, n_B) &= h_B < n_B + \text{ub}_{\mathsf{A} \to \mathsf{B}}(\#^{\mathsf{A}}_{\text{safe}}) + 2 \cdot \#^{\mathsf{B}}_{\text{safe}} \\ &\wedge h_A < n_A + \text{ub}_{\mathsf{B} \to \mathsf{A}}(h_B + \#^{\mathsf{B}}_{\text{safe}} - n_B) + \#^{\mathsf{A}}_{\text{safe}} \end{aligned}
L000832 | $$
L000833 | 
L000834 | Figure 13: Notions for safe timelocks in atomic swaps.
L000835 | 
L000836 | ![](figures/picture_p0013_08.png)
L000837 | 
L000838 | Figure 14: Setup of the Atomic Swap. inState is a predicate checking for the inclusion of a transaction in the ledger state. $dtx_U$, $ctx_U$, and $rtx_U$ denote constructors for the deposit, claim, and refund transactions of user $U$.
L000839 | 
L000840 | of time for including $\text{windowsize}^{\mathcal{C}}$ blocks). Based on these parameters, we can define $\#^{\mathcal{C}}_{\text{safe}} = 5 \cdot \text{windowsize}^{\mathcal{C}}$ to be the maximal
L000841 | 
L000842 | Picture OCR: picture_p0013_08
L000843 | 
L000844 | [Begin picture OCR: picture_p0013_08]
L000845 | **Setup**
L000846 | 
L000847 | $$
L000848 | \text{Alice}(aID_A, Y_O)
L000849 | $$
L000850 | 
L000851 | $$
L000852 | \text{Bob}(aID_B, Y_O)
L000853 | $$
L000854 | 
L000855 | **Creation of joint condition**
L000856 | 
L000857 | $$
L000858 | (Y, y) \leftarrow \text{GenR}(1^{\lambda})
L000859 | $$
L000860 | 
L000861 | $$
L000862 | (\text{create-ind-cond, sid, } (Y, y))
L000863 | $$
L000864 | 
L000865 | $$
L000866 | (\text{create-merge-cond, sid, } (Y, Y_O))
L000867 | $$
L000868 | 
L000869 | $$
L000870 | (\text{create-merge-cond, sid, } Y^*)
L000871 | $$
L000872 | 
L000873 | $$
L000874 | \mathcal{G}_{\text{Cond}}^{\text{R}}[Y_O]
L000875 | $$
L000876 | 
L000877 | $$
L000878 | (Y, Y^*)
L000879 | $$
L000880 | 
L000881 | **check :**
L000882 | $$ Y^* = f_{\text{merge}}(\text{statement, R, } (Y, Y_O)) $$
L000883 | 
L000884 | $$
L000885 | (\text{create-account, sid, } (B))
L000886 | $$
L000887 | 
L000888 | $$
L000889 | (\text{create-account, sid, } aID_{AB}^A)
L000890 | $$
L000891 | 
L000892 | $$
L000893 | (\text{create-account, sid, } (B))
L000894 | $$
L000895 | 
L000896 | $$
L000897 | (\text{create-account, sid, } aID_{AB}^B)
L000898 | $$
L000899 | 
L000900 | $$
L000901 | (\text{create-account, sid, } (B, A))
L000902 | $$
L000903 | 
L000904 | $$
L000905 | (\text{create-account, sid, } aID_{AB}^A)
L000906 | $$
L000907 | 
L000908 | $$
L000909 | (\text{create-account, sid, } (B, A))
L000910 | $$
L000911 | 
L000912 | $$
L000913 | (\text{create-account, sid, } aID_{AB}^B)
L000914 | $$
L000915 | 
L000916 | $$
L000917 | (\text{create-account, sid, } (B, A))
L000918 | $$
L000919 | 
L000920 | $$
L000921 | (\text{create-account, sid, } aID_{AB}^B)
L000922 | $$
L000923 | 
L000924 | $$
L000925 | \begin{align*}
L000926 | & dtx_A \leftarrow (dtx_A[aID_A], 0) \\
L000927 | & ctx_B \leftarrow (ctx_B[dtx_A], 0) \\
L000928 | & rtx_A \leftarrow (rtx_A[dtx_A], h_A)
L000929 | \end{align*}
L000930 | $$
L000931 | 
L000932 | $$
L000933 | \begin{align*}
L000934 | & dtx_B \leftarrow (dtx_B[aID_B], 0) \\
L000935 | & ctx_A \leftarrow (ctx_A[dtx_B], 0) \\
L000936 | & rtx_B \leftarrow (rtx_B[dtx_B], h_B)
L000937 | \end{align*}
L000938 | $$
L000939 | 
L000940 | $$
L000941 | dtx_A, ctx_B, rtx_A
L000942 | $$
L000943 | 
L000944 | $$
L000945 | dtx_B, ctx_A, rtx_B
L000946 | $$
L000947 | 
L000948 | **Creation of joint accounts**
L000949 | 
L000950 | $$
L000951 | (\text{read, sid})
L000952 | $$
L000953 | 
L000954 | $$
L000955 | (\text{read, sid, state}^A, \text{state}^B)
L000956 | $$
L000957 | 
L000958 | **Validity check of timelocks**
L000959 | 
L000960 | $$
L000961 | \text{check :}
L000962 | $$
L000963 | 
L000964 | $$
L000965 | \text{safe}(h_A, h_B, \text{state}^A, \text{state}^B)
L000966 | $$
L000967 | 
L000968 | $$
L000969 | (\text{read, sid, state}^A, \text{state}^B)
L000970 | $$
L000971 | 
L000972 | **check :**
L000973 | $$ \text{safe}(h_A, h_B, \text{state}^A, \text{state}^B) $$
L000974 | 
L000975 | $$
L000976 | (\text{auth-tx, sid, } rtx_A, aID_{AB}^A)
L000977 | $$
L000978 | 
L000979 | $$
L000980 | (\text{auth-tx, sid, } b_r^A, aID_{AB}^A)
L000981 | $$
L000982 | 
L000983 | $$
L000984 | (\text{lock-tx, sid, } ctx_B, aID_{AB}^A, Y^*)
L000985 | $$
L000986 | 
L000987 | $$
L000988 | (\text{lock-tx, sid, } b_c^A, aID_{AB}^A)
L000989 | $$
L000990 | 
L000991 | $$
L000992 | (\text{auth-tx, sid, } rtx_B, aID_{AB}^B)
L000993 | $$
L000994 | 
L000995 | $$
L000996 | (\text{auth-tx, sid, } b_r^B, aID_{AB}^B)
L000997 | $$
L000998 | 
L000999 | $$
L001000 | (\text{lock-tx, sid, } ctx_A, aID_{AB}^B, Y^*)
L001001 | $$
L001002 | 
L001003 | $$
L001004 | (\text{lock-tx, sid, } b_c^B, aID_{AB}^B)
L001005 | $$
L001006 | 
L001007 | $$
L001008 | \text{check : } b_r^A \wedge b_r^B \wedge b_c^A \wedge b_c^B
L001009 | $$
L001010 | 
L001011 | $$
L001012 | (\text{auth-tx, sid, } dtx_A, aID_A)
L001013 | $$
L001014 | 
L001015 | $$
L001016 | (\text{submit, sid, } dtx_A)
L001017 | $$
L001018 | 
L001019 | $$
L001020 | (\text{read, sid})
L001021 | $$
L001022 | 
L001023 | $$
L001024 | (\text{read, sid, state}^A, \text{state}^B)
L001025 | $$
L001026 | 
L001027 | **Preauthorization of refund and claim transactions**
L001028 | 
L001029 | $$
L001030 | (\text{read, sid, state}^B)
L001031 | $$
L001032 | 
L001033 | $$
L001034 | \text{until : inState}(dtx_B, \text{state}^B) \\
L001035 | \wedge |\text{state}^B| < h_B - \#_{\text{safe}}^B
L001036 | $$
L001037 | 
L001038 | $$
L001039 | (\text{auth-tx, sid, } dtx_B, aID_B)
L001040 | $$
L001041 | 
L001042 | $$
L001043 | (\text{submit, sid, } dtx_B)
L001044 | $$
L001045 | 
L001046 | **Submission of deposit transactions**
L001047 | 
L001048 | $$
L001049 | \text{until : inState}(dtx_B, \text{state}^B) \\
L001050 | \wedge |\text{state}^B| < h_B - \#_{\text{safe}}^B
L001051 | $$
L001052 | [End picture OCR: picture_p0013_08]
L001053 | <!-- page 0013 end -->
L001054 | 
L001055 | <!-- page 0014 start -->
L001056 | amount of time that it takes an honest user on ledger $\mathbb{C}$ to include a transaction in reaction to a change in the blockchain state¹.
L001057 | 
L001058 | The function $ub_{\mathbb{C}_1 \to \mathbb{C}_2}$ computes an upper bound on the number of blocks that can be added in ledger $\mathbb{C}_2$ while $n$ blocks are added to $\mathbb{C}_1$. Using this, safe can check that given the current blockheight $n_B$ on ledger $\mathbb{B}$ there is still enough time to include transactions $dtx_A$ on $\mathbb{A}$ (taking up to $ub_{\mathbb{A} \to \mathbb{B}}(\#^A_{safe})$ blocks) and to include transactions $dtx^B$ and $ctx^A$ on $\mathbb{B}$ (taking up to $2 \cdot \#^B_{safe}$ blocks) before reaching timelock $h_B$ (first conjunct). The second conjunct ensures that given current blockheight $n_A$ on ledger $\mathbb{A}$, at the point that an honest Bob learns whether $rtx^B$ that they submitted after $h_B$ has been included on $\mathbb{B}$ (latest after $h_B + \#^B_{safe}$ blocks), the blockheight on $\mathbb{A}$ (computed by $n_A + ub_{\mathbb{B} \to \mathbb{A}}(h_B + \#^B_{safe} - n_B)$) is still at least $\#^A_{safe}$ before $h_A$ so that $ctx^B$ can be safely included.
L001059 | 
L001060 | After checking the timelocks, the users authorize their refund transactions and lock their claim transactions on the condition $Y^*$. Once this is done, Alice submits $dtx_A$ to $\mathbb{A}$, and once Bob sees it published on $\mathbb{A}$ they submit $dtx_B$ to $\mathbb{B}$ and finish the setup. Note that the setup should be completed in a timely fashion ($|\text{state}| < |h_B| - \#^B_{safe}$) so that there is still time for Alice to claim $ctx_A$ before Bob needs to initiate the refund.
L001061 | 
L001062 | Figure 15 shows the case when a malicious Alice does not submit $ctx_A$ in time. Here, Bob needs to submit $rtx_B$ at the earliest possible point (once $h_B$ is reached). Thanks to $\mathbb{B}$'s transaction inclusion guarantees, Bob can enforce that by $h_B + \#^B_{safe}$, either the refund was successful, or $ctx_A$ must have been published. In the latter case (thanks to the original validity check), there is still enough time ($\#^A_{safe}$) for Bob to submit $ctx_B$ to $\mathbb{A}$ before (at $h_A$) $rtx_A$ can be submitted and, hence, Bob can complete the protocol as in an honest execution.
L001063 | 
L001064 | The example illustrates how delicate the correct modeling of the blockchain fairness guarantees is to reason about the security of blockchain-based protocols: If the timelocks are wrongly set up, Bob could lose their money, because a malicious Alice could claim $ctx_A$ and still prevent Bob from claiming $ctx_B$ by sneaking the refund $rtx_A$ in before $ctx_B$. Similarly, in an attack as shown in §2, if $h_B$ is not set properly, Bob could outrun Alice's $ctx_A$ transaction with $rtx_B$ and receive the assets on both chains. Setting up timeouts correctly and reasoning about their security become particularly hard when considering protocols across independent ledgers as shown in the example. Even for stating the checks to be done by the protocol participants (here given through the safe predicate), we need to resort to the safety and liveness guarantees provided by the underlying ledgers – an aspect disregarded in most prior work.
L001065 | 
L001066 | ## 8.2 Template for using LedgerLocks
L001067 | 
L001068 | The oracle-enabled atomic swap case illustrates how to model AS-based blockchain protocols using LedgerLocks. We generalize this approach here and outline further steps towards using LedgerLocks for the verification of AS-based blockchain protocols.
L001069 | 
L001070 | ¹Up to windowsize blocks may be added to the ledger per round, so when user U makes an observation at blockheight $h$, the ledger may be at height $h+\text{windowsize}-1$. After submission, $\mathcal{G}_{\text{Ledger}}$ (and hence $\mathcal{G}_{\text{LedgerLocks}}$) guarantees a valid transaction to appear in U's view within $4 \cdot \text{windowsize}$ blocks.
L001071 | 
L001072 | ![](figures/picture_p0014_10.png)
L001073 | 
L001074 | Figure 15: Atomic Swap: Malicious $\mathbb{A}$ claims late.
L001075 | 
L001076 | **Modeling the protocol.** For describing a protocol $\Pi^*$ (such as $\Pi_{\text{AtomicSwap}}$) with the help of LedgerLocks, $\Pi^*$ can be defined in a $\mathcal{G}_{\text{Cond}}$, $\mathcal{G}_{\text{LedgerLocks}}$-hybrid world, meaning that it may interact with $\mathcal{G}_{\text{Cond}}$ and $\mathcal{G}_{\text{LedgerLocks}}$. Intuitively, all (adaptor-)signature-related operations of the protocols can be replaced with calls to the corresponding interfaces of $\mathcal{G}_{\text{LedgerLocks}}$. $\mathcal{G}_{\text{Cond}}$ allows for a logical separation between the creation of conditions and their usage to restrict transaction publication on $\mathcal{G}_{\text{LedgerLocks}}$.
L001077 | 
L001078 | In cases where $\Pi^*$ involves several blockchains, the description of $\Pi^*$ uses multiple instances of $\mathcal{G}_{\text{LedgerLocks}}$ (such as $\mathbb{A}$ and $\mathbb{B}$ in the previous example). The characteristics of these blockchain instances can be further refined by specifying the CheckBase predicate (and correspondingly the transaction format) to describe the logic of transaction execution. For the atomic swap example, we showed how to extend the blockchain logic with timelocks in this way. However, the formalism is expressive enough to encode more involved smart contract logic.
L001079 | 
L001080 | If $\Pi^*$ requires the creation of conditions with additional properties (that go beyond simple conditions, merged conditions, or 1-out-of-n conditions), then $\mathcal{G}_{\text{Cond}}$'s condition creation interface can be extended to $\mathcal{G}^*_{\text{Cond}}$ to support the new condition types. In this case, for some relation $R$ (known to realize $\mathcal{G}_{\text{Cond}}$) one needs to give a protocol $\Pi_R$ and prove that it realizes the newly added interfaces in $\mathcal{G}^*_{\text{Cond}}$. Alternatively, one can immediately give a protocol $\Pi_{R^*}$ for some new relation $R^*$ (that is known to be supported by an adaptor signature scheme) and show it to realize all of $\mathcal{G}^*_{\text{Cond}}$.
L001081 | 
L001082 | **Defining protocol security.** LedgerLocks can also serve as a starting point for defining the security of AS-based protocols. An ideal functionality $\mathcal{F}^*$ capturing the desired security of $\Pi^*$ can be described by extending $\mathcal{G}_{\text{LedgerLocks}}$, e.g., by instantiating the CheckBase predicate that determines which transactions will be considered valid in a faithful protocol execution. Similar to how we extended $\mathcal{G}_{\text{Ledger}}$ to $\mathcal{G}_{\text{LedgerLocks}}$, $\mathcal{F}^*$ may make use of additional state to capture the desired correctness and security properties of
L001083 | 
L001084 | Picture OCR: picture_p0014_10
L001085 | 
L001086 | [Picture OCR empty: picture_p0014_10]
L001087 | <!-- page 0014 end -->
L001088 | 
L001089 | <!-- page 0015 start -->
L001090 | the protocol. For cross-chain blockchain protocols, $\mathcal{F}^*$ may hold several internal copies of extended $\mathcal{G}_{\text{LedgerLocks}}$ functionalities.
L001091 | 
L001092 | **Proving UC-realization.** Finally, one needs to prove $\Pi^*$ to UC-realize $\mathcal{F}^*$. This proof should not involve cryptographic reductions but focus on how the interactions of $\Pi^*$ with $\mathcal{G}_{\text{LedgerLocks}}$ and $\mathcal{G}^*_{\text{Cond}}$ are translated into interactions with $\mathcal{F}^*$. As $\mathcal{F}^*$ uses $\mathcal{G}_{\text{LedgerLocks}}$ as a component, the proof's essence should lie in showing that the way that transactions are created, locked and released within $\Pi^*$ enforces the transaction inclusion logic encoded in $\mathcal{F}^*$.
L001093 | 
L001094 | **Limitations.** LedgerLocks, in its current form, is not suitable for modeling blockchain protocols operating on ledgers that do not support transaction authorization through adaptor signature schemes. However, most cryptocurrencies base their transaction authorization on signature schemes shown to support adaptor signatures. One notable exception is Zerocash [9]. Further, since $\mathcal{G}_{\text{Ledger}}$ is currently only shown to be realized by the Bitcoin (PoW) backbone protocol [8] and the Ouroboros Genesis (PoS) protocol [7], LedgerLocks (relying on the security of $\mathcal{G}_{\text{Ledger}}$) only provides full end-to-end guarantees for ledgers using one of these protocols.
L001095 | 
L001096 | 9 CONCLUSION
L001097 | 
L001098 | We provide foundations for the security of adaptor signatures and the applications using them as building blocks for blockchain protocols. We give novel ideal functionalities in the UC framework to model standalone cryptographic conditions, as well as adaptor signatures and lock-enabling ledgers operating upon such conditions. We define concrete protocols and show them to securely realize the different functionalities and finally, we showcase the utility of our model by using it to describe an atomic swap protocol in a clear and modular fashion. In the future, the same blueprint can be used to define other blockchain protocols based on AS-locked transactions.
L001099 | 
L001100 | **Acknowledgments.** We thank Christian Badertscher for answering our questions about the UC framework. This work was partially supported by the Austrian Science Fund (FWF) through the project PROFET (grant agreement P31621) and the Christian Doppler Research Association through Christian Doppler Laboratory Blockchain Technologies for the Internet of Things (CDL-BOT); by grant IJC2020-043391-I, by PRODIGY Project (TED2021-132464B-I00), ESPADA project, MCIN/AEI/10.13039/501100011033, and the European Union NextGenerationEU/PRTR. Further, this work has been supported by the Heinz Nixdorf Foundation through a Heinz Nixdorf Research Group (HN-RG) and funded by the Deutsche Forschungsgemeinschaft (DFG, German Research Foundation) under Germany's Excellence Strategy—EXC 2092 CASA—390781972.
L001101 | 
L001102 | REFERENCES
L001103 | 
L001104 | [1] Lukas Aumayr, Oguzhan Ersoy, Andreas Erwig, Sebastian Faust, Kristina Hostáková, Matteo Maffei, Pedro Moreno-Sanchez, and Siavash Riahi. 2021. Generalized Channels from Limited Blockchain Scripts and Adaptor Signatures. In *ASIACRYPT 2021*.
L001105 | [2] Lukas Aumayr, Matteo Maffei, Oguzhan Ersoy, Andreas Erwig, Sebastian Faust, Siavash Riahi, Kristina Hostáková, and Pedro Moreno-Sanchez. 2021. Bitcoin-Compatible Virtual Channels. In *2021 IEEE Symposium on Security and Privacy*.
L001106 | [3] Lukas Aumayr, Pedro Moreno-Sanchez, Aniket Kate, and Matteo Maffei. 2021. Blitz: Secure Multi-Hop Payments Without Two-Phase Commits. In *USENIX Security 2021*.
L001107 | [4] Lukas Aumayr, Pedro Moreno-Sanchez, Aniket Kate, and Matteo Maffei. 2021. Donner: UTXO-Based Virtual Channels Across Multiple Hops. Cryptology ePrint Archive, Report 2021/855.
L001108 | 
L001109 | [5] Lukas Aumayr, Sri Aravinda Krishnan Thyagarajan, Giulio Malavolta, Pedro Moreno-Sanchez, and Matteo Maffei. 2022. Sleepy Channels: Bi-directional Payment Channels without Watchtowers. In *ACM CCS 2022*.
L001110 | [6] Christian Badertscher, Ran Canetti, Julia Hesse, Björn Tackmann, and Vassilis Zikas. 2020. Universal Composition with Global Subroutines: Capturing Global Setup Within Plain UC. In *TCC 2020*.
L001111 | [7] Christian Badertscher, Peter Gazi, Aggelos Kiayias, Alexander Russell, and Vassilis Zikas. 2018. Ouroboros Genesis: Composable Proof-of-Stake Blockchains with Dynamic Availability. In *ACM CCS 2018*.
L001112 | [8] Christian Badertscher, Ueli Maurer, Daniel Tschudi, and Vassilis Zikas. 2017. Bitcoin as a Transaction Ledger: A Composable Treatment. In *CRYPTO 2017*.
L001113 | [9] Eli Ben-Sasson, Alessandro Chiesa, Christina Garman, Matthew Green, Ian Miers, Eran Tromer, and Madars Virza. 2014. Zerocash: Decentralized Anonymous Payments from Bitcoin. In *2014 IEEE Symposium on Security and Privacy*.
L001114 | [10] Sergiu Bursuc and Sjouke Mauw. 2022. Contingent payments from two-party signing and verification for abelian groups. Cryptology ePrint Archive, Report 2022/719.
L001115 | [11] Ran Canetti. 2020. Universally Composable Security. *J. ACM* 67, 5 (sep 2020).
L001116 | [12] Stefan Dziembowski, Lisa Eckey, and Sebastian Faust. 2018. FairSwap: How To Fairly Exchange Digital Goods. In *ACM CCS 2018*.
L001117 | [13] Stefan Dziembowski, Lisa Eckey, Sebastian Faust, and Daniel Malinowski. 2019. Perun: Virtual Payment Hubs over Cryptocurrencies. In *2019 IEEE Symposium on Security and Privacy*.
L001118 | [14] Stefan Dziembowski, Sebastian Faust, and Kristina Hostáková. 2018. General State Channel Networks. In *ACM CCS 2018*.
L001119 | [15] Christoph Egger, Pedro Moreno-Sanchez, and Matteo Maffei. 2019. Atomic Multi-Channel Updates with Constant Collateral in Bitcoin-Compatible Payment-Channel Networks. In *ACM CCS 2019*.
L001120 | [16] Andreas Erwig, Sebastian Faust, Kristina Hostáková, Monosij Maitra, and Siavash Riahi. 2021. Two-Party Adaptor Signatures from Identification Schemes. In *PKC 2021*.
L001121 | [17] Andreas Erwig and Siavash Riahi. 2022. Deterministic Wallets for Adaptor Signatures. In *European Symposium on Research in Computer Security*.
L001122 | [18] Muhammed F. Esgin, Oguzhan Ersoy, and Zekeriya Erkin. 2020. Post-Quantum Adaptor Signatures and Payment Channel Networks. In *ESORICS 2020*.
L001123 | [19] Noemi Glaeser, Matteo Maffei, Giulio Malavolta, Pedro Moreno-Sanchez, Erkan Tairi, and Sri Aravinda Krishnan Thyagarajan. 2022. Foundations of Coin Mixing Services. In *ACM CCS 2022*.
L001124 | [20] Aggelos Kiayias and Orfeas Stefanos Thyfronitis Litos. 2020. A Composable Security Treatment of the Lightning Network. In *CSF 2020*.
L001125 | [21] Aggelos Kiayias, Alexander Russell, Bernardo David, and Roman Oliynykov. 2017. Ouroboros: A Provably Secure Proof-of-Stake Blockchain Protocol. In *CRYPTO 2017*.
L001126 | [22] Thibaut Le Guilly, Nadav Kohen, and Ichiro Kuwahara. 2022. Bitcoin Oracle Contracts: Discreet Log Contracts in Practice. In *2022 IEEE International Conference on Blockchain and Cryptocurrency (ICBC)*.
L001127 | [23] Varun Madathil, Sri Aravinda Krishnan Thyagarajan, Dimitrios Vasilopoulos, Lloyd Fournier, Giulio Malavolta, and Pedro Moreno-Sanchez. 2022. Practical Decentralized Oracle Contracts for Cryptocurrencies. Cryptology ePrint Archive, Report 2022/499.
L001128 | [24] Giulio Malavolta, Pedro Moreno-Sanchez, Clara Schneidewind, Aniket Kate, and Matteo Maffei. 2019. Anonymous Multi-Hop Locks for Blockchain Scalability and Interoperability. In *NDSS 2019*.
L001129 | [25] Arash Mirzaei. 2022. Daric: A Storage Efficient Payment Channel With Penalization Mechanism. In *2022 52nd Annual IEEE/IFIP International Conference on Dependable Systems and Networks - Supplemental Volume (DSN-S)*.
L001130 | [26] Joseph Poon and Thaddeus Dryja. 2016. The bitcoin lightning network: Scalable off-chain instant payments. (2016).
L001131 | [27] Xianrui Qin, Shimin Pan, Arash Mirzaei, Zhimei Sui, Oğuzhan Ersoy, Amin Sakzad, Muhammed F. Esgin, Joseph K. Liu, Jiangshan Yu, and Tsz Hon Yuen. 2022. BlindHub: Bitcoin-Compatible Privacy-Preserving Payment Channel Hubs Supporting Variable Amounts. Cryptology ePrint Archive, Report 2022/1735.
L001132 | [28] Erkan Tairi, Pedro Moreno-Sanchez, and Matteo Maffei. 2021. A²L: Anonymous Atomic Locks for Scalability in Payment Channel Hubs. In *2021 IEEE Symposium on Security and Privacy*.
L001133 | [29] Erkan Tairi, Pedro Moreno-Sanchez, and Clara Schneidewind. 2023. P004. Cryptology ePrint Archive, Paper 2023/1315. https://eprint.iacr.org/2023/1315.
L001134 | [30] Sri Aravinda Krishnan Thyagarajan and Giulio Malavolta. 2021. Lockable Signatures for Blockchains: Scriptless Scripts for All Signatures. In *2021 IEEE Symposium on Security and Privacy*.
L001135 | [31] Sri Aravinda Krishnan Thyagarajan, Giulio Malavolta, and Pedro Moreno-Sanchez. 2022. Universal Atomic Swaps: Secure Exchange of Coins Across All Blockchains. In *2022 IEEE Symposium on Security and Privacy*.
L001136 | [32] Sri Aravinda Krishnan Thyagarajan, Giulio Malavolta, Fritz Schmidt, and Dominique Schröder. 2020. PayMo: Payment Channels For Monero. Cryptology ePrint Archive, Report 2020/1441.
L001137 | <!-- page 0015 end -->
