# Exact computations

Run from the repository root with Python 3 (standard library only):

~~~sh
python3 computations/check_gluing.py
~~~

Expected output:

~~~text
Verified 17 exact cyclotomic gluing indices.
~~~

The script constructs the actual residue matrix in integral monomial bases, computes its determinant using fraction-free Bareiss elimination, and compares it to Theorem C3c. The cases use primes 2, 3 and 5, with several layers and thicknesses; matrices of dimension greater than 60 are skipped. This is a finite independent check of the proof's formula, not a proof of the formula or of a major conjecture. Executed locally before the initial commit. No external dependencies, secrets, or network access are required.

## Arithmetic differential checks

Run `python3 computations/check_arithmetic_differentials.py`. An equivalent local Python calculation was executed on the full specified range: 6,856 ordered primitive triples with $3\le c\le150$, including 6,792 explicit two-coordinate congruence-kernel enumerations for modulus at most 32. The saturation factor was at most 7 in that range (attained at $(1,127,128)$). This is finite evidence for the elementary identities, not evidence that the desired asymptotic slope bound holds. Exact rational arithmetic also checked the two numerical Laurent-series bounds in ELL1, $99/3136$ and $1521/43904$, against $1/16$.

## Prime-dependent cyclotomic jets

Run `python3 computations/check_prime_jets.py` (Python 3.8 or later). Executed locally, with the following exact output:

```text
CJ1: 34419 coefficients and 1203 critical-order congruences.
CJ3–4: 3043 primitive triples and 13511 prime axes; exact cancellation in every case.
```

The first loop forms prime-power products using ordinary binomial coefficients, including three distinct integral multipliers, and checks all jets through at least order 64 for $1\le n\le160$, including every critical order. The second evaluates the actual additive lifts on each prime axis for all ordered positive primitive triples with $2\le c\le100$, checks the prescribed transverse residues, adjusts each lift, and constructs the CRT combination in exact rational arithmetic. These checks complement the general proofs in Chapter 20; they do not prove an asymptotic height estimate.

## Full mixed first-layer jet lattice

Run `python3 computations/check_mixed_jets.py` (Python 3.8+). Executed locally, with output:

```text
30 triples; 1090 nonconstant monomials; exact modular lattice and base-coset checks passed.
```

The range is $2\le c\le40$, $1\le a\le b$, $\gcd(a,b)=1$, and $R\le70$. The script constructs the actual pair-product generators and certifies integer lattice equality by inclusion and modular rank at every possible index prime. It also checks the explicit base affine coset. An initial direct HNF calculation timed out; the completed modular test replaces that method, not the general proof. No asymptotic conjecture is tested by this calculation.

## Exact odd Dirichlet character window certificate

Run `python3 computations/check_chi4_window.py` (standard library). Executed locally, with output:

```text
Exact certificate: mass < 23/20; chi_4 form > (2/25)||f||^2 for nonzero tests of support length <= 4/5.
```

This checks the explicit rational lower digamma symbol, constant bounds and Riemann-sum mass estimate in WC4. The classical formula and analytic norm argument are proved in Chapter 28. No floating-point estimates or zeros of L-functions are used. For the subsequent general finite-parameter matrix implementation and executed tests, see Chapter 33 and the general certified Artin window routines below.

## Higher-layer and coherent Witt defect checks

Run `python3 computations/check_higher_witt.py`. The exact computation checked 77 higher-layer index instances, 5,376 odd-prime carry valuations and congruences, and 3,303 balanced Archimedean inequalities. The ranges are given in the script. These use modular elimination and integer arithmetic; no inference to sharp abc is made.


## General certified Artin window routines

[certify_window.py](certify_window.py) implements the finite-matrix lower and polynomial-trial upper bounds of Chapters 28 and 33. Python 3 standard library only; run normally (not with assertions disabled). All arithmetic used for the certificate is rational. No zeros of L-functions are inputs.

The default example is the odd Dirichlet character modulo four at length 1. Executed commands from the repository root:

~~~sh
python3 computations/certify_window.py --upper
python3 computations/certify_window.py --data computations/chi5i.json --bits 120 --m 18 --cells 180 --Y 12 --target 1/100
python3 computations/certify_window.py --data computations/zeta_short.json --bits 100 --m 12 --cells 100 --Y 32 --target 1/100
~~~

All three printed CERTIFIED lower bound > 1/100. The first, using the default trial polynomial 1-x^2 in the scaled interval, printed the outward hundredth enclosure -11/10, 41/20 for its trial Rayleigh quotient. This gives a valid upper bound on the lowest eigenvalue, not a lower bound on it. The exact operator-error bounds printed by the three lower routines were respectively

~~~text
3049666411933873081690337/316912650057057350374175801344
23053802246685074418260299744503/41538374868278621028243970633760768
949177471389369754258839/1267650600228229401496703205376
~~~

### Input schema and limits

A JSON file supplies positive rational support length L (use rational strings), positive integer conductor, nonnegative integers d_plus, d_minus, trivial, and a traces array. Each trace entry is [p,j,re_lower,re_upper,im_lower,im_upper] for the actual trace on inertia invariants at prime p and power j, with rational endpoints (integer or rational string). Supply every p^j with j log p < L, including zero traces at ramified primes. These are **assumed certified input data**: the script checks cutoff coverage, but does not calculate the Galois groups or independently verify the conductor and traces. The chi5i and zeta_short files are elementary known examples. Optional trial is a list of [real,imag] rational coefficients of a polynomial in x=2t/L, starting at constant degree, whose value at both endpoints is zero and which is not identically zero.

The lower routine takes a plateau beta, a frequency cutoff Y, numbers of cells and polynomial degree parameter m, working interval precision bits, digamma terms and gamma-n (Euler constant enclosure length). A successful certificate proves the strict target bound over the full form domain. "No lower certificate" does not imply a negative direction. Increasing the cutoff, polynomial order and precision may be needed. The upper routine similarly accepts --upper-Y, --upper-cells and --order. These are finite-parameter implementations: Chapter 33 proves existence of suitable refinements for strict bounds, but no automatic optimized global dovetailing is supplied. Very long windows can be impractical because the elementary prime enumeration and exact rational matrices grow rapidly. This is not a proof of positivity for all windows.

## Twisted relative Habiro stages

Run `python3 computations/check_twisted_stages.py` with Python 3 (standard library). The executed local calculation used ordinary integer cyclotomic residue matrices, fraction-free determinants, Hensel lifting in the cubic ring and DVR elimination modulo powers of 5 or 7. Output:

```text
m,p,base index exponent,twisted cubic exponent: 5 5 1 3
m,p,base index exponent,twisted cubic exponent: 7 7 1 3
m,p,base index exponent,twisted cubic exponent: 25 5 6 18
m,p,base index exponent,twisted cubic exponent: 35 5 7 21
m,p,base index exponent,twisted cubic exponent: 35 7 5 15
Nonconstant overlap verified: alpha -> 2*alpha^2 modulo 5.
```

This checks TH2 in five actual stage/prime cases and the nonconstant overlap of TH5. The general proof is independent of the computation. No absolute trace or conjectural inequality is asserted.

## Hilbert-atlas parameters and worked genus-two constants

`python3 computations/moduli_hilbert_parameters.py` prints the exact log-tricanonical Hilbert parameters. The executed output (g,n,D,N,r,b_r,p(r)) is:

```text
0 3 6 6 16 74613 97
1 0 3 2 3 10 9
2 0 9 7 35 26978328 314
2 1 12 10 65 828931106355 779
3 0 15 12 103 6166523522157180 1543
```

Use `--genus` and `--omitted` for another stable marking type. The rank-equation specification is in UA1; this generator does not materialize the full Hilbert Grassmannian or the stable locus. The exact coarse arithmetic inequalities of UA2 were separately executed (`python3 computations/check_genus_two_constants.py`). The family estimate rests on the analytic proof, not sampling complex parameters.

## Physical-space spectral bound example

Run `python3 computations/check_shift_bound.py`. Exact executed output:

```text
Exact lower bound: 57361/433000 > 1/8 for chi_43 at L=3/2.
```

This certifies the elementary constant, log, exponential and square-root inequalities in SE4 with rational arithmetic, after an initial stricter coarse bound for log(22/7) failed and was corrected to 573/500. The analytic estimate is proved in SE1–4. No inference to unrestricted positivity is made.

## Low-degree atlas and first-stage ramified graph

Run `python3 computations/check_low_degree_atlas.py`. Executed output:

```text
s=0: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
s=1/16: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
s=-1/24: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
```

This constructs actual rational coefficient matrices and verifies kernel relations by substitution. It is not a computation of the universal stable locus. Run `python3 computations/check_ramified_gluing.py`. Executed output:

```text
150 exact Frobenius rank checks.
p=3, e=6: Tor dimension 4; nontrivial wild action on both parities verified.
p=5, e=20: Tor dimension 16; nontrivial wild action on both parities verified.
p=7, e=42: Tor dimension 36; nontrivial wild action on both parities verified.
p=11, e=110: Tor dimension 100; nontrivial wild action on both parities verified.
```

The latter checks the explicit finite residue matrix and cyclotomic wild action; the general Tor formula is proved in Chapter 41. Both scripts use only Python standard-library exact arithmetic. The imported parallel-branch scripts and original execution reports are indexed in the [parallel archive](../checkpoints/F0-5c-parallel-research.md); the complete imported suite has not been independently rerun.

## All-order mirror stencils

Run `python3 computations/check_mirror_stencils.py`. Exact executed output:

```text
20200 exact Stirling denominator checks.
23 exact normalized mirror-stencil congruences, including orders above p.
```

The first loop verifies the block-count identity and denominator bound through n=100 at four primes. The second computes actual mirror coefficients and products modulo the required prime powers through degree 11, then compares the normalized quotient with its Hasse derivative. This does not certify analytic continuation or an adelic capacity gain. The general proof is in Chapter 42.

## Divided outer mirror stencils

`python3 computations/check_outer_stencils.py` was executed: `8970 exact divided-shift checks, including orders divisible by p.` This verifies the divided-shift formula on polynomial test functions; the residue-character and continuation proofs are in Chapter 45. It does not check the global inequality. The new imported `check_dense_mixing.py` accompanies A6; its original execution is recorded there and has not been independently rerun.

## Cluster and higher q-Witt tests

`python3 computations/check_cluster_transfer.py` was executed: `215266 exact proper-cluster partition inequalities.` `python3 computations/check_higher_qwitt_graph.py` was executed for five primes and fifteen Eisenstein degrees, with 75 exact second-graph matrix rank checks and the five identities recovering a nonzero nilpotent class at e=p. Both use exact arithmetic. Neither tests a global positivity conjecture.

## Symbolic hyperelliptic chart and twist average

`python3 computations/check_symbolic_atlas.py` (requires SymPy) was actually executed in the rational polynomial ring in five variables. Output:

```text
degree 2: 36 monomials, 17 unit-pivot sections, 19 symbolic kernel relations verified
degree 3: 120 monomials, 26 unit-pivot sections, 94 symbolic kernel relations verified
```

This verifies relative multiplication identities rather than sampled ranks. `python3 computations/check_twist_average.py` uses standard-library rational arithmetic and printed `Exact averaged window lower bound > 5: 3569075616017/687205253120`. It certifies the average form at length 15 for characters modulo 65537, not any individual form. The analytic proofs are in Chapters 48–49.

## CM benchmark and Li coefficients

`python3 computations/check_cm_li.py` (requires mpmath; executed with mpmath 1.3.0, Python 3.13, about 25 seconds) checks Chapter 50 numerically at 30 digits. It ends with `All checks passed.` The three evaluations of the first Li coefficient agree to `7.37e-11` on 15 discriminants; the single-point second coefficient changes sign at `y = 7.57744`. This is floating-point evidence, not a certificate.
