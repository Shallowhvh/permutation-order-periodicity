#!/usr/bin/env python3
"""Claude Phase II review checks for OEIS A060014 (pure Python, stdlib only).
Each block is labelled with the claim it tests. Numerics CONFIRM proofs; they are not proofs."""
import math, time, sys
from functools import lru_cache
from collections import Counter
t0 = time.time()

@lru_cache(None)
def b(n, g):
    return g if n == 0 else sum(math.perm(n-1, j-1)*b(n-j, math.lcm(g, j)) for j in range(1, n+1))
def vp(x, p):
    if x == 0: return 99
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def parts(n, mx=None, mn=1):
    mx = n if mx is None else mx
    if n == 0: yield (); return
    for i in range(min(n, mx), mn-1, -1):
        for r in parts(n-i, i, mn): yield (i,)+r

# [A] Theorem 4.1: v_p(b(n,g)) >= v_p(g) + floor(n/p) - floor(n/p^2) when p | g
for p in (2, 3, 5, 7):
    for g in (p, 2*p, p*p, 6*p):
        for n in range(0, 31):
            assert vp(b(n, g), p) >= vp(g, p) + n//p - n//(p*p), (p, g, n)
print("[A] Thm 4.1 holds for p<=7, n<=30, sample g")
# [A'] hypothesis p | g is necessary: g=1 gives a(n) odd, so no 2-adic growth
assert all(b(n, 1) % 2 == 1 for n in range(31))
bad = [(n, vp(b(n, 2), 3)) for n in range(3, 31) if vp(b(n, 2), 3) < n//3 - n//9]
print("[A'] p|g necessary: a(n) always odd; v_3(b(n,2)) below the bound at n =", [x[0] for x in bad][:6])

# [B] Theorem 3.2: v_2(b(n,d)) = floor((n+2)/4)+1 for v_2(d)=1, and b(n,d)==b(n,2) mod 2^{q+2}
for d in (2, 6, 10, 30):
    for n in range(0, 41):
        q = (n+2)//4
        assert vp(b(n, d), 2) == q+1, (d, n)
        assert (b(n, d) - b(n, 2)) % 2**(q+2) == 0
print("[B] Thm 3.2 exact valuation holds for n<=40, d in {2,6,10,30}")

# [C] Lemma 3.1: T(2^e) odd
for e in range(1, 6):
    N = 2**e; T = 0
    for lam in parts(N):
        c = Counter(lam); z = 1
        for i, m in c.items(): z *= i**m*math.factorial(m)
        o = math.lcm(*lam)
        if vp(o, 2) == 1: T += math.factorial(N)//z
    assert T % 2 == 1, e
print("[C] T(2^e) odd for e<=5")

def amod(m, N):
    L, f = 1, 1
    while f % m: L += 1; f *= L
    reach = {1}; st = [1]
    while st:
        g = st.pop()
        for j in range(1, L+1):
            h = math.lcm(g, j)
            if h not in reach: reach.add(h); st.append(h)
    gs = sorted(reach); ix = {g: i for i, g in enumerate(gs)}
    tr = [[ix[math.lcm(g, j)] for j in range(1, L+1)] for g in gs]
    dp = [[g % m for g in gs]]
    for n in range(1, N+1):
        lim = min(n, L); ff = [1]
        for j in range(2, lim+1): ff.append(ff[-1]*(n-j+1) % m)
        rows = [dp[n-j] for j in range(1, lim+1)]
        dp.append([sum(ff[j]*rows[j][t[j]] for j in range(lim)) % m for t in tr])
    return [r[0] for r in dp]

# [D] Theorem 2.2 residues: a(M+1) = -1, a(M+2^{e-1}+1) = 2^{e-1}-1 mod 2^e
for e in range(2, 9):
    m = 2**e; M = ((4*e-6)//m + 1)*m
    s = amod(m, M + m//2 + 2)
    assert s[M+1] == m-1 and s[M+m//2+1] == m//2-1, e
print("[D] Thm 2.2 residues confirmed for e<=8")

# [E] NEW: odd p reduction. S_0(p) (e>=3) and S_1(p) (e=2):
#   a(N'+1)-a(N+1) == p^{e-1} * S (mod p^e), N=p^e w, N'=N+p^{e-1}, N beyond preperiod.
def S(p, tmax):
    s = 0
    for t in range(2, tmax+1):
        for lam in parts(t, mn=2):
            if any(x % p == 0 for x in lam): continue
            c = Counter(lam); den = 1; unit = 1
            for i, m in c.items(): den *= math.factorial(m); unit *= i**m
            num = math.factorial(t-2)
            assert num % den == 0
            Q = (num//den) % p * (math.lcm(*lam) % p) * pow(unit, -1, p)
            s += (-1)**t * Q
    return s % p
def N1(p, e): return 0 if e == 1 else p*(e-1+(e-2)//(p-1))
for p, e in [(3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)]:
    m = p**e; N = (N1(p, e)//m + 1)*m; Np = N + p**(e-1)
    s = amod(m, Np+2)
    D = (s[Np+1]-s[N+1]) % m
    assert D % p**(e-1) == 0
    pred = S(p, p+1) if e == 2 else S(p, 2*p+2)
    assert (D//p**(e-1)) % p == pred, (p, e, D, pred)
print("[E] reduction formula matches direct computation for 3^2,3^3,3^4,5^2,5^3,7^2")
res = []
for p in [3, 5, 7, 11, 13, 17, 19, 23]:
    if time.time()-t0 > 35: break
    res.append((p, S(p, p+1), S(p, 2*p+2)))
print("[E] (p, S_1(p) [e=2], S_0(p) [e>=3]) =", res)

# [F] Exact preperiods for a few new odd prime powers (rigorous given Thm 4.1 / Cor 4.2)
for p, e in [(7, 3), (5, 4)]:
    if time.time()-t0 > 45: print("[F] time cap reached"); break
    m = p**e; n0 = N1(p, e); s = amod(m, n0+2*m+2)
    assert all(s[n+m] == s[n] for n in range(n0, n0+m+1))
    Pm = min(P for P in range(1, m+1) if m % P == 0 and all(s[n+P] == s[n] for n in range(n0, n0+m)))
    Nm = next((n+1 for n in range(n0-1, -1, -1) if s[n+Pm] != s[n]), 0)
    print(f"[F] {p}^{e}: N_min={Nm} N1={n0} P_min={Pm}")
print("elapsed %.1fs" % (time.time()-t0))

# [G] NEW Theorem (Claude): with N = p^e w (w large), N' = N + p^{e-1} u, 1<=u<=p-1:
#   (a(N'+1) - a(N+1)) / p^{e-1} == u * (S_1(p) - (u-1))  (mod p)   if e = 2
#   (a(N'+1) - a(N+1)) / p^{e-1} == u * (S_1(p) + 1)      (mod p)   if e >= 3
t1 = time.time()
for p, e in [(3, 2), (5, 2), (7, 2), (11, 2), (3, 3), (5, 3), (7, 3), (3, 4)]:
    m = p**e; N = (N1(p, e)//m + 1)*m
    s = amod(m, N + (p-1)*p**(e-1) + 2)
    S1 = S(p, p+1)
    for u in range(1, p):
        Np = N + u*p**(e-1)
        D = (s[Np+1] - s[N+1]) % m
        pred = (u*(S1 - (u-1))) % p if e == 2 else (u*(S1+1)) % p
        assert D % p**(e-1) == 0 and (D//p**(e-1)) % p == pred, (p, e, u, D, pred)
print("[G] predicted residues confirmed for 3^2,5^2,7^2,11^2,3^3,5^3,7^3,3^4 (all u) in %.1fs" % (time.time()-t1))

# [H] P_min(3^7) = 3^7: a mismatch under shift 3^6 at some n >= N1(3^7) = 24
if time.time()-t0 < 40:
    m = 3**7; n0 = N1(3, 7); s = amod(m, n0 + 729 + 60)
    bad = next(n for n in range(n0, n0+60) if s[n+729] != s[n])
    print(f"[H] 3^7: a(n+3^6) != a(n) mod 3^7 at n={bad} >= N1={n0}, so P_min(3^7)=3^7")
print("total elapsed %.1fs" % (time.time()-t0))
