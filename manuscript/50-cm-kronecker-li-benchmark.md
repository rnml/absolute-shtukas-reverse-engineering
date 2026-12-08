# 50 — CM benchmark: Kronecker limit, Li coefficients and the single-class obstruction

**Status:** CM1–CM2 are classical identities restated in the notation of this project; their literature sources were cited from memory and not audited, and the identities were confirmed numerically (CM4). CM3 is proved here and is self-contained apart from the Fourier expansion and the Kronecker limit formula. CM4 is experimental. No positivity statement for a fixed L-function is proved. Tracks F0.5 (genus-one height) and F0.8 (spectral sign). Independent review pending.

**Purpose.** At CM points of the modular curve the two open foundational items meet in one function. The genus-one stable height is the first Taylor coefficient of an Eisenstein series at $s=1$. The Li coefficients of the Dedekind zeta function of the CM field are the higher Taylor coefficients of the same series, summed over the Galois orbit. This gives a test for any proposed positivity mechanism: it must pass through the orbit sum, because the statement is false at one point.

## Notation

For $\tau=x+iy$ in the upper half plane put

```math
E^*(\tau,s)=\pi^{-s}\Gamma(s)\,\frac12\sum_{(m,n)\ne(0,0)}\frac{y^s}{|m\tau+n|^{2s}},\qquad
\xi(u)=\pi^{-u/2}\Gamma(u/2)\zeta(u).
```

Then $E^*(\tau,s)=E^*(\tau,1-s)$, the only poles are simple at $s=0,1$, the residue at $s=1$ is $1/2$, and

```math
E^*(\tau,s)=\xi(2s)y^s+\xi(2s-1)y^{1-s}
+4\sqrt y\sum_{n\ge1}n^{s-1/2}\sigma_{1-2s}(n)K_{s-1/2}(2\pi ny)\cos(2\pi nx).
```

Put $H(\tau)=-\log\bigl(\sqrt y\,|\eta(\tau)|^2\bigr)$. This function is invariant under the modular group. It equals the stable Faltings height of the elliptic curve $\mathbb C/(\mathbb Z+\mathbb Z\tau)$ plus a constant that depends only on the normalization of the metric. We do not fix that constant here.

For a finite multiset $P$ of points of the upper half plane put

```math
F_P(s)=s(s-1)\sum_{\tau\in P}E^*(\tau,s),\qquad
\lambda_n(P)=\frac1{(n-1)!}\frac{d^n}{ds^n}\Bigl[s^{n-1}\log F_P(s)\Bigr]_{s=1}.
```

$F_P$ is entire of order one, real on the real axis, and $F_P(s)=F_P(1-s)$, $F_P(1)=|P|/2$. In particular $\lambda_1=(\log F_P)'(1)$ and $\lambda_2=2(\log F_P)'(1)+(\log F_P)''(1)$.

## CM1. The first coefficient is the height (Kronecker)

**Statement.** For every $\tau$,

```math
\lambda_1(\{\tau\})=1+\gamma-\log 4\pi+2H(\tau).
```

**Proof.** The Kronecker limit formula gives $E^*(\tau,s)=\frac1{2(s-1)}+\frac{\gamma-\log4\pi}{2}+H(\tau)+O(s-1)$. Multiply by $s(s-1)$ and differentiate at $s=1$. ∎

By linearity of $F_P'(1)$ and $F_P(1)=|P|/2$, $\lambda_1(P)$ is $1+\gamma-\log4\pi$ plus twice the mean of $H$ over $P$.

## CM2. The orbit sum is the Dedekind zeta function

Let $-D<0$ be a fundamental discriminant, $K=\mathbb Q(\sqrt{-D})$, $w$ the number of roots of unity, and $P_D$ the set of points $\tau_Q=(-b+i\sqrt D)/(2a)$ for the reduced primitive forms $Q=(a,b,c)$ of discriminant $-D$. Counting ideals by forms gives $w\,\zeta_K(s)=(\sqrt D/2)^{-s}\,2\sum_Q E(\tau_Q,s)$, hence

```math
\Lambda_K(s):=D^{s/2}(2\pi)^{-s}\Gamma(s)\zeta_K(s)=\frac2w\sum_{\tau\in P_D}E^*(\tau,s).
```

**Consequences.**

1. $\lambda_n(P_D)$ is the $n$-th Li coefficient of $\zeta_K$. It equals $\lambda_n(\zeta)+\lambda_n(\chi_{-D})$.
2. By Li's criterion (Li; Bombieri–Lagarias; not audited against the sources), ERH for $\zeta_K$ holds if and only if $\lambda_n(P_D)\ge0$ for every $n\ge1$. Only the direction "ERH implies $\lambda_2\ge0$" is used below, and CM3 proves it directly.
3. By CM1, $\lambda_1(\zeta_K)=1+\gamma-\log4\pi+2\,\overline H(D)$, where $\overline H(D)$ is the mean of $H$ over $P_D$. This is the Chowla–Selberg (Lerch) formula in logarithmic-derivative form: the height of the CM elliptic curve is an affine function of $L'/L(1,\chi_{-D})+\tfrac12\log D$.

So the same completed function carries the genus-one case of the F0.5 height (first coefficient) and the F0.8 sign problem for $\zeta_K$ (all coefficients). Nothing here is new; the references are below.

## CM3. Positivity fails at a single point

**Statement.** Uniformly for $y\ge1$,

```math
\lambda_1(\{iy\})=\frac{\pi}{3}y-\log y+1+\gamma-\log4\pi+O(ye^{-2\pi y}),\qquad
\lambda_2(\{iy\})=-\frac{\pi^2}{9}y^2+\frac{4\pi}{3}y\log y+O(y).
```

The same holds for $\tau=x+iy$ with any real $x$. In particular $\lambda_2(\{\tau\})<0$ for all sufficiently large $y$, and then $E^*(\tau,\cdot)$ has a zero off the line $\Re s=1/2$.

**Proof.** Write $A(s)=s(s-1)\xi(2s)$ and $B(s)=s(s-1)\xi(2s-1)$. Then $F(s)=A(s)y^s+B(s)y^{1-s}+R(s)$, where $R$ and its first two derivatives at $s=1$ are $O(\sqrt y\,e^{-2\pi y})$ by the Bessel bound. One has $A(1)=0$, $A'(1)=\xi(2)=\pi/6$, $B(1)=1/2$ and $B'(1)=\tfrac12+\tfrac{\gamma-\log4\pi}{2}$. Therefore $F(1)=\tfrac12$ and

```math
F'(1)=\frac{\pi}{6}y-\frac12\log y+B'(1)+\dots,\qquad
F''(1)=\frac{\pi}{3}y\log y+A''(1)y+\frac12\log^2y-2B'(1)\log y+B''(1)+\dots
```

Then $\lambda_1=2F'(1)$ and $\lambda_2=2\lambda_1+2F''(1)-\lambda_1^2$. The terms $\log^2 y$ cancel. The leading terms are $-(\pi y/3)^2$ and $\tfrac{2\pi}{3}y\log y+\tfrac{2\pi}{3}y\log y$. For the last claim, put $u=s-\tfrac12$. The function $F$ is entire of order one and even in $u$, so it is an entire function of $w=u^2$ of order $\tfrac12$, and Hadamard's theorem gives $F=Cw^m\prod_k(1-w/w_k)$ with no exponential factor. If all zeros are on the critical line, then $w_k=-\gamma_k^2$ with $\gamma_k$ real, and termwise differentiation at $u=\tfrac12$ gives

```math
\lambda_2=2(\log F)'+(\log F)''=\sum_k\frac{4\gamma_k^2}{(\gamma_k^2+\frac14)^2}\ \ge0,
```

where a zero at $u=0$ contributes $0$. This is the case $n=2$ of Li's criterion, proved directly. ∎

**Remarks.**

- $\lambda_1(\{\tau\})$ is positive at every $\tau$ in the tested range; its value at $\tau=e^{2\pi i/3}$ is $0.0797\ldots$. So the first coefficient admits a pointwise bound, and the second does not.
- Numerically $\lambda_2(\{iy\})$ changes sign at $y\approx7.577$ (CM4). Off-line and real zeros of Epstein zeta functions of single classes are classical (Davenport–Heilbronn; Bateman–Grosswald report a real zero in $(1/2,1)$ beyond a threshold near $y\approx7.06$). We did not audit those sources and do not use them.
- An Epstein zeta function of one class is the mean over class-group characters $\psi$ of $\overline\psi(Q)L_K(s,\psi)$. So a linear average of L-functions can violate the sign condition although each member is expected to satisfy it. This does not contradict TA1–3 of Chapter 49: there the *quadratic forms* are averaged, not the L-functions.

## CM4. Numerical record (experimental)

`python3 computations/check_cm_li.py` (mpmath 1.3.0, 30 digits) gives:

- CM1–CM2: for $D\in\{3,4,7,8,11,15,19,20,23,43,47,67,163,167,239\}$ three independent evaluations of $\lambda_1(\zeta_K)$ agree to $7\cdot10^{-11}$: the mean of $H$ over $P_D$; $\lambda_1(\zeta)+\lambda_1(\chi_{-D})$ from digamma and Stieltjes values; direct differentiation of $F_{P_D}$. In all these cases $\lambda_2(\zeta_K)>0$.
- CM3: $\lambda_2(\{iy\})$ is $2.056$ at $y=7$, $-1.842$ at $y=8$, $-34.39$ at $y=12$, $-1134.9$ at $y=40$; $(\lambda_2-\text{main terms})/y$ stays between $-0.2$ and $0.05$ for $3\le y\le40$.
- Principal class alone against the orbit: for $D=239,311,479$ the principal point has $y=\sqrt D/2=7.73,\ 8.82,\ 10.94$ and $\lambda_2=-0.63,\ -6.24,\ -23.04$, while the full orbit has $\lambda_2=3.10,\ 3.19,\ 3.57$.

Derivatives are computed by sixth-order central differences with step $1/64$, using the exact value $F_P(1)=|P|/2$. This is a numerical test, not a proof.

## What this says about F0.5 and F0.8

1. **A bridge that is exact.** In genus one, at CM points, the height of F0.5 and the first Li coefficient of F0.8 are the same number up to a universal constant (CM1–CM2). A theory that produces both sides should reproduce this identity as its first compatibility check.
2. **Orbit-level, not point-level.** Any sign argument for $\lambda_n$, $n\ge2$, that is local on the modular curve (a pointwise inequality for a function of $\tau$, or a kernel that is positive on all point masses) is refuted by CM3. The positive sign for $\zeta_K$ in CM4 comes only after the sum over the class group. For $D>230$ the principal point alone has the wrong sign.
3. **The cusp is the obstruction.** The negative term $-(\pi y/3)^2$ comes from the constant term $\xi(2s)y^s$. In $P_D$ only the classes with small $a$ are high in the cusp. Equidistribution of CM points (Duke) is not enough by itself, because $\lambda_2$ is not a bounded function near the cusp; the mass of $P_D$ at height $y$ must be controlled with weight $y^2$.

**Exact open lemma.** Find a function-theoretic or geometric reason, uniform in $D$, for $\lambda_2(P_D)\ge0$ that uses the orbit structure of $P_D$ and does not use the Euler product of $\zeta_K$. By $\lambda_2(P_D)=\lambda_2(\zeta)+\lambda_2(\chi_{-D})$ and the known unconditional positivity of low Li coefficients for $\zeta$, this is a statement about one quadratic character.

**Reproducible continuation.** Extend `li12` in the script to $\lambda_3$; express $\lambda_2(P)$ as a mean over pairs of points of an explicit two-point function (the second Taylor coefficient of $E^*$ is a Green-type regularized integral of $H$); test whether that two-point function is conditionally positive on measures with a fixed first moment of $y$.

## Relation to other parts of the record

- Chapter 49 (TA1–3) averages the signed quadratic forms over twists. CM3 concerns a linear average of L-functions. The two statements are compatible.
- Chapter 43 (AS1–4) shows that a zero off the line forces instability of window infima. The single-class Epstein functions of CM3 are explicit functions with a functional equation, a Dirichlet series and no Euler product, for which this instability must occur. They can serve as negative controls for the certificate routines of Chapters 28 and 33. This test was not executed here.
- No open branch or pull request at the base commit treats CM points, Epstein zeta functions or Li coefficients (searched: main, PR heads 1, 3, 6, 7 and the roadmap branch).

## References

None of the sources below was read for this chapter. They are cited from memory for attribution. The identities taken from them were checked numerically in CM4, and the only sign statement used is proved in CM3.

- E. Bombieri, J. C. Lagarias, *Complements to Li's criterion for the Riemann hypothesis*, J. Number Theory 77 (1999), 274–287.
- X.-J. Li, *The positivity of a sequence of numbers and the Riemann hypothesis*, J. Number Theory 65 (1997), 325–333.
- S. Chowla, A. Selberg, *On Epstein's zeta-function*, J. reine angew. Math. 227 (1967), 86–110. Kronecker limit formula and the CM evaluation.
- P. Deligne, *Preuve des conjectures de Tate et de Shafarevitch (d'après G. Faltings)*, Séminaire Bourbaki 616 (1983–84). Height of an elliptic curve in terms of $|\Delta(\tau)|(\Im\tau)^6$.
- H. Davenport, H. Heilbronn, *On the zeros of certain Dirichlet series*, J. London Math. Soc. 11 (1936); P. T. Bateman, E. Grosswald, *On Epstein's zeta function*, Acta Arith. 9 (1964), 365–373. Background only.
