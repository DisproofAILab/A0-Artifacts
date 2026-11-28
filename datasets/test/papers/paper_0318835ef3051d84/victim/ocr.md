L000001 | <!-- page 0001 start -->
L000002 | arXiv:2509.01253v1 [cs.CR] 1 Sep 2025
L000003 | P002
L000004 | 
L000005 | 
L000006 | Sayan Biswas¹, Philippe Chartier²,³,⁴, Akash Dhasade¹, Tom Jurien¹, David Kerriou⁵, Anne-Marie Kerrmarec¹, Mohammed Lemou³,⁴,⁶, Franklin Tranie¹, Martijn de Vos¹, Milos Vujasinovic¹
L000007 | 
L000008 | ¹EPFL ²Inria ³IRMAR ⁴Université de Rennes ⁵École Polytechnique ⁶CNRS
L000009 | 
L000010 | Abstract
L000011 | 
L000012 | In contemporary cloud-based services, protecting users' sensitive data and ensuring the confidentiality of the server's model are critical. Fully homomorphic encryption (FHE) enables inference directly on encrypted inputs, but its practicality is hindered by expensive bootstrapping and inefficient approximations of non-linear activations. We introduce SAFHIRE, a hybrid inference framework that executes linear layers under encryption on the server while offloading non-linearities to the client in plaintext. This design eliminates bootstrapping, supports exact activations, and significantly reduces computation. To safeguard model confidentiality despite client access to intermediate outputs, SAFHIRE applies randomized shuffling, which obfuscates intermediate values and makes it practically impossible to reconstruct the model. To further reduce latency, SAFHIRE incorporates advanced optimizations such as fast ciphertext packing and partial extraction. Evaluations on multiple standard models and datasets show that SAFHIRE achieves $1.5\times-10.5\times$ lower inference latency than ORION, a state-of-the-art baseline, with manageable communication overhead and comparable accuracy, thereby establishing the practicality of hybrid FHE inference.
L000013 | 
L000014 | 1 Introduction
L000015 | 
L000016 | Machine learning (ML) has profoundly impacted industrial domains such as healthcare [33], finance [23], and the Internet of Things [37]. In many practical deployments, ML models are hosted on cloud servers and accessed by clients who submit private and privileged data for inference [52]. However, this paradigm, also known as ML-as-a-Service (MLaaS), raises serious privacy concerns as users must share their inference inputs, such as medical or financial data, with cloud servers who can directly use or share the data with other parties [46]. As users increasingly rely on online inference services, ensuring the privacy of user data during inference is paramount [36].
L000017 | 
L000018 | Fully homomorphic encryption (FHE) offers a compelling solution to this privacy concern by enabling computations
L000019 | 
L000020 | ![](figures/picture_p0001_09.png)
L000021 | 
L000022 | Figure 1: Latency breakdown for bootstrapping and other operations during a single sample inference request using ORION, a state-of-the-art FHE inference framework. We test three models and datasets and show the end-to-end inference duration in minutes on the right.
L000023 | 
L000024 | directly on encrypted user data, see Fig. 2 (top) [30, 45]. FHE provides strong privacy guarantees as the server learns nothing beyond ciphertext sizes and protocol metadata. An ML inference request with FHE works as follows: a user first encrypts its inference inputs and sends the encrypted data to the server (step 1 and 2). The server then performs the computations related to the neural network forward pass in the encrypted domain (step 3) and sends back the encrypted output (step 4), after which the user decrypts the output and obtains the inference result (step 5). This way, the server is unable to infer any information from the input data since it remains encrypted during the inference request [31].
L000025 | 
L000026 | Existing FHE inference schemes face two main obstacles that make end-to-end encrypted inference impractical at scale [26, 48]. First, encrypted vectors can only undergo so many operations before becoming too noisy to decrypt correctly. To reset ciphertext noise, FHE schemes rely on an operation called *bootstrapping*. Bootstrapping enables further computations on these vectors by reducing this noise, but comes with a high computational cost [6]. Fig. 1 shows the duration of bootstrapping and other operations in ORION, a state-of-the-art FHE inference framework [26]. We evaluate three convolutional neural network (CNN) models, ResNet-20, ResNet-18 and ResNet-34, and three datasets, CIFAR-10, Tiny and ImageNet. Across these configurations, bootstrap-
L000027 | 
L000028 | Picture OCR: [picture_p0001_09](figures/picture_p0001_09_ocr.md)
L000029 | <!-- page 0001 end -->
L000030 | 
L000031 | <!-- page 0002 start -->
L000032 | ping takes between 62% to 85% of total inference time, highlighting the significant cost of this operation. Second, some non-linear operations commonly included in neural networks, such as RELU, are not natively supported by FHE and must be replaced by, for example, high-order polynomial approximations or softmax functions [20, 38, 53]. Unfortunately, these approximations require many more computations than their native counterparts and quickly accumulate ciphertext noise, necessitating additional bootstrapping steps and further increasing inference latency.
L000033 | 
L000034 | This work introduces SAFHIRE, a novel and practical hybrid FHE scheme for ML inference that overcomes the above limitations. SAFHIRE leverages a simple yet powerful idea: we keep the computation of linear, parameterized layers (e.g., convolutions and fully connected layers) on the server under encryption and push non-linear operations (e.g., ReLU activations) to the client which evaluates them in plaintext. Operationally, SAFHIRE proceeds in rounds that correspond one-for-one to linear blocks bounded by non-linearities.¹ We show the end-to-end workflow of SAFHIRE in Fig. 2 (bottom). In each round, the client encrypts and sends the current layer input (steps 1–2), the server applies the encrypted linear transform (step 3) and returns the resulting ciphertexts (step 4). Upon receipt, the client decrypts and applies the exact non-linear operation (e.g., RELU), then re-encrypts the outputs for the next round (step 5). This process repeats until the forward pass completes after which the client obtains the final result (step 6). The intermediate decryption and re-encryption at the client helps avoid bootstrapping since we decrypt before the noise becomes unmanageable. Moreover, because all non-linearities are executed in plaintext on the client, SAFHIRE avoids any server side non-linear approximations, preventing additional bootstrapping and amplified latency.
L000035 | 
L000036 | However, revealing intermediate outputs to the client poses the risk of model reconstruction wherein the client may try to reverse engineer the model weights. This undermines *model confidentiality* as the server model often represents proprietary intellectual property and investment due to high training and deployment costs. To prevent this, SAFHIRE randomly shuffles the outputs of the linear operations on the server before sending them to the client. The shuffling function and the associated unshuffling function is derived by the server from a per-session secret seed and is unknown to the client. We provide formal differential privacy guarantees resulting from the shuffling operation in combination with the default noise introduced by server side operations. Thus, SAFHIRE makes model reconstruction practically as hard as full (or non-hybrid) server-side inference, in a black box setting. At the same time, we show that the correctness of the client-side decryption remains unaffected.
L000037 | 
L000038 | Under the hood, SAFHIRE leverages the fully homomor-
L000039 | 
L000040 | phic encryption over the torus (TFHE)-based ring learning with errors (RLWE) cryptographic scheme which is widely used for practical homomorphic computation [8, 12]. Beyond the hybrid scheme, we further increase efficiency by implementing a series of optimization efforts which reduce both computation and bandwidth, yielding practical end-to-end latency under standard security parameters. Our implementation supports inference using multi-core CPUs and GPUs. We evaluate the efficiency of our scheme using widely adopted CNNs architectures and different datasets. Under realistic network conditions, SAFHIRE reduces end-to-end latency of a single inference request by $1.5 \times$ to $10.5 \times$ compared to ORION. This comes at a manageable ciphertext communication cost of at most 499 MB for ResNet-18 and 170 MB for ResNet-20. Moreover, we show that through the use of multithreading SAFHIRE reduces server-side execution time up to $86.12 \times$ compared to ORION. Using GPU acceleration, our inference duration on CIFAR-10 using model ResNet-20 can be as low as 13.65 seconds even with a modest 1.25 MB/s internet connection. In summary, SAFHIRE offers a practical step toward efficient FHE inference with high model accuracy.
L000041 | 
L000042 | Our key contributions are:
L000043 | 
L000044 | * We introduce SAFHIRE, a hybrid and efficient FHE inference framework that executes linear, parameterized layers on the server under encryption while offloading non-linearities to the client in plaintext, eliminating bootstrapping while supporting non-linearities without approximations (Sec. 4).
L000045 | * We show that, with randomized shuffling, SAFHIRE helps preserve server-side model confidentiality, in addition to enabling clients to perform model inference in a private and secure manner. We derive the amplified differential privacy guarantees, jointly emerging from shuffling with inherent ciphertext noise (Sec. 5).
L000046 | * We implement SAFHIRE atop the TFHE-based RLWE scheme and develop targeted efficiency optimizations, including high-throughput ciphertext packing and partial trace extraction, greatly reducing computational cost.
L000047 | * We evaluate SAFHIRE on standard CNN model architectures and datasets, demonstrating $1.5 \times$--$10.5 \times$ lower end-to-end latency and $1.53 \times$--$86.12 \times$ less server compute than ORION depending on the dataset and configuration per inference while achieving comparable accuracy (Sec. 6).
L000048 | 
L000049 | ## 2 Background and Preliminaries
L000050 | 
L000051 | In this section, we present a high-level overview of the crucial concepts underlying the scheme, including the encryption–decryption process and essential operations such as key-switching, fast trace, and packing, which are integral to the
L000052 | 
L000053 | ¹While we primarily evaluate on CNNs (in particular ResNet models), our approach applies to any architecture that alternates linear operations with non-linear ones (e.g., blocks that are linear up to an activation).
L000054 | <!-- page 0002 end -->
L000055 | 
L000056 | <!-- page 0003 start -->
L000057 | [Source PDF for picture_p0003_00.png](https://arxiv.org/pdf/2509.01253v1#page=3)
L000058 | 
L000059 | Figure 2: Existing FHE-based ML inference (top) performs all computation on the server in the encrypted domain; our hybrid scheme (bottom) offloads computationally expensive operations to the client to significantly improve efficiency.
L000060 | 
L000061 | design and optimal functionality of SAFHIRE. A formal and more detailed explanation of these concepts is provided by Chartier et al. [8]. A summary of the key notations used in this work is provided in Appendix A.
L000062 | 
L000063 | ## 2.1 Encryption and Decryption with LWE and RLWE
L000064 | 
L000065 | Learning with errors (LWE) is a cryptographic problem widely used in post-quantum cryptography due to its resilience against quantum attacks [50]. The LWE problem essentially focuses on solving systems of noisy linear equations. Let us consider a discrete torus $T_p = \frac{1}{p}\mathbb{Z}_p$ and $T_q = \frac{1}{q}\mathbb{Z}_q$ where $p$ is an integer representing the size of the message space and $q$ is the size of the ciphertext space. In this work, values for $p$ range from $2^8$ to $2^{16}$ while the value of $q$ is taken to be $2^{53}$ such that $T_q$ is representable by double floating point precision. Besides, let $\mathbb{S}$ be a finite subset of $\mathbb{Z}$. Given a message $\mu \in T_p$ and a secret key $s \in \mathbb{S}^n$, we sample a $n$-dimensional mask $a$ uniformly at random from $T_q^n$ and a noise $e \sim \mathcal{N}(0, \Delta^2)$ where $\mathcal{N}(0, \Delta^2)$ denotes Gaussian distribution with mean 0 and standard deviation $\Delta$. An LWE-encryption of $\mu$ using the secret key $s$ is given by $\text{LWE}_s(\mu) = (a, b)$, where $b = \sum_{i=1}^n s_i a_i + \mu + e \pmod 1$. The corresponding LWE-decryption of $(a, b)$ with a secret key $s$ is given by $\pi_p(b - \sum_{i=1}^n s_i a_i)$ where $\pi_p$ is a projection on the discrete torus $T_p$ defined as $\pi_p(\xi) = \frac{\lfloor p\xi \rfloor}{p}$ for any $\xi \in \mathbb{R}$. The decryption is correct as long as $|e| < 1/2p$.
L000066 | 
L000067 | The above encryption-decryption scheme is canonically extended to polynomials in the cyclotomic quotient ring
L000068 | 
L000069 | $T_q[X]/\Phi_M[X]$ where $\Phi_M$ is a prime-power cyclotomic polynomial (i.e., $M = t^\alpha$ for a prime $t$ and a non-negative integer $\alpha$). This gives rise to ring learning with errors (RLWE). Given a polynomial $\mu[X] \in T_p[X]/\Phi_M[X]$ and a secret polynomial key $s(X) \in \mathbb{S}[X]$ of degree $N = \phi(M)$ (here $\phi$ denotes the Euler's totient function), we form $a^*(X) = \sum_{i=0}^{N-1} a_i^* \Omega_i^*(X)$, where each $a_0^*, \dots, a_{N-1}^*$ is sampled uniformly from $T_q$, and $e^*(X) = \sum_{i=0}^{N-1} e_i^* \Omega_i^*(X)$ where $e_i^* \sim \mathcal{N}(0, \Delta^2)$ for all $i = 1, \dots, N-1$. Here, the family $(\Omega_i^*)_{0 \le i \le N-1}$ is meant to be the dual basis of $(X^i)_{0 \le i \le N-1}$ with respect to an appropriate scalar-product. An RLWE-encryption of $\mu(X)$ using the secret key polynomial $s(X)$ is given by $\text{RLWE}_{s(X)}(\mu(X)) = (a(X), b(X))$ where $a(X) = (\Omega_0^*)^{-1}(X)a^*(X)$ and $b(X) = s(X)a(X) + \mu(X) + (\Omega_0^*)^{-1}(X)e^*(X)$. Similar to LWE, the decryption is performed by applying $\pi_p$ coefficient-wise to $b(X) - s(X) \cdot a(X)$ and it is correct if $\|(\Omega_0^*)^{-1}(X)e^*(X)\|_\infty < 1/2p$.
L000070 | 
L000071 | ## 2.2 Key-switching
L000072 | 
L000073 | Key-switching is a technique that changes an RLWE ciphertext of a given message encrypted under one key to another RLWE ciphertext of the same message encrypted under another key. Given an RLWE encryption of $\mu(X)$ with a secret key $s(X)$, and a key-switching key $\text{KSK}_{s(X) \to s'(X)}$, the key-switching operation outputs $\text{RLWE}_{s'(X)}(\mu(X))$, an RLWE encryption of $\mu(X)$ with secret key $s'(X)$. In RLWE schemes, ring automorphisms are applied to ciphertexts, which effectively change the secret key from $s(X)$ to $s(X^d)$ for some $d$ coprime with $M$. With key-switching, $\text{RLWE}_{s(X^d)}(\mu(X^d))$ is converted back to $\text{RLWE}_{s(X)}(\mu(X^d))$.
L000074 | 
L000075 | ## 2.3 Fast Computation of the Trace Operator
L000076 | 
L000077 | The trace operator is a fundamental concept in algebraic fields and structures that allows for the mapping of elements from a field extension back to the base field. Trace operators play a crucial role in the analysis and manipulation of algebraic structures effectively, and they need to be computed efficiently to be used in optimization of packing algorithms (cf., Sec. 4.4). The trace operator of a polynomial $P(X)$ is given by $\text{Tr}(P(X)) = \sum_{\substack{1 \le d \le M \\ \gcd(d,M)=1}} P(X^d) \pmod \Phi_M(X)$. This can be homomorphically evaluated through $N$ key-switches. This is not only slow but also induces a lot of noise. To address this issue, one can use the factorization of the trace through partial traces. Recall that polynomials in $\mathcal{K} = \mathbb{Q}[X] \pmod \mathbb{Z}[X] \pmod \Phi_M$ form a Galois field extension of $\mathbb{Q}$ and, that there exists a towering field extension $\mathbb{Q} = \mathcal{K}_0 \subset \mathcal{K}_1 \subset \dots \subset \mathcal{K}_\alpha = \mathcal{K}$. Therefore, denoting $\mathcal{K}_{i+1}$ as the Galois field extension of $\mathcal{K}_i$, and letting $\text{Tr}_{\mathcal{K}_i/\mathcal{K}_j}$ be the partial trace from $\mathcal{K}_i$ down to $\mathcal{K}_j$ for $i > j$, and using the fact that $\text{Tr}_{\mathcal{K}_1/\mathcal{K}_0}$ can be further factorized, Chartier et al. [8] conceived an algorithm that homomorphically computes the complete trace with $(\alpha - 1)(t - 1) + \sum_{\ell \in \omega_{t-1}} (\ell - 1)$ key-switches, where $M$ is as
L000078 | 
L000079 | Picture OCR: [picture_p0003_00](figures/picture_p0003_00_ocr.md)
L000080 | <!-- page 0003 end -->
L000081 | 
L000082 | <!-- page 0004 start -->
L000083 | defined in Sec. 2.1, and $\omega_s$ is the set of all prime factors of any natural number $s$ counted with their multiplicity.
L000084 | 
L000085 | ## 2.4 Packing
L000086 | 
L000087 | Packing is the operation of combining several LWE ciphertexts encrypting messages $\mu_i \in T_p$ into a single RLWE ciphertext that encrypts a polynomial whose coefficients are the $\mu_i$s. We use RLWE to reduce communications overhead when exchanging ciphertexts. This technique was first introduced in the setting of power-of-two cyclotomic polynomials and later extended to prime-power cyclotomic fields [8]. Fast packing algorithms transform the input LWE ciphertexts into an RLWE ciphertext such that the first coefficient of the encrypted polynomial corresponds to the coefficient of interest. However, in this process, all other coefficients are randomized. The homomorphic trace operator is then applied to zero out all but the relevant coefficient. The resulting ciphertexts are subsequently rotated and summed to obtain a single ciphertext encrypting all the $\mu_i$s. By exploiting the decomposition property over towering Galois expansions, Chartier et al. [8] showed how partial trace operations can be shared among different ciphertexts. This optimization reduces the number of required key-switching operations to $\sum_{\ell \in \omega_{t-1}} (\ell - 1) + \sum_{1 \le i \le \alpha} \frac{1}{t^{i-1}}$ per packed coefficient, where $t$, $\alpha$, and $\omega_{t-1}$ are as defined in Sections 2.1 and 2.3.
L000088 | 
L000089 | ## 3 System and Threat Model
L000090 | 
L000091 | We now describe our system and threat model, and list the assumptions made in this work.
L000092 | 
L000093 | **Model.** The server stores an ML model parameterized with weights $\theta$. Each model weight is stored in plaintext and only known by the server. Since we are using a TFHE scheme which supports only integer arithmetic, we consider the case where the model weights and the activations (or outputs) are quantized. Crucially, the accumulators, which store intermediate sums of multiply-accumulate (MAC) operations also operate under predefined integer bit-widths. To achieve this, the server could apply state-of-the-art quantization-aware training (QAT) techniques that enforce fixed-point integer representations for the weights, the activations and the accumulator [14, 16, 49]. We refer to the bit-width of the accumulator as $b$ (e.g., 12-bit precision). The bit-widths of weights and activations are typically lower than the accumulator (e.g., 4-bit precision) [16]. All the bit precisions are public information and known to clients. Training a quantized model with 4-bit weights, 4-bit activations and 14-bit accumulator can maintain accuracy within 1% of the original floating-point model [16].
L000094 | 
L000095 | **Clients.** The client has some input data e.g., an image that it wants to evaluate using the server's model $\theta$. The client generates a unique session identifier for each inference request. All server-client messages carry this session identifier and a monotonic round counter; messages from stale or mismatched
L000096 | 
L000097 | rounds are rejected. We assume that the client remains online during the inference request in order to receive and process the intermediate outputs by the server, and to send back the processed outputs to the server.
L000098 | 
L000099 | **Threat Model.** Our security objective is two-fold. On the one hand, we want to preserve data privacy, preventing the server from inferring information from the client input data that is used for inference. On the other hand, we want to preserve model confidentiality, preventing the client from learning about the model weights $\theta$. Model confidentiality is important in client-server deployments because the model often represents proprietary intellectual property and investment due to high development and training costs. Exposing model weights to clients could allow them to replicate or reverse-engineer the service, undermining monetization and intellectual property protections.
L000100 | 
L000101 | We assume that the client and server follow the FHE protocol. We assume a semi-honest (honest-but-curious) server that faithfully runs the protocol yet attempts to learn about the client inputs from all messages it sees. Conversely, we assume that the clients can be adversarial i.e., they may try to reverse engineer the weights $\theta$. To achieve this, they may send arbitrary input to the server in every layer. Network traffic is authenticated and encrypted (e.g., using TLS) and we do not consider side-channel leakage outside the protocol, such as timing or power measurements on client hardware. Our explicit leakage is limited to model metadata disclosed during the setup phase (see Sec. 4.2) and the size and number of messages sent between the server and client.
L000102 | 
L000103 | ## 4 Design of SAFHIRE
L000104 | 
L000105 | We now describe the design of SAFHIRE, our hybrid FHE scheme. First, we explain the high-level workflow in Sec. 4.1 and then explain each step in detail in the remaining sections.
L000106 | 
L000107 | ### 4.1 SAFHIRE in a Nutshell
L000108 | 
L000109 | The core idea behind SAFHIRE is to split inference across the client and server: the server performs all linear operations (e.g., convolutions, fully connected layers) under RLWE encryption, while the client applies the nonlinearities (e.g., ReLU) in plaintext. By letting the client periodically decrypt intermediate results, our hybrid design prevents the noise accumulation that would otherwise require costly bootstrapping on the server. Moreover, evaluating nonlinearities in the clear avoids the overhead of polynomial approximations used in conventional FHE-based inference. Together, these choices yield substantial speedups over prior schemes. This design, however, introduces a new challenge: intermediate plaintext outputs become visible to the client, creating the risk of reverse-engineering the model weights. To protect model confidentiality, SAFHIRE applies a secret, random permutation to the server's outputs before sending them back to the
L000110 | <!-- page 0004 end -->
L000111 | 
L000112 | <!-- page 0005 start -->
L000113 | [Source PDF for picture_p0005_00.png](https://arxiv.org/pdf/2509.01253v1#page=5)
L000114 | 
L000115 | Figure 3: The workflow of the SAFHIRE during an inference request using a CNN model. The box on the left and right shows the operations performed on the client and server, respectively.
L000116 | 
L000117 | client. This obfuscation makes it practically infeasible for the client to reconstruct model parameters.
L000118 | 
L000119 | Fig. 3 illustrates the end-to-end workflow for an inference request in SAFHIRE. The inference proceeds for $L$ rounds, corresponding to each model layer. At the start of round $r$, the client has a flattened representation of the input image (when $r = 1$, step 1) or the output of the previous layer (when $r > 1$). The client encrypts these polynomials into multiple RLWE ciphertexts and sends them to the server (steps 2-5). The server then prepares the input matrix for the convolution by unpacking the coefficients in the RLWE ciphertexts using an optimized *partial extraction* scheme (step 6). Before running the linear operations, the server unshuffles ciphertexts to undo a secret permutation from the previous round, which is required for model confidentiality (step 7). The server then runs the convolution, shuffles the columns of the convolution output, and executes a fast packing algorithm to convert this output into multiple RLWE ciphertexts (steps 8-10). These ciphertexts are sent back to the client (step 11). The client decrypts these ciphertexts, applies the activation in clear and requantizes the outputs for the next layer (steps 12-14), and repeats. Finally, when $r = L$, the client optionally runs softmax in clear to obtain the final output (step 15).
L000120 | 
L000121 | In the subsections that follow, we detail each step of the protocol and, in Sec. 5, we analyze how SAFHIRE preserves model confidentiality.
L000122 | 
L000123 | ## 4.2 Protocol Setup
L000124 | 
L000125 | The protocol starts by the client generating an RLWE encryption key $s(X)$ and a key-switching key KSK. The key-switching key for automorphism $X \to X^d$ is given by $\text{RLWE}_{s(X)}(\frac{s(X^d)}{D^i})$ for $1 \le i \le l$, where $l$ and $D$, representing *depth of decomposition* and *base*, respectively, are the parameters widely used in the context of homomorphic modular products [8]. The client computes the key-switching key for
L000126 | 
L000127 | at most $\alpha(t-1)$ indexes. The client then requests various elements it requires to process the client-side operations, including the required input shape for the first layer, all other layers input and output size, the specifications of the activation functions used (e.g., ReLU or sigmoid), and the per layer re-quantization scale $\eta$. This exchange only has to be done once for each unique model $\theta$ at the server and its overhead in terms of communication volume is negligible.
L000128 | 
L000129 | ## 4.3 Client Operations (pre-server)
L000130 | 
L000131 | Here, we outline the operations performed by the client in a given round before communicating with the server.
L000132 | 
L000133 | **Flatten and chunk.** For an input image $I \in \mathbb{Z}^{H \times W \times C_{\text{in}}}$, where $H$, $W$, and $C_{\text{in}}$ represent the kernel height, kernel width, and number of input channels, respectively, is first flattened into a fixed order (e.g., row-major with channels last) to obtain a one-dimensional vector $V \in \mathbb{Z}^E$ (step 1 in Fig. 3). The client then splits $V$ into $k$ chunks $c_0, \dots, c_{k-1}$ each of length $N$, and applies zero-padding to the final chunk $c_{k-1}$ (step 2). Each chunk $c_j = (c_{j,0}, \dots, c_{j,N-1})$ is hence embedded as the coefficients of a polynomial $m_j(X)$, i.e., $m_j(X) = \sum_{i=0}^{N-1} c_{j,i}X^i$.
L000134 | 
L000135 | **Power computations.** Next, the client computes, for each polynomial $m(X)$, evaluations at specific powers of $X$ (step 3). The range of these powers is determined by the *trace extraction level* parameter $\gamma$. After receiving the encrypted powers from the client, the server performs *fast packing* (cf., Sec. 4.4) at trace level $\gamma$, thereby significantly reducing the number of key switches per packed element. For example, if $\gamma = 0$, the client does not compute any powers and simply sends an encrypted version of each $m(X)$ to the server. If $\gamma = 1$, the client additionally computes and sends $m(X^j)$ for all $j \in \{1, \dots, t-1\}$. For $\gamma = 2$, the client computes $v(X) = m(X^{j(k+1)})$ for all $j \in \{1, \dots, t-1\}, k \in \{0, \dots, t-1\}$. Each $v(X)$ is then encrypted using a private $s(X)$ as $\text{RLWE}_{s(X)}(v(X))$ (step 4) and sent to the server.
L000136 | 
L000137 | Picture OCR: [picture_p0005_00](figures/picture_p0005_00_ocr.md)
L000138 | <!-- page 0005 end -->
L000139 | 
L000140 | <!-- page 0006 start -->
L000141 | ## 4.4 Server Operations
L000142 | 
L000143 | We next describe the operations performed by the server in a given round $r$.
L000144 | 
L000145 | **Partial trace extraction.** If $\gamma > 0$, for each encrypted polynomial chunk $\text{RLWE}_{s(X)}(m_j(X))$, using its associated encrypted powers computed by the client, the server extracts an RLWE encryption of $\text{Tr}_{\mathcal{K}_\gamma/\mathcal{K}_0}((m_j(X)\overline{\Omega}_i^*(X))$ for $0 \le i \le N-1$, where $\text{Tr}_{\mathcal{K}_0/\mathcal{K}_0}$ is the identity mapping and $\overline{P}(X) = P(X^{M-1})$ for any $P \in \mathcal{K}$ (step 6). It is worth noting that, as $c_{j,i} = \langle m_j(X), \Omega_i^*(X) \rangle = \text{Tr}(m_j(X)\overline{\Omega}_i^*(X))$, where $c_{j,i}$ is as defined in Sec. 4.3, each of the extracted RLWE can be mapped to an encryption of one of the input coefficients using the homomorphic evaluation of the partial trace $\text{Tr}_{\mathcal{K}/\mathcal{K}_\gamma}$. For a given $\gamma$, the partial trace is extracted using the expressions derived in the following lemma. In the interest of space, the proof is postponed to Appendix B.
L000146 | 
L000147 | **Lemma 1.** For all $P \in \mathcal{K}$ and $0 \le i \le N-1$, we have
L000148 | 
L000149 | $$
L000150 | \begin{aligned}
L000151 | \text{Tr}_{\mathcal{K}_1/\mathcal{K}_0}((P(X)\overline{\Omega}_i^*(X))) &= \sum_{k=1}^{t-1} P(X^k)\overline{\Omega}_i^*(X^k) \text{ and} \\
L000152 | \text{Tr}_{\mathcal{K}_2/\mathcal{K}_0}((P(X)\overline{\Omega}_i^*(X))) &= \sum_{j=0}^{t-1} \sum_{k=1}^{t-1} P(X^{k(jt+1)})\overline{\Omega}_i^*(X^{k(jt+1)}).
L000153 | \end{aligned}
L000154 | $$
L000155 | 
L000156 | As addition is homomorphic and the powers of the message sent by the client are encrypted, the only part that needs to be addressed now is the multiplication by the clear polynomial. Recalling the expression of dual basis, one can derive an expression for $\overline{\Omega}_i^*(X^d)$. However, these polynomials do not have integer coefficients, and multiplication by a clear-text polynomial $P(X)$ is homomorphic if and only if $P(X) \in \mathbb{Z}[X]$. To alleviate this problem, the server instead multiplies by $M^{-1}(M\overline{\Omega}_i^*(X^d))$ where $M^{-1}M = 1 \pmod p$, where $p$ is as defined in Sec. 2. Moreover, as these polynomials have only two non-zero coefficients, the multiplication can be cheaply performed by rotating and summing the clear-text, taking $4M$ elementary operations for one RLWE encryption.
L000157 | 
L000158 | **Unshuffle.** Before the server runs each encrypted linear layer, it applies an unshuffle operation $\sigma_{r-1}^{-1}$ to the incoming unpacked encrypted matrices $N_{\sigma(1)}, \dots, N_{\sigma(E)}$ to undo the secret permutation $\sigma_{r-1}$ that was applied to the previous layer's outputs when they were packed and returned to the client (step 7). As we will discuss in Sec. 5, this shuffling and unshuffling is necessary for model confidentiality. For the first linear layer ($r=1$) there is no preceding permutation, so we set $\sigma_0^{-1} = \text{id}$; consequently, the first unshuffle is a no-op. This results in the rows $N_1, \dots, N_E$ of the unpacked, unshuffled encrypted matrix $N$ with shape $E \times 2M$.
L000159 | 
L000160 | **Convolution.** The server reshapes matrix $N$ to obtain $N_r$ with shape $H \times W \times C_{\text{in}} \times 2M$. It then runs the convolution operation where $2M$ can be considered as the batch size. After reshaping, this results in matrix $N'$ with dimension $E' \times 2M$.
L000161 | 
L000162 | ![](figures/picture_p0006_08.png)
L000163 | 
L000164 | Table 1: Key switches per output coefficient for different start partial trace extraction level ($\gamma$).
L000165 | 
L000166 | **Shuffle.** Next, the server applies the permutation $\sigma_r$ to matrix $N'$, which shuffles its rows (step 9). The permutation $\sigma_r$ is generated uniformly at random from a secret seed derived from the session identifier and the current round number, ensuring it is unique for each round and client. The resulting matrix has rows $N'_{\sigma(1)}, \dots, N'_{\sigma(E)}$.
L000167 | 
L000168 | **Fast Packing.** The *fast packing* operation takes as input $t^{\beta-1}(t-1)$ RLWE ciphertext encryptions, for $1 \le \beta \le \alpha-1$, of $\text{Tr}_{\mathcal{K}_\gamma/\mathcal{K}_0}(\overline{\Omega}_0^*(X)m'_i + B(X))$ where $B \in \ker(\text{Tr}_{\mathcal{K}/\mathcal{K}_\gamma})$ and outputs $\text{RLWE}_{s(X)}(m'(x))$, where $m'(x) = \sum_{i=0}^{t^{\beta-1}(t-1)-1} m'_i X^{i\frac{M}{\beta}}$ (step 10). Thus, the packing operation reduces the number of ciphertexts by a factor $t^{\beta-1}(t-1)$. Finally, the resulting chunk-polynomials $m'(x)$ are sent to the client (step 11).
L000169 | 
L000170 | Packing is a computationally expensive operation, dominating runtime (cf., Fig. 5) due to the key-switching operations needed for automorphisms. Table 1 shows the number of key switches per packed element, which grows with the size of the prime $t$ and is lower bounded by 2.5. As a result, packing becomes a key factor in runtime and provides an important lever in selecting appropriate key sizes. Applications must balance packing cost (favoring smaller $t$) against precision and security, as larger keys improve security but increase memory usage and slow basic operations.
L000171 | 
L000172 | However, thanks to the partial trace extraction operation, the ciphertexts that our fast packing algorithm receives as inputs in step 3 already encrypt the image of the desired polynomial by the partial trace $\text{Tr}_{\mathcal{K}_\gamma/\mathcal{K}_0}$. This means that the fast packing procedure does not have to homomorphically compute the trace $\text{Tr}_{\mathcal{K}_\gamma/\mathcal{K}_0}$, thus resulting in noticeable computational gains. From Table 1, we see that setting $\gamma = 1$, i.e., skipping the $\text{Tr}_{\mathcal{K}_1/\mathcal{K}_0}$ operation, makes the number of key switches per packed element bounded between 1 and 1.5 for any choice of $t$, thus relaxing the aforementioned trade-off. Setting $\gamma = 2$, i.e., skipping both $\text{Tr}_{\mathcal{K}_1/\mathcal{K}_0}$ and $\text{Tr}_{\mathcal{K}_2/\mathcal{K}_1}$ allows to further improve this result. At the cost of a bit more computation from the client and with more data transfers, the server can significantly reduce the cost of packing. We have investigated this trade-off in our experiments (cf., Sec. 6.4).
L000173 | 
L000174 | Picture OCR: [picture_p0006_08](figures/picture_p0006_08_ocr.md)
L000175 | <!-- page 0006 end -->
L000176 | 
L000177 | <!-- page 0007 start -->
L000178 | ## 4.5 Client Operations (post-server)
L000179 | 
L000180 | Upon receiving the packed ciphertexts $\text{RLWE}_{s(X)}(m'(X))$, the client decrypts each chunk to recover a polynomial $m'(X)$ whose coefficients contain a block of output entries. Reading the designated packed positions and concatenating across all returned ciphertexts (and dropping any padding) yields the layer output vector $V' \in \mathbb{Z}^{E'}$. The client then applies the layer's activation function $f$ in plaintext element-wise (e.g., ReLU). However, even when the weights and the inputs are quantized to low-bit values (e.g., 4-bit), the output derived from several multiply-accumulate operations of a convolution can exceed this bit precision. Therefore, the client requantizes the output to the predefined input precision for next layer: using the per-layer scale $\eta$, we map $y \mapsto \text{clip}(\lfloor y/\eta \rfloor)$. If this is the final layer of a classifier, the client directly computes the softmax over $V'$ to obtain probabilities and returns them to the user (step 15). Otherwise, $V'$ becomes the input to the next round $r+1$ (step 14).
L000181 | 
L000182 | ## 4.6 Discussion
L000183 | 
L000184 | **Trade-offs.** At the core of SAFHIRE lies a deliberate architectural trade-off: we avoid costly bootstrapping altogether by performing intermediate decryptions on the client and executing non-linear operations in plaintext. This significantly reduces the computational burden on the server, eliminating one of the main performance bottlenecks in FHE inference. However, this comes at the cost of additional network communication, as intermediate ciphertexts must be transmitted back and forth between the client and server after each linear block. Thus, SAFHIRE exchanges the high compute latency of bootstrapping for higher communication volume, a trade-off that is particularly advantageous when network bandwidth is abundant but compute resources are at a premium.
L000185 | 
L000186 | **Client availability.** Because SAFHIRE relies on the client to perform intermediate decryptions and non-linear operations, the client must remain online throughout an inference request, unlike fully server-side FHE schemes. While this slightly reduces fault tolerance, we believe this is a reasonable assumption in most settings. Even if a client goes temporarily offline, the server can cache the current encrypted state and resume the protocol once the client reconnects.
L000187 | 
L000188 | ## 5 Model Confidentiality
L000189 | 
L000190 | We now discuss how SAFHIRE upholds model confidentiality. As outlined in Sec. 3, we assume that the model held by the server must remain private from the clients. The clients, on the other hand, may send arbitrary inputs to the server and can use any information returned by the server in their attempts to infer the server-side vector of the model weights.
L000191 | 
L000192 | With the help of a sketch of an attack in which clients participating in the protocol deliberately craft and send inputs to the server that could reveal the model stored on the server, we illustrate how, in the absence of shuffling, the confidentiality of the server-side model could be compromised and, consequently, how SAFHIRE remains robust against such adversarial model-inference attempts due to its integrated server-side shuffling mechanism.
L000193 | 
L000194 | Recalling that SAFHIRE focuses on linear server-side computations, fully connected and convolutional blocks can be written as $f(x) = Ax + b$ with $A \in \mathbb{R}^{m \times d}$ and $b \in \mathbb{R}^m$. A convolution is a matrix-vector product with the corresponding Toeplitz matrix [32]. We compare three interface variants, and write $\sigma_{\text{in}}$ and $\sigma_{\text{out}}$ for unknown input and output permutations, which may be freshly sampled per query. (i) **No shuffling.** A client querying $x = 0$ reveals $b$. For each basis vector $e_i$, the response is $f(e_i) = Ae_i + b = a_i + b$, where $a_i$ is the $i$-th column of $A$; subtracting $b$ gives $a_i$. Repeating over every $i$, the client exactly recovers $A$ and $b$, thus compromising model confidentiality.² (ii) **Output shuffling only (first round of SAFHIRE).** The server returns $\sigma_{\text{out}}(Ax + b)$. The probe $x = 0$ reveals $b$ up to a permutation $\sigma_{\text{out}}$ unknown to the client. To recover a column $a_i$ up to the same permutation, the client queries $x_1 = e_i$ and $x_2 = 2e_i$, obtaining $y_1 = \sigma'_{\text{out}}(b + a_i)$ and $y_2 = \sigma''_{\text{out}}(b + 2a_i)$. For any entry $\tilde{b}_k$ in the shuffled bias, there exists an index $j$ such that $(\tilde{b}_k + y_{2,j})/2$ appears in $y_1$, where $y_{2,j}$ is the $j$-th element of the vector $y_2$. Then $(y_{2,j} - \tilde{b}_k)/2$ equals the corresponding entry of $a_i$ at index $\sigma_{\text{out}}^{-1}(k)$. Scanning all $k \in [m]$ reconstructs the multiset of entries of $a_i$ and iterating over $i \in [m]$ recovers all columns, but only up to a common unknown permutation. If ties are present, they can be disambiguated with extra probes such as $3e_i$. Thus, even though output shuffling may reveal the values of the model weights, their ordering would remain private from the clients without the knowledge of the permutation function $\sigma_{\text{out}}$. Therefore, in order to infer the exact indices of the model weights, the clients need to know $\sigma_{\text{out}}$. To the best of our knowledge, no existing model-inversion-based attack in the literature can work just by exploiting an arbitrary ordering of the values of the model weights. In practice with $m = 512$ in ResNet-18, even with a brute force approach, the likelihood of guessing $\sigma_{\text{out}}$ is $1/m! \approx 0$, thus making it practically impossible for the client to retrieve the exact model held by the server. (iii) **Input and output shuffling (subsequent rounds of SAFHIRE).** The server computes $\sigma_{\text{out}}(A\sigma_{\text{in}}x + b)$, i.e., an input $x = e_i$ is mapped to $e_{\sigma(i)}$ for some $\sigma(i) \in [m]$. Thus, the client cannot target a fixed column across queries without knowing $\sigma_{\text{in}}$ and $\sigma_{\text{out}}$. Client-side observations have the form $\sigma_{\text{out}}(b + \sum_i x_{\sigma_{\text{in}}(i)}a_{\sigma_{\text{in}}(i)})$, which reveal only unordered mixtures; the individual columns $a_i$ cannot be isolated even up to permutation, and only the histogram of the weights of $A$ is revealed. Hence, the model-inversion-based reconstruction
L000195 | 
L000196 | ²Owing to the spatial structure of convolutions, most queries made here are redundant; however, a more optimized attack is omitted for simplicity.
L000197 | <!-- page 0007 end -->
L000198 | 
L000199 | <!-- page 0008 start -->
L000200 | attacks are not applicable once input shuffling is applied.
L000201 | 
L000202 | It is important here that the server does not shuffle the outputs from the last layer, as the client is expected to perform the arg max operation on the logits it receives from the server to conclude the classification-based inference. However, not shuffling the last layer's output still preserves the privacy of the server's model up to the unshuffling function, analogous to the input permutation in our analysis, of the preceding round. In other words, by observing the server's outputs in the last round, the client can learn the individual rows of $A$ but not their order up to the aforementioned input permutation of the previous round.
L000203 | 
L000204 | In addition to making it practically impossible for a client to exploit intermediate layer information to reconstruct the model stored on the server, we extend the advantage of shuffling the convolution outputs in every round to derive formal guarantees of differential privacy (DP) [25]. To this, we explore the shuffle model of DP [5, 10] and use the privacy amplification results of shuffling. For an input space $\mathcal{X}$ and output space $\mathcal{Y}$, the shuffle model of DP involves a local randomizer $\mathcal{R}: \mathcal{X} \to \mathcal{Y}$ and a shuffler $\psi: \mathcal{Y}^n \to \mathcal{Y}^n$ for some $n \in \mathbb{N}$. $\mathcal{R}$ is responsible for obfuscating any $x \in \mathcal{X}$ by mapping it to some $y \in \mathcal{Y}$. For any set of messages $x_1, \dots, x_n$ in $\mathcal{X}$ that has been point-wise obfuscated by $\mathcal{R}$, $\psi$ applies a random permutation $\sigma$ to the locally obfuscated messages $\mathcal{R}(x_1), \dots, \mathcal{R}(x_n)$ to obtain $\mathcal{R}(x_{\sigma(1)}), \dots, \mathcal{R}(x_{\sigma(n)})$. This essentially ensures that, for any $i = 1, \dots, n$, an observer cannot link a certain message $\mathcal{R}(x_{\sigma(i)})$ to its corresponding sender $i$ without knowing the permutation function $\sigma$ used by the shuffler.
L000205 | 
L000206 | Recent studies [3, 4, 27–29, 40] on shuffle model of DP have shown that if $\mathcal{R}$ satisfies local DP, then the shuffling results in an amplification of the local DP guarantees and $\psi \circ \mathcal{R}^n$ satisfies central DP from the perspective of the observer with the corresponding amplified privacy bound. Aligned with this, in the following theorem, we formally derive the amplified DP guarantees of the server's model under SAFHIRE. In the interest of space, the proof has been postponed to Appendix C.
L000207 | 
L000208 | **Theorem 2.** In each round of SAFHIRE, if the convolution outputs satisfy $(\varepsilon_0, \delta_0)$-local DP, then for any $\delta \in [0, 1]$ s.t. $\varepsilon_0 \le \ln\left(\frac{n}{16\ln(2/\delta)}\right)$ the convolution outputs as a whole in each round, as observed by the client, satisfies $(\varepsilon, \delta + (e^\varepsilon + 1)(e^{-\varepsilon_0}/2 + 1)n\delta_0)$-DP, where
L000209 | 
L000210 | $$
L000211 | \varepsilon \le \ln \left( 1 + \frac{e^{\varepsilon_0} - 1}{e^{\varepsilon_0} + 1} \left( \frac{8\sqrt{e^{\varepsilon_0} \ln(4/\delta)}}{\sqrt{n}} + \frac{8e^{\varepsilon_0}}{n} \right) \right).
L000212 | $$
L000213 | 
L000214 | **Remark 3.** We empirically observe that the noise introduced by the fast packing operation into each output of the convolutional layers follows a Gaussian distribution (see discussion below and Fig. 10). Therefore, we empirically verify that the outputs of the convolution sent to the client by the server satisfy $(\varepsilon_0, \delta_0)$-local DP. This, in turn, makes Th. 2 applicable to SAFHIRE and, hence, the outputs received by the client in
L000215 | 
L000216 | any given round satisfy $(\varepsilon, \delta)$-DP with an amplification in the privacy level as given by Th. 2.
L000217 | 
L000218 | To support the applicability of Th. 2 to SAFHIRE as outlined in Rem. 3, Fig. 10 in Appendix D.1 provides an illustrative example showing that the noise induced by fast packing on the first layer outputs of ResNet-20 applied to CIFAR-10 indeed follows a Gaussian distribution. For subsequent convolutional layers, convolution-induced noise depends on kernel weights and size, while fast packing noise depends only on its parameters, independent of input noise. These parameters remain consistent across all layers and models, and convolutional noise is negligible compared to the noise induced by fast packing. Hence, the noise distribution observed in the first convolutional layer (Fig. 10) is representative of the noise distribution across all convolutional layers in the network.
L000219 | 
L000220 | **Remark 4.** A noteworthy observation from Fig. 10 is that the noise added to the outputs of the convolutional layers lies within the range $[-1/2p, 1/2p]$, which ensures correct decryption on the client side, in accordance with the TFHE decryption procedure detailed in Sec. 2.1. Thus, the DP amplification bound comes at no extra loss in the correctness of the decryption. For certain sensitive applications, if the server seeks stronger formal privacy guarantees to better protect its model weights, it may choose to inject a higher level of noise into the convolutional outputs. However, doing so increases the risk of decryption errors on the client side, potentially degrading the utility. This trade-off needs to be evaluated for context-specific applications and the corresponding requirements of privacy and utility.
L000221 | 
L000222 | In summary, this section demonstrates how the shuffle operation in SAFHIRE prevents clients from inferring the server-side model. We show that it is practically impossible for clients to reconstruct the server's model, even with sending adversarially crafted inputs intended to compromise model confidentiality. Moreover, we show that the noise introduced by fast packing operations is further amplified through shuffling, thereby deriving an amplified DP guarantee without affecting the correctness of client-side decryption. In certain scenarios requiring a stronger formal DP guarantee, the server may inject additional noise into the outputs shared with clients, albeit at the potential cost of reduced utility.
L000223 | 
L000224 | 6 Evaluation
L000225 | 
L000226 | We conduct an experimental evaluation of SAFHIRE and answer the following questions: 1) How does single-threaded SAFHIRE compare in terms of runtime against ORION, a state-of-the-art FHE framework (Sec. 6.3)? 2) What is the effect of different trace extraction and precision levels on the latency of individual SAFHIRE operations (Sec. 6.4)? 3) How does the runtime of SAFHIRE evolve when increasing the number of utilized CPU threads for different trace extraction
L000227 | <!-- page 0008 end -->
L000228 | 
L000229 | <!-- page 0009 start -->
L000230 | ![](figures/picture_p0009_00.png)
L000231 | 
L000232 | Table 2: Parameterization of our FHE scheme for different precision levels *b* and levels of partial trace extraction level *γ*.
L000233 | 
L000234 | and precision levels (Sec. 6.5)? 4) What is the runtime of SAFHIRE on a GPU for different trace extraction and precision levels (Sec. 6.6)?
L000235 | 
L000236 | ## 6.1 Implementation
L000237 | 
L000238 | We implement SAFHIRE, including its core cryptographic primitives, in the Julia programming language. The core machine learning architecture relies on the `NNlib.jl` library and we leverage `FFTW.jl` for efficient Fast Fourier Transform computations during keyswitches. We use the `Permutations.jl` library for handling permutation-based operations. Our implementation supports multi-threaded and GPU execution.
L000239 | 
L000240 | To verify the correctness of our implementation, we conduct inferences across multiple precision levels (*b*), partial trace extraction levels (*γ*), and model-dataset pairs. For each configuration, we generate random input vectors and perform inference using both a quantized cleartext model and SAFHIRE. We then compare the resulting outputs element-wise. Across all tested configurations, we observe no discrepancies between the cleartext and encrypted inference results, giving us high confidence in the correctness of our implementation. This aligns with our empirical observations of the FHE noise in Appendix D.1.
L000241 | 
L000242 | ## 6.2 Experimental Setup
L000243 | 
L000244 | **Models and Datasets.** We evaluate three representative CNN models commonly used in prior FHE studies [26,43]: ResNet-20 (0.27M parameters), ResNet-18 (11.2M), and ResNet-34 (21.8M) [34]. We use three vision datasets, namely CIFAR-10 [41] (with image size 32 × 32), Tiny [42] (with image size 64 × 64), and ImageNet [22] (with image size 224 × 224). Images across all datasets have three input channels. For efficiency evaluation in SAFHIRE, the semantic content of the images is immaterial; however, the input shape and the number of output classes impact inference time, as they determine the sizes of the first convolutional and final classification layers. We use the standard ReLU function as activation function for SAFHIRE. For ResNet-34 on the ImageNet dataset, we replace the max pooling with average pooling, as the latter is linear and therefore significantly more efficient under FHE.
L000245 | 
L000246 | **FHE Parameterization.** Table 2 presents the different parameters chosen in the SAFHIRE implementation, for different
L000247 | 
L000248 | precision levels *b*. The noise, *D*, and *l* are chosen to guarantee correct decryption of the ciphertext with high probability after each convolution and packing operation. The key size is then chosen to compromise between size, which directly affect memory usage and runtime, and the number of key switches required for fast packing. All parameter choices yield at least 128-bits of security when tested with M. Albrecht's security estimator [2].
L000249 | 
L000250 | **Baselines.** We compare SAFHIRE against ORION [26], a state-of-the-art FHE baseline that is based on the CKKS scheme. ORION is a single-threaded CPU approach that optimizes inference by pairing single-shot multiplex packing with automated bootstrap placement [9]. However, unlike our hybrid RLWE design, ORION keeps all layers encrypted and therefore still requires costly bootstrapping, as shown in Fig. 1. We compare ORION and SAFHIRE only under single-threaded CPU execution since ORION does not support multi-threaded CPU or GPU execution.
L000251 | 
L000252 | **Compute Platform.** We conduct our experiments on three distinct hardware platforms to evaluate CPU and GPU performance separately. CPU-only evaluations are performed on two servers. The first is equipped with two Intel® Xeon® E5-2690 v4 CPUs with 2.60GHz base frequency, providing 56 logical cores total; 925GB of RAM; and runs Ubuntu 20.04. Due to the hardware requirements of Orion, a more powerful server was needed for experiments involving the ResNet-34 model. This second machine, used exclusively for these tests, uses two Intel® Xeon® Platinum 8272L CPUs with a 2.60GHz base frequency and 104 logical cores; 2975GB of RAM; and also runs Ubuntu 20.04. GPU-accelerated experiments are run on an on-demand compute cluster. Each experiment utilizes a node with 24 cores of an AMD EPYC 7543 CPU with a 2.80GHz base frequency and a single NVIDIA A100-SXM4 GPU with 80GB of VRAM. These nodes run Ubuntu 22.04.
L000253 | 
L000254 | **Metrics.** Our evaluation focuses on two metrics: (1) the wall-clock time for client- and server-side operations, and (2) the total communication volume between the client and server. The end-to-end (E2E) latency of SAFHIRE consists of computations on both the client and the server, and the ciphertext transfer time. Network latency is highly dependent on the conditions in the deployment setting and we separately measure the overhead of communication under different network conditions. Client-side operations include encryption, decryption, activations, and requantization, while server-side operations consist of packing, linear operations, and extraction. As the client-side operations are orders of magnitude faster, we mainly focus on optimizing the overhead of server-side operations. We report their individual times, as well as the total sum, which we refer to as *server-side execution time*. Additionally, we also report the accuracy achieved by SAFHIRE under different precision levels.
L000255 | 
L000256 | Picture OCR: [picture_p0009_00](figures/picture_p0009_00_ocr.md)
L000257 | <!-- page 0009 end -->
L000258 | 
L000259 | <!-- page 0010 start -->
L000260 | ![](figures/picture_p0010_00.png)
L000261 | 
L000262 | Table 3: The end-to-end latencies of SAFHIRE over ORION and associated speedups, for different trace extraction levels and precisions. To compute the duration of network communication in SAFHIRE, we assume a conservative network speed of 1.25 MB/s. For each model and precision, we mark the largest speedup in bold.
L000263 | 
L000264 | ![](figures/picture_p0010_02.png)
L000265 | 
L000266 | Table 4: Accuracy of SAFHIRE under different configurations.
L000267 | 
L000268 | ## 6.3 Performance of SAFHIRE Compared to ORION
L000269 | 
L000270 | First, we compare SAFHIRE against ORION on the same hardware for single-threaded execution. Table 3 compares the E2E latency against ORION under a conservative network speed of 1.25 MB/s (10 Mbit/s), for different extraction levels $\gamma$ and precisions $b$. In this setting SAFHIRE offers significant speedups ranging from $1.5\times$ to $10.5\times$. Larger $b$ increases runtime due to larger computational demands. For a fixed model and $b$, speedups increase when increasing $\gamma$ from 0 to 1. We also observe diminishing returns for $b = 8$ when increasing $\gamma$ further to 2. Thus, for $b = 12$ and $b = 16$, $\gamma = 1$ achieves the best speedup compared to ORION. Additionally, Table 4 reports the accuracy achieved by SAFHIRE and ORION. We use A2Q+ [17] for training quantized models under the specified precision of the accumulator. For CIFAR-10, SAFHIRE is within 2.1% accuracy of ORION, while it is within 3.9% for Tiny. While we use the default hyperparameters of A2Q+, this gap can be further reduced by their careful tuning [17].
L000271 | 
L000272 | We further explore the effect of network latency on the end-to-end inference time in Fig. 4. The points on this plot are calculated by summing the computational times for the client and server with an approximated network transfer time. This transfer time is derived by dividing the total exchanged data by a hypothetical bandwidth. We select hypothetical bandwidths ranging from 0.1–300 MB/s such that they are roughly logarithmically spaced and representative of consumer connections (Fig. 4). For simplicity, we assume that the client
L000273 | 
L000274 | ![](figures/picture_p0010_07.png)
L000275 | 
L000276 | Table 5: Breakdown of total inference time between client and server for a single sample inference on Tiny with ResNet-18.
L000277 | 
L000278 | and server have symmetrical upload and download speeds.
L000279 | 
L000280 | Fig. 4 shows that even for a network speed as low as 0.1 MB/s, the inference time of SAFHIRE is comparable or faster than ORION in most settings. For all other points, SAFHIRE outperforms ORION, even at modest network speeds. These results also highlight that even at a network speed as low as 3 MB/s, the inference time for SAFHIRE is close to its performance at much higher speeds, emphasizing that computation, rather than communication, is the primary bottleneck beyond that point. At high speeds, $\gamma = 2$ yields little benefit over $\gamma = 1$, while at low speeds, $\gamma = 1$ clearly outperforms $\gamma = 0$. Overall, $\gamma = 1$ emerges as a robust choice across network regimes.
L000281 | 
L000282 | ## 6.4 Single-threaded Performance of SAFHIRE
L000283 | 
L000284 | Next, we analyze how the different operations in SAFHIRE contribute to its performance for single-threaded execution for inference with a single sample.
L000285 | 
L000286 | Table 5 reports the split of total computational time between the client and the server for Tiny inference with the ResNet-18 model across different values of $b$ and $\gamma$. This table shows that the client-side execution time increases with the extraction level, yet it remains negligible compared to the server-side execution time, which is between $76\times$ and $1903\times$ greater
L000287 | 
L000288 | Picture OCR: [picture_p0010_00](figures/picture_p0010_00_ocr.md), [picture_p0010_02](figures/picture_p0010_02_ocr.md), [picture_p0010_07](figures/picture_p0010_07_ocr.md)
L000289 | <!-- page 0010 end -->
L000290 | 
L000291 | <!-- page 0011 start -->
L000292 | ![](figures/picture_p0011_00.png)
L000293 | 
L000294 | Figure 4: Total inference time for SAFHIRE under varying the network speed between the client and server. We consider networks speeds of 0.1, 0.3, 1, 3, 10, 30, 100, and 300 MB/s.
L000295 | 
L000296 | across all tested settings. Therefore, for the rest of this section, we focus specifically on the server-side operations as they are the dominating factor in total inference latency.
L000297 | 
L000298 | Fig. 5 shows a time breakdown of server-side operations. We make two key observations. First, increasing $\gamma$ beyond 0 significantly reduces the time taken for packing, for all models and values of $b$ but slightly increases the time required for extraction. Second, linear operations require more time as $b$ increases, particularly for ResNet-18 and ResNet-34, but remain constant as $\gamma$ varies and $b$ is fixed.
L000299 | 
L000300 | To further analyze the communication-computation trade-offs, we show the data transfer size to and from the server Fig. 6, for different models and values of $b$ and $\gamma$. For a fixed model and value of $b$, the amount of data sent by the server to the client remains constant across different values of $\gamma$, but the amount of uploaded data varies. This is because for higher values of $\gamma$, we send additional higher-degree polynomials to the server. In exchange for this higher upload cost, increasing $\gamma$ allows the server to spend significantly less time on packing and slightly more on extraction (see Fig. 5).
L000301 | 
L000302 | Both Fig. 5 and Fig. 6 highlight the computation-communication trade-offs. As discussed in Sec. 4.3, this occurs because a higher extraction level means the client provides the server with higher-degree polynomials. This results in fewer key switches for the server, as shown in Table 1,
L000303 | 
L000304 | ![](figures/picture_p0011_06.png)
L000305 | 
L000306 | Figure 5: Breakdown of the server-side execution time for a single sample inference in SAFHIRE across various settings.
L000307 | 
L000308 | which significantly reduces packing time. However, as can be seen, this also significantly increases the amount of data the client must upload. For example, with 16-bit quantization on CIFAR-10, increasing the extraction level from 0 to 2 reduces the server time spent on packing from 76% to 20% of the server-side execution time. In the same setting, however, the data uploaded by the client increases from 4.2 to 83.9 MB.
L000309 | 
L000310 | ## 6.5 Multi-threaded Performance of SAFHIRE
L000311 | 
L000312 | Now, we explore the effects multithreading has on the server-side performance of SAFHIRE. For these experiments, we measure the total server-side execution time while utilizing 1, 4, 8, 16 and 32 threads. Fig. 7 shows the results of these measurements across various precisions $b$ and extraction levels $\gamma$. Notably, for $b = 8$ server-side execution time stays close across different values of $\gamma$. Meanwhile, for $b = 12$ and $b = 16$ the gap between $\gamma = 0$ is significantly higher than for $\gamma = 1$ and $\gamma = 2$, which are relatively comparable to each other.
L000313 | 
L000314 | Across all settings, multithreading provides substantial gains over ORION: 3.21–66.02× on CIFAR-10, 4.20–86.12× on Tiny, and 1.53–18.01× on ImageNet. Higher extraction levels benefit most. For example, on CIFAR-10, the multithreading speedup grows from 2.63× ($\gamma = 0$) to 6.16× ($\gamma = 2$), and on Tiny 3.91× ($\gamma = 0$) to 6.82× ($\gamma = 2$). On ImageNet, the effect is smaller but consistent (2.46× vs. 3.45×). Precision plays a lesser role, though higher $b$ yields slightly larger gains (e.g., 4.8× for $b = 8$ vs. 6.16× for $b = 16$ on CIFAR-10).
L000315 | 
L000316 | Scaling up to 16 threads delivers the largest improvements;
L000317 | 
L000318 | Picture OCR: [picture_p0011_00](figures/picture_p0011_00_ocr.md), [picture_p0011_06](figures/picture_p0011_06_ocr.md)
L000319 | <!-- page 0011 end -->
L000320 | 
L000321 | <!-- page 0012 start -->
L000322 | ![](figures/picture_p0012_00.png)
L000323 | 
L000324 | Figure 6: Breakdown of the client-server communication for a single sample inference in SAFHIRE across various settings.
L000325 | 
L000326 | beyond that, benefits taper off (<5% difference between 16 and 32 threads), with occasional slowdowns arising likely from the overheads of thread management. Moreover, Fig. 8 breaks down how the execution time of individual operations scales with an increasing number of threads, using ResNet-18 with $b = 16$ on the Tiny dataset. These measurements reveal that every operation benefits from multithreading. In this configuration, we observe up to 9.25× speedup for linear operations and between 2.29× and 5.23× speedup for packing, compared to a single-threaded execution.
L000327 | 
L000328 | Overall, SAFHIRE benefits strongly from multithreading, especially at $\gamma = 1$ and $\gamma = 2$, while gains beyond 16 threads are marginal.
L000329 | 
L000330 | ## 6.6 Accelerating SAFHIRE with a GPU
L000331 | 
L000332 | Finally, we enhance the SAFHIRE implementation and offload compute-intensive operations such as key switches, packing and partial extraction to the GPU. Fig. 9 breaks down the execution time for different extraction levels $\gamma$, quantization levels $b$ and when using the CIFAR-10 dataset with a ResNet-20 model, when running SAFHIRE on an A100 GPU. We remark that the communication volume overhead is similar to the one shown in Fig. 6 (top). For $\gamma = 0$ and $b = 8$, a single inference request takes 11.29 s of compute time using a GPU which is a speedup of 14.4× and compared to a single-threaded CPU setting which takes 162.57 s. In line with other experiments, we observe that the execution time reduces as $\gamma$ and $b$ increase,
L000333 | 
L000334 | ![](figures/picture_p0012_06.png)
L000335 | 
L000336 | Figure 7: The breakdown of server-side execution time of SAFHIRE in function of the number of utilized threads.
L000337 | 
L000338 | at the cost of additional communication volume. For all configurations of $\gamma$ and $b$, we notice that the packing operation requires the most server-side compute time, e.g., for $\gamma = 0$ and $b = 16$ the packing operation takes 96.1% of all compute time. Additional GPU-specific optimizations, such as custom kernels, could further reduce this cost. In summary, SAFHIRE benefits substantially from GPU acceleration, making GPUs a promising path for practical FHE inference.
L000339 | 
L000340 | ## 7 Related Work
L000341 | 
L000342 | FHE based neural-network inference has progressed from early proofs of concept to GPU-accelerated systems at ImageNet scale. We group prior work into five strands and position our RLWE-based hybrid within this landscape.
L000343 | 
L000344 | **Leveled FHE and Compiler Tool-Chains.** CRYPTONETS demonstrated end-to-end neural network inference on encrypted MNIST using leveled homomorphic encryption, replacing non-linearities with the square function as the activation [24]. However, CRYPTONETS incurred high latency. Follow-up work addressed both accuracy and efficiency: CRYPTODL achieved higher accuracy by retraining networks with carefully chosen low-degree polynomial approximations of common activations [35], while LOLA reduced latency substantially through optimized data layout and alternating ciphertext representations [7]. Compiler stacks such as CHET
L000345 | 
L000346 | Picture OCR: [picture_p0012_00](figures/picture_p0012_00_ocr.md), [picture_p0012_06](figures/picture_p0012_06_ocr.md)
L000347 | <!-- page 0012 end -->
L000348 | 
L000349 | <!-- page 0013 start -->
L000350 | ![](figures/picture_p0013_00.png)
L000351 | 
L000352 | Figure 8: Breakdown of the duration of individual server operations when increasing the number of threads, for ResNet-18 with the Tiny dataset, while fixing $b = 16$.
L000353 | 
L000354 | and EVA further automated parameter selection, layout, and (where applicable) bootstrapping for CKKS, improving developer productivity while matching or exceeding hand-tuned baselines [18, 19]. These systems remain fully encrypted and therefore pay for polynomial activations and/or bootstrapping.
L000355 | 
L000356 | **Interactive and Hybrid Cryptographic Protocols.** To reduce online latency, several works combine HE with secure two-party computation. GAZELLE evaluates linear layers under CKKS and non-linearities via garbled circuits, achieving sub-second online times on small CNNs but requiring multiple interactive rounds and a semi-honest two-party model [39]. DELPHI refines this MPC/HE split by front-loading rotation/packing costs in a preprocessing phase to further shrink the online path [47]. More recently, SHECHI introduced the first multiparty homomorphic encryption (MHE) compiler, automatically translating Python code into secure distributed computation that combines homomorphic encryption with multiparty computation [51]. SHECHI focuses on distributed analytics such as PCA and genomic workloads, showing up to 15× runtime improvements over prior secure frameworks and highlighting the promise of compiler-based optimization for hybrid cryptographic protocols. Our approach also splits work across cryptographic boundaries, but is *non-interactive*: non-linearities execute locally on the client, avoiding online MPC while still protecting server-side parameters.
L000357 | 
L000358 | **Scalable Fully Encrypted Frameworks.** Recent frameworks push fully encrypted inference to deeper networks. HYPHEN introduces GPU-friendly kernels (RAConv/CACConv) and weight-reuse techniques to bring single-GPU ResNet-18/ImageNet latency to the tens-of-seconds regime [44]. ORION adds single-shot multiplex packing and automated bootstrap placement, outperforming earlier CKKS baselines on ResNet-20 and demonstrating the first FHE-based YOLO inference under CKKS [26]. ENCRYPTEDLLM shows that small GPT-style models can run end-to-end under FHE with large GPU/CPU speedup ratios [21]. All these systems remain fully homomorphic and thus still pay for bootstrapping or high-degree polynomial activations.
L000359 | 
L000360 | **Client-Server Hybrid Execution.** Zama's CONCRETE-
L000361 | 
L000362 | ![](figures/picture_p0013_06.png)
L000363 | 
L000364 | Figure 9: The breakdown of server-side execution time on A100 GPU for a single sample inference using a ResNet-20 model on CIFAR-10 dataset.
L000365 | 
L000366 | ML library exposes hybrid models as a developer feature, allowing certain layers to run on the client in plaintext and the rest under encryption on the server [1]. However, it remains at the level of developer tooling rather than a systematically studied design point. In contrast, our work formalizes the hybrid setting on an RLWE backend, introduces partial-trace packing and other optimizations to reduce key-switch pressure, and provides a systematic evaluation against state-of-the-art FHE framework on diverse neural models and datasets. Moreover, our work explicitly analyzes and mitigates model leakage via randomized shuffling with differential-privacy amplification, dimensions which are unexplored in existing hybrid toolkits.
L000367 | 
L000368 | **Quantization and Low-Precision Accumulators.** Quantization is orthogonal yet complementary to HE. WRAPNET adds overflow-penalty regularization and cyclic activations to maintain accuracy with very low-precision arithmetic [49]. A2Q/A2Q+ constrain weight norms during training to avoid accumulator overflow, recovering near-baseline accuracy with 14–16-bit accumulators on ImageNet-scale networks [15, 17]. We leverage these insights by selecting 8/12/16-bit accumulator widths compatible with our discrete-torus plaintext space.
L000369 | 
L000370 | **Bootstrapping Advances in TFHE.** Programmable bootstrapping over the torus has seen large constant-factor improvements and enabled early CNN experiments under gate-by-gate evaluation [11, 13]. Our design instead avoids bootstrapping entirely, leveraging client side computation and trading extra network round trips for a substantial speed-up.
L000371 | 
L000372 | ## 8 Conclusion
L000373 | 
L000374 | We presented SAFHIRE, a practical hybrid FHE inference framework that eliminates bootstrapping by offloading non-linear operations to the client while keeping linear layers encrypted on the server. This design drastically reduces computation cost, avoids approximation of non-linearities, and ensures model confidentiality through shuffling. Our evaluation on standard CNNs shows that SAFHIRE significantly lowers E2E latency compared to ORION, a state-of-the-art FHE inference system. Overall, SAFHIRE demonstrates that our hybrid approach can make privacy-preserving ML inference both efficient and practical.
L000375 | 
L000376 | Picture OCR: [picture_p0013_00](figures/picture_p0013_00_ocr.md), [picture_p0013_06](figures/picture_p0013_06_ocr.md)
L000377 | <!-- page 0013 end -->
L000378 | 
L000379 | <!-- page 0014 start -->
L000380 | References
L000381 | 
L000382 | [1] Zama AI. Concrete-ml documentation: Hybrid models (client/server). https://docs.zama.ai/concrete-ml/guides/hybrid-models, 2024. Accessed 2025-08-24.
L000383 | [2] Martin R. Albrecht, Rachel Player, and Sam Scott. On the concrete hardness of learning with errors. Cryptology ePrint Archive, Paper 2015/046, 2015.
L000384 | [3] Borja Balle, James Bell, Adrià Gascón, and Kobbi Nissim. The privacy blanket of the shuffle model. In *Annual International Cryptology Conference*, pages 638–667. Springer, 2019.
L000385 | [4] Sayan Biswas, Kangsoo Jung, and Catuscia Palamidessi. Tight differential privacy guarantees for the shuffle model with k-randomized response. In *International Symposium on Foundations and Practice of Security*, pages 440–458. Springer, 2023.
L000386 | [5] Andrea Bittau, Úlfar Erlingsson, Petros Maniatis, Ilya Mironov, Ananth Raghunathan, David Lie, Mitch Rudominer, Ushasree Kode, Julien Tinnes, and Bernhard Seefeld. Prochlo: Strong privacy for analytics in the crowd. In *Proceedings of the 26th symposium on operating systems principles*, pages 441–459, 2017.
L000387 | [6] Jean-Philippe Bossuat, Christian Mouchet, Juan Troncoso-Pastoriza, and Jean-Pierre Hubaux. Efficient bootstrapping for approximate homomorphic encryption with non-sparse keys. In *Annual International Conference on the Theory and Applications of Cryptographic Techniques*, pages 587–617. Springer, 2021.
L000388 | [7] Alon Brutzkus, Ran Gilad-Bachrach, and Oren Elisha. Low latency privacy preserving inference. In *International Conference on Machine Learning*, pages 812–821. PMLR, 2019.
L000389 | [8] Philippe Chartier, Michel Koskas, and Mohammed Lemou. Exploring general cyclotomic rings in torus-based fully homomorphic encryption: Part i - prime power instances. Cryptology ePrint Archive, Paper 2025/488, 2025.
L000390 | [9] Jung Hee Cheon, Andrey Kim, Miran Kim, and Yongsoo Song. Homomorphic encryption for arithmetic of approximate numbers. In *International conference on the theory and application of cryptology and information security*, pages 409–437. Springer, 2017.
L000391 | [10] Albert Cheu, Adam Smith, Jonathan Ullman, David Zeber, and Maxim Zhilyaev. Distributed differential privacy via shuffling. In *Annual international conference on the theory and applications of cryptographic techniques*, pages 375–403. Springer, 2019.
L000392 | 
L000393 | [11] Ilaria Chillotti, Nicolas Gama, Mariya Georgieva, and Malika Izabachène. Faster fully homomorphic encryption: Bootstrapping in less than 0.1 seconds. In *Advances in Cryptology – ASIACRYPT 2016*, volume 10031 of *Lecture Notes in Computer Science*, pages 3–33. Springer, 2016.
L000394 | [12] Ilaria Chillotti, Nicolas Gama, Mariya Georgieva, and Malika Izabachène. Tfhe: fast fully homomorphic encryption over the torus. *Journal of Cryptology*, 33(1):34–91, 2020.
L000395 | [13] Ilaria Chillotti, Nicolas Gama, Mariya Georgieva, and Malika Izabachène. Tfhe: Fast fully homomorphic encryption over the torus. *Journal of Cryptology*, 33(1):34–91, 2020.
L000396 | [14] Ian Colbert, Alessandro Pappalardo, and Jakoba Petri-Koenig. A2q: Accumulator-aware quantization with guaranteed overflow avoidance. In *Proceedings of the IEEE/CVF International Conference on Computer Vision*, pages 16989–16998, 2023.
L000397 | [15] Ian Colbert, Alessandro Pappalardo, and Jakoba Petri-Koenig. A2q: Accumulator-aware quantization with guaranteed overflow avoidance. In *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023.
L000398 | [16] Ian Colbert, Alessandro Pappalardo, Jakoba Petri-Koenig, and Yaman Umuroglu. A2q+: Improving accumulator-aware weight quantization. In *Forty-first International Conference on Machine Learning*, 2024.
L000399 | [17] Ian Colbert, Alessandro Pappalardo, Jakoba Petri-Koenig, and Yaman Umuroglu. A2q+: Improving accumulator-aware weight quantization. In *Proceedings of the 41st International Conference on Machine Learning (ICML)*, Proceedings of Machine Learning Research. PMLR, 2024.
L000400 | [18] Roshan Dathathri, Blagovesta Kostova, Olli Saarikivi, Wei Dai, Kim Laine, and Madanlal Musuvathi. Eva: An encrypted vector arithmetic language and compiler for efficient homomorphic computation. In *Proceedings of the 41st ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*, pages 546–561. ACM, 2020.
L000401 | [19] Roshan Dathathri, Olli Saarikivi, Hao Chen, Kim Laine, Kristin Lauter, Saeed Maleki, Madanlal Musuvathi, and Todd Mytkowicz. Chet: An optimizing compiler for fully-homomorphic neural-network inferencing. In *Proceedings of the 40th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI)*, pages 142–156. ACM, 2019.
L000402 | <!-- page 0014 end -->
L000403 | 
L000404 | <!-- page 0015 start -->
L000405 | [20] Ingrid Daubechies, Ronald DeVore, Simon Foucart, Boris Hanin, and Guergana Petrova. Nonlinear approximation and (deep) relu networks. *Constructive Approximation*, 55(1):127–172, 2022.
L000406 | [21] Leo de Castro, Daniel Escudero, Adya Agrawal, Antigoni Polychroniadou, and Manuela Veloso. Encryptedllm: Secure large language model inference with fully homomorphic encryption. In *Proceedings of the 42nd International Conference on Machine Learning (ICML) – Poster*, 2025. OpenReview preprint.
L000407 | [22] Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li, and Li Fei-Fei. Imagenet: A large-scale hierarchical image database. In *2009 IEEE conference on computer vision and pattern recognition*, pages 248–255. IEEE, 2009.
L000408 | [23] Matthew F Dixon, Igor Halperin, Paul Bilokon, et al. *Machine learning in finance*, volume 1170. Springer, 2020.
L000409 | [24] Nathan Dowlin, Ran Gilad-Bachrach, Kim Laine, Kristin Lauter, Michael Naehrig, and John Wernsing. Cryptonets: Applying neural networks to encrypted data with high throughput and accuracy. In *Proceedings of the 33rd International Conference on Machine Learning (ICML)*, volume 48 of *Proceedings of Machine Learning Research*, pages 201–210. PMLR, 2016.
L000410 | [25] Cynthia Dwork, Aaron Roth, et al. The algorithmic foundations of differential privacy. *Foundations and trends® in theoretical computer science*, 9(3–4):211–407, 2014.
L000411 | [26] Austin Ebel, Karthik Garimella, and Brandon Reagen. Orion: A fully homomorphic encryption framework for deep learning. In *Proceedings of the 30th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2, ASPLOS ’25*, page 734–749, New York, NY, USA, 2025. Association for Computing Machinery.
L000412 | [27] Úlfar Erlingsson, Vitaly Feldman, Ilya Mironov, Ananth Raghunathan, Kunal Talwar, and Abhradeep Thakurta. Amplification by shuffling: From local to central differential privacy via anonymity. In *Proceedings of the Thirtieth Annual ACM-SIAM Symposium on Discrete Algorithms*, pages 2468–2479. SIAM, 2019.
L000413 | [28] Vitaly Feldman, Audra McMillan, and Kunal Talwar. Hiding among the clones: A simple and nearly optimal analysis of privacy amplification by shuffling. In *2021 IEEE 62nd Annual Symposium on Foundations of Computer Science (FOCS)*, pages 954–964. IEEE, 2022.
L000414 | 
L000415 | [29] Vitaly Feldman, Audra McMillan, and Kunal Talwar. Stronger privacy amplification by shuffling for rényi and approximate differential privacy. In *Proceedings of the 2023 Annual ACM-SIAM Symposium on Discrete Algorithms (SODA)*, pages 4966–4981. SIAM, 2023.
L000416 | [30] Craig Gentry. Fully homomorphic encryption using ideal lattices. In *Proceedings of the forty-first annual ACM symposium on Theory of computing*, pages 169–178, 2009.
L000417 | [31] Ran Gilad-Bachrach, Nathan Dowlin, Kim Laine, Kristin Lauter, Michael Naehrig, and John Wernsing. Cryptonets: Applying neural networks to encrypted data with high throughput and accuracy. In *International conference on machine learning*, pages 201–210. PMLR, 2016.
L000418 | [32] Robert M Gray et al. Toeplitz and circulant matrices: A review. *Foundations and Trends® in Communications and Information Theory*, 2(3):155–239, 2006.
L000419 | [33] Hafsa Habehh and Suril Gohel. Machine learning in healthcare. *Current genomics*, 22(4):291–300, 2021.
L000420 | [34] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition. In *Proceedings of the IEEE conference on computer vision and pattern recognition*, pages 770–778, 2016.
L000421 | [35] Ehsan Hesamifard, Hassan Takabi, and Mehdi Ghasemi. Cryptodl: towards deep learning over encrypted data. In *Annual Computer Security Applications Conference (ACSAC 2016), Los Angeles, California, USA*, volume 11, pages 1–2, 2016.
L000422 | [36] Ehsan Hesamifard, Hassan Takabi, Mehdi Ghasemi, and Rebecca N Wright. Privacy-preserving machine learning as a service. *Proceedings on Privacy Enhancing Technologies*, 2018.
L000423 | [37] Fatima Hussain, Rasheed Hussain, Syed Ali Hassan, and Ekram Hossain. Machine learning in iot security: Current solutions and future challenges. *IEEE Communications Surveys & Tutorials*, 22(3):1686–1721, 2020.
L000424 | [38] Takumi Ishiyama, Takuya Suzuki, and Hayato Yamana. Highly accurate cnn inference using approximate activation functions over homomorphic encryption. In *2020 IEEE International Conference on Big Data (Big Data)*, pages 3989–3995. IEEE, 2020.
L000425 | [39] Chiraag Juvekar, Vinod Vaikuntanathan, and Anantha P. Chandrakasan. Gazelle: A low latency framework for secure neural network inference. In *27th USENIX Security Symposium (USENIX Security 18)*, pages 1651–1669. USENIX Association, 2018.
L000426 | <!-- page 0015 end -->
L000427 | 
L000428 | <!-- page 0016 start -->
L000429 | [40] Antti Koskela, Mikko A Heikkilä, and Antti Honkela. Numerical accounting in the shuffle model of differential privacy. *Transactions on machine learning research*, 2023.
L000430 | [41] Alex Krizhevsky, Geoffrey Hinton, et al. Learning multiple layers of features from tiny images. 2009.
L000431 | [42] Yann Le and Xuan Yang. Tiny imagenet visual recognition challenge. *CS 231N*, 7(7):3, 2015.
L000432 | [43] Joon-Woo Lee, HyungChul Kang, Yongwoo Lee, Woosuk Choi, Jieun Eom, Maxim Deryabin, Eunsang Lee, Junghyun Lee, Donghoon Yoo, Young-Sik Kim, et al. Privacy-preserving machine learning with fully homomorphic encryption for deep neural network. *IEEE Access*, 10:30039–30054, 2022.
L000433 | [44] Joon-Woo Lee, HyungChul Kang, Yongwoo Lee, Woosuk Choi, Jieun Eom, Maxim Deryabin, Eunsang Lee, Junghyun Lee, Donghoon Yoo, Young-Sik Kim, et al. Hyphen: Enabling large-scale homomorphic evaluation of deep neural networks. arXiv preprint, 2023.
L000434 | [45] Chiara Marcolla, Victor Lucasas, Marc Manzano, Riccardo Bassoli, Frank HP Fitzek, and Najwa Aaraj. Survey on fully homomorphic encryption, theory, and applications. *Proceedings of the IEEE*, 110(10):1572–1609, 2022.
L000435 | [46] Fatemehsadat Mireshghallah, Mohammadkazem Taram, Prakash Ramrakhyani, Ali Jalali, Dean Tullsen, and Hadi Esmaeilzadeh. Shredder: Learning noise distributions to protect inference privacy. In *Proceedings of the Twenty-Fifth International Conference on Architectural Support for Programming Languages and Operating Systems*, pages 3–18, 2020.
L000436 | [47] Pratyush Mishra, Ryan Lehmkuhl, Akshayaram Srinivasan, Wenting Zheng, and Raluca Ada Popa. Delphi: A cryptographic inference service for neural networks. In *29th USENIX Security Symposium (USENIX Security 20)*, pages 2505–2522. USENIX Association, 2020.
L000437 | [48] Kevin Nam, Hyunyoung Oh, Hyungon Moon, and Yunheung Paek. Accelerating n-bit operations over tfhe on commodity cpu-fpga. In *Proceedings of the 41st IEEE/ACM International Conference on Computer-Aided Design*, pages 1–9, 2022.
L000438 | [49] Renkun Ni, Hong min Chu, Oscar Castaneda, Ping yeh Chiang, Christoph Studer, and Tom Goldstein. Wrapnet: Neural net inference with ultra-low-precision arithmetic. In *International Conference on Learning Representations*, 2021.
L000439 | [50] Oded Regev. On lattices, learning with errors, random linear codes, and cryptography. *Journal of the ACM (JACM)*, 56(6):1–40, 2009.
L000440 | 
L000441 | [51] Haris Smajlović, David Froelicher, Ariya Shajii, Bonnie Berger, Hyunghoon Cho, and Ibrahim Numanagić. Shechi: A secure distributed computation compiler based on multiparty homomorphic encryption. In *Proceedings of the 34th USENIX Security Symposium (USENIX Security 25)*. USENIX Association, 2025.
L000442 | [52] Chengliang Zhang, Minchen Yu, Wei Wang, and Feng Yan. {MArk}: Exploiting cloud services for {Cost-Effective}, {SLO-Aware} machine learning inference serving. In *2019 USENIX Annual Technical Conference (USENIX ATC 19)*, pages 1049–1062, 2019.
L000443 | [53] Peng Zhang, Dongyan Qiu, Ao Duan, and Hongwei Liu. Efficient homomorphic approximation of max pooling for privacy-preserving deep learning. In *International Conference on Machine Learning for Cyber Security*, pages 70–80. Springer, 2024.
L000444 | <!-- page 0016 end -->
L000445 | 
L000446 | <!-- page 0017 start -->
L000447 | A Table of Notation
L000448 | 
L000449 | We list in Table 6 the key notations used in this paper.
L000450 | 
L000451 | ![](figures/picture_p0017_02.png)
L000452 | 
L000453 | Table 6: Relevant RLWE parameters
L000454 | 
L000455 | B Proof of Lem. 1
L000456 | 
L000457 | Let $P \in \mathcal{K}$ and $0 \le i \le N - 1$. Using Equations (23) and (24) from Chartier et al. [8], for all $Q \in \mathcal{K}$, we obtain:
L000458 | 
L000459 | $$
L000460 | \mathrm{Tr}_{\mathcal{K}_1/\mathcal{K}_0}(Q(X)) = \sum_{i=1}^{t-1} Q(X^i) \quad (1)
L000461 | $$
L000462 | 
L000463 | $$
L000464 | \mathrm{Tr}_{\mathcal{K}_2/\mathcal{K}_1}(Q(X)) = \sum_{i=0}^{t-1} Q(X^{it+1}) \quad (2)
L000465 | $$
L000466 | 
L000467 | Substituting $Q(X)$ for $\bar{\Omega}_i^*(X)P(X)$ in (1) yields the first result, and composing this with (2) yields the second. $\square$
L000468 | 
L000469 | C Proof of Th. 2
L000470 | 
L000471 | Let, in any given round, the convolution outputs satisfy $(\varepsilon_0, \delta_0)$-local DP. Then, by the very design of SAFHIRE, the convolution outputs of each layer are shuffled by the server, independently in each round, before being sent to the client.
L000472 | 
L000473 | ![](figures/picture_p0017_11.png)
L000474 | 
L000475 | Figure 10: The distribution of noise from the fast packing operation for varying precision and extraction levels.
L000476 | 
L000477 | Therefore, the result follows from Theorem 3.8 of Feldman et al. [28]. $\square$
L000478 | 
L000479 | D Implementation
L000480 | 
L000481 | D.1 FHE Noise in SAFHIRE
L000482 | 
L000483 | Fig. 10 shows the noise distribution induced by fast packing on the outputs of the first layer of ResNet-20 when applied to the CIFAR-10 dataset, for different extraction levels $\gamma$ and precision levels $b$. As long as the noise falls within the indicated boundaries, the decryption is correct. For the given combinations of $\gamma$ and $b$, we observe that the noise level remains within the allotted boundaries. While we cannot formally exclude pathological cases, our empirical evidence strongly suggests that decryption failure does not occur in practice for our parameter choices.
L000484 | 
L000485 | Picture OCR: [picture_p0017_02](figures/picture_p0017_02_ocr.md), [picture_p0017_11](figures/picture_p0017_11_ocr.md)
L000486 | <!-- page 0017 end -->
