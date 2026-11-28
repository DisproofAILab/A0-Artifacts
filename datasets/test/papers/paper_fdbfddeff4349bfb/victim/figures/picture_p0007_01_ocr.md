(a) TALUS-TEE

TEE Coordinator (holds $s_2, t_0$)

Signer 1

Signer 2

...

Signer T

**Offline** — 1 round

**Online** — 1 round

Coordinator: $c \leftarrow H(\mu \parallel w_1)$

Each signer: $z_i = \hat{y}_i + c \cdot s_{k_i}$

Coordinator: $z = \sum \lambda_i z_i$

Hint from **public data** (no $s_2$)

$\sigma = (\tilde{c}, z, h)$

(b) TALUS-MPC

$P_1$

$P_2$

...

$P_N$

pairwise PRF seeds

**Offline** — 3+ rounds

**Online** — 1 round (identical to TEE)

Any party: $c \leftarrow H(\mu \parallel w_1)$

Each signer: $z_i = \hat{y}_i + c \cdot s_{k_i}$

$z = \sum \lambda_i z_i$

Hint from **public data** (no $s_2$)

$\sigma = (\tilde{c}, z, h)$