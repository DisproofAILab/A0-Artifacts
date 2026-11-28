Offline

Rd 1

P1

P2

P3

Nonce shares $g_h(i)$

(P2P)

($\tilde{H}_h, \tilde{b}_h, \Phi_h, \text{CSA}_1$)

(broadcast)

Rd 2

CSCP group comparisons

Rd 3

CSCP prefix cascade $\rightarrow c, \delta$

$w_1 = (\sum \tilde{H} + [B/\alpha] - c + \delta) \mod 16$

Online (1 round)

$\mu$ arrives

$c \leftarrow H(\mu \parallel w_1)$

$\tilde{c}$

$z_1 = \hat{y}_1 + c \cdot s_{1,1}$

$z_2 = \hat{y}_2 + c \cdot s_{1,2}$

$z_1$

$z_2$

$z = \sum \lambda_i z_i$, hint $h$
Verify(pk, $\mu$, $\sigma$)

$\sigma = (\tilde{c}, z, h)$

P2P

Broadcast

MPC (Beaver)