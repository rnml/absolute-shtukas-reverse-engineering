# 51 — Addendum to CD1–2: rigidity from the unit-shift relations alone

**Status:** LR1(a) and LR1(b) are reductions, proved here, to two classical theorems on additive functions (Erdős; Wirsing). Neither source was read for this chapter; both statements are quoted from memory and from secondary descriptions, so LR1 is **conditional on those statements as written below**. LR2 is elementary. This is an obstruction only. Track F0.5c. Independent review pending.

**Relation to Chapter 29.** Theorem CD2 proves that a coherent scalar defect with $|E(x,y)|\le C(x+y)$ for *all* positive rational pairs comes from $L=k\log$. The last paragraph of section CD treats the family $1+(p^{p^j}-1)=p^{p^j}$ for a logarithm of *finite support*. This addendum removes both restrictions in one direction: it uses only the relations $n+1=(n+1)$, allows any real multiplicative logarithm, and replaces the bound $O(n)$ by $o(n)$ or $o(n\log n)$ on those relations. It does not replace CD2, whose proof is self-contained.

## LR1. Statement

Let $L:\mathbb Z_{>0}\to\mathbb R$ be completely additive, $D(n)=nL(n)$, and $E(x,y)=D(x+y)-D(x)-D(y)$ as in CD1. Note $E(n,1)=D(n+1)-D(n)$.

**Theorem LR1.**

- (a) If $E(n,1)=o(n)$, then $L=k\log$ for a real $k$.
- (b) If $E(n,1)=o(n\log n)$, then $L=k\log$ for a real $k$.

Conversely $L=k\log$ gives $E(n,1)=k\log n+O(1)$. So the unit-shift defect of a real Leibniz map is either $O(\log n)$ or not $o(n\log n)$.

**Inputs (not audited).**

- (E) Erdős, *On the distribution function of additive functions*, Ann. of Math. 47 (1946): an additive $f$ with $f(n+1)-f(n)\to0$ is $c\log n$.
- (W) Wirsing: a completely additive $f$ with $f(n+1)-f(n)=o(\log n)$ is $c\log n$. Wirsing's first paper on the subject is *A characterization of $\log n$ as an additive arithmetic function*, Symposia Mathematica IV, Academic Press 1970, 45–57. Secondary descriptions (the introduction of A. P. Mangerel, Ramanujan J. 59 (2022), arXiv:2108.12351, as returned by a literature search) attribute the $o(\log n)$ form for completely additive functions to Wirsing and call it best possible. We could not open either text from the working environment. A reviewer should confirm (W) before promoting LR1(b).

**Proof.** Put $\delta(n)=E(n,1)=(n+1)L(n+1)-nL(n)$. Since $L(1)=0$, summation gives $nL(n)=\sum_{k<n}\delta(k)$.

(a) If $\delta(n)=o(n)$ then $nL(n)=o(n^2)$, so $L(n)=o(n)$ and $L(n+1)-L(n)=(\delta(n)-L(n+1))/n\to0$. Apply (E).

(b) If $\delta(n)=o(n\log n)$ then $nL(n)=o(n^2\log n)$, so $L(n)=o(n\log n)$ and $L(n+1)-L(n)=(\delta(n)-L(n+1))/n=o(\log n)$. Apply (W). ∎

## LR2. Consequences (elementary)

1. **No rational-valued example.** If $k\ne0$ then $2k\log2$ and $3k\log3$ are not both rational, because $\log3/\log2$ is irrational. So a nonzero rational-valued Leibniz map has unit-shift defect that is not $o(n\log n)$, given (W), and not $o(n)$, given (E).
2. **Sharpness of the scale.** For $D_p(n)=n\,v_p(n)/p$ one has $E(p^k-1,1)=p^k\cdot k/p=n\log n/(p\log p)$ at $n=p^k$. So the threshold $n\log n$ cannot be raised.
3. **Reading for AD1–AD4.** The quotient of Chapter 18 imposes one additive relation. By LR1 one cannot impose, even approximately and with real coefficients, the single infinite family $\{n+1=(n+1)\}$ and keep anything except the Archimedean map $k\,n\log n$. Its Wronskian on $a+b=c$ is $k\,ab\log(b/a)$, which has no radical.
4. **Not excluded.** Maps to a module of higher rank with additivity only after a relation-dependent projection (AD1), maps on a proper submonoid, non-Leibniz operators such as $\delta_p$, and the cohomological defects mentioned at the end of section CD.

**Exact open question.** For which sparse families $\mathcal F$ of coprime relations $a+b=c$ does approximate additivity on $\mathcal F$ with error $o(c\log c)$ still force $L=k\log$? A family for which it does not, with integral values and controlled size, is the input required in Pasten's criterion (Chapter 18).
