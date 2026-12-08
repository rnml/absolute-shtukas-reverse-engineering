"""CM benchmark: Kronecker limit formula, first two Li coefficients, single-class obstruction.

Requires mpmath (tested with mpmath 1.3.0, Python 3.11). Numerical test, not a proof.
Run:  python3 computations/check_cm_li.py
"""
from math import gcd
import mpmath as mp
mp.mp.dps = 30

def xi(u):                       # pi^(-u/2) Gamma(u/2) zeta(u)
    return mp.pi**(-u/2)*mp.gamma(u/2)*mp.zeta(u)

def estar(x, y, s):
    """Completed Eisenstein series E*(tau,s) = pi^(-s) Gamma(s) (1/2) sum' y^s/|m tau+n|^(2s)."""
    t = xi(2*s)*y**s + xi(2*s-1)*y**(1-s)
    n = 1
    while True:
        k = mp.besselk(s-mp.mpf(1)/2, 2*mp.pi*n*y)
        div = sum(mp.mpf(d)**(1-2*s) for d in range(1, n+1) if n % d == 0)
        t += 4*mp.sqrt(y)*n**(s-mp.mpf(1)/2)*div*k*mp.cos(2*mp.pi*n*x)
        if abs(k) < mp.mpf(10)**(-26): return t
        n += 1

def li12(points):
    """lambda_1, lambda_2 of F(s) = s(s-1) * sum E*(tau,s), by central differences avoiding s=1."""
    F = lambda s: s*(s-1)*sum(estar(x, y, s) for x, y in points)
    h = mp.mpf(1)/64
    f = {k: F(1+k*h) for k in (-3, -2, -1, 1, 2, 3)}
    # F is entire and F(1) = (number of points)/2 exactly (residue of E* is 1/2).
    f0 = mp.mpf(len(points))/2
    d1 = (45*(f[1]-f[-1]) - 9*(f[2]-f[-2]) + (f[3]-f[-3]))/(60*h)
    d2 = (270*(f[1]+f[-1]) - 27*(f[2]+f[-2]) + 2*(f[3]+f[-3]) - 490*f0)/(180*h*h)
    l1 = d1/f0
    return l1, 2*l1 + d2/f0 - l1**2

def forms(D):
    """Reduced primitive positive forms (a,b,c) with b^2-4ac = -D."""
    out = []
    b = D % 2
    while 3*b*b <= D:
        q = (b*b + D)//4
        a = max(b, 1)
        while a*a <= q:
            if q % a == 0:
                c = q//a
                if gcd(gcd(a, b), c) == 1:
                    out.append((a, b, c))
                    if 0 < b < a < c: out.append((a, -b, c))
            a += 1
        b += 2
    return out

def kron(a, n):
    if n == 0: return 1 if abs(a) == 1 else 0
    r = 1
    if n < 0:
        n = -n
        if a < 0: r = -r
    v = 0
    while n % 2 == 0: n //= 2; v += 1
    if v:
        if a % 2 == 0: return 0
        if v % 2 and a % 8 in (3, 5): r = -r
    a %= n                       # Jacobi symbol from here, n odd positive
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: r = -r
        a %= n
    return r if n == 1 else 0

def lam1_chi(D):
    """lambda_1 of the odd character mod D, from digamma and Stieltjes values (independent route)."""
    X = [kron(-D, a) for a in range(1, D)]
    L1 = -sum(c*mp.digamma(mp.mpf(a)/D) for a, c in zip(range(1, D), X) if c)/D
    dL = -mp.log(D)*L1 - sum(c*mp.stieltjes(1, mp.mpf(a)/D) for a, c in zip(range(1, D), X) if c)/D
    return mp.log(D/mp.pi)/2 + mp.digamma(1)/2 + dL/L1

if __name__ == '__main__':
    g = mp.euler
    lz1 = 1 + g/2 - mp.log(4*mp.pi)/2
    worst = 0
    print('CM1: lambda_1(zeta_K) = 1 + gamma - log(4 pi) + 2 H(D)')
    for D in (3, 4, 7, 8, 11, 15, 19, 20, 23, 43, 47, 67, 163, 167, 239):
        F = forms(D)
        pts = [(mp.mpf(-b)/(2*a), mp.sqrt(D)/(2*a)) for a, b, c in F]
        H = -sum(mp.log(mp.sqrt(y)) + 2*mp.log(abs(mp.exp(2j*mp.pi*mp.mpc(x, y)/24)
                 * mp.qp(mp.exp(2j*mp.pi*mp.mpc(x, y))))) for x, y in pts)/len(pts)
        a = 1 + g - mp.log(4*mp.pi) + 2*H            # Kronecker limit side
        b = lz1 + lam1_chi(D)                        # zeta times L(s,chi) side
        c, l2 = li12(pts)                            # direct differentiation of the Eisenstein sum
        worst = max(worst, abs(a-b), abs(a-c))
        print(f'  D={D:4d} h={len(F):2d}  lam1={mp.nstr(a, 12)}  lam2(zeta_K)={mp.nstr(l2, 8)}')
        assert l2 > 0
    print('  largest disagreement between the three routes:', mp.nstr(worst, 3))
    assert worst < mp.mpf(10)**(-9)

    print('CM3: one point tau = i y')
    for y in (1, 3, 5, 7, 7.5, 7.6, 8, 12, 40):
        y = mp.mpf(y)
        l1, l2 = li12([(mp.mpf(0), y)])
        p1 = mp.pi*y/3 - mp.log(y) + 1 + g - mp.log(4*mp.pi)
        asym = -(mp.pi*y/3)**2 + 4*mp.pi*y*mp.log(y)/3
        print(f'  y={mp.nstr(y, 4):>5}  lam1={mp.nstr(l1, 8):>10} (constant-term formula {mp.nstr(p1, 8)})'
              f'  lam2={mp.nstr(l2, 8):>11}  (lam2-asym)/y={mp.nstr((l2-asym)/y, 5)}')
    assert li12([(mp.mpf(0), mp.mpf(8))])[1] < 0 < li12([(mp.mpf(0), mp.mpf(7))])[1]
    lo, hi = mp.mpf(7), mp.mpf(8)
    for _ in range(20):
        mid = (lo+hi)/2
        if li12([(mp.mpf(0), mid)])[1] > 0: lo = mid
        else: hi = mid
    print('  lam2(delta_iy) changes sign at y =', mp.nstr(lo, 6))
    print('CM4: principal class alone against the full class sum')
    for D in (239, 311, 479):
        F = forms(D)
        pts = [(mp.mpf(-b)/(2*a), mp.sqrt(D)/(2*a)) for a, b, c in F]
        princ = [p for p, f in zip(pts, F) if f[0] == 1]
        l2p = li12(princ)[1]; l2f = li12(pts)[1]
        print(f'  D={D} h={len(F)}  y_principal={mp.nstr(princ[0][1], 5)}  lam2(principal)={mp.nstr(l2p, 6)}'
              f'  lam2(all classes)={mp.nstr(l2f, 6)}')
        assert l2p < 0 < l2f
    print('All checks passed.')
