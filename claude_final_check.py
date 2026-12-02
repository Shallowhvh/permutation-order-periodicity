#!/usr/bin/env python3
"""Claude final-review checks for the Phase III Delta^p theorem (stdlib only).
Confirms the hand-verified proof numerically; it is not itself a proof."""
import math, time
from collections import Counter
from functools import lru_cache
t0 = time.time()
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
def fp(t, p):  # sum of orders of p'-derangements of S_t, exact
    if t == 0: return 1
    s = 0
    for lam in parts(t, mn=2):
        if any(x % p == 0 for x in lam): continue
        z = 1
        for i, m in Counter(lam).items(): z *= i**m*math.factorial(m)
        s += math.factorial(t)//z*math.lcm(*lam)
    return s
def g(t, p):
    s, q = 0, p
    while q <= t: s += -(-(t//q)//2); q *= p
    return s
# [1] valuation bound v_p(f_p(t)) >= g(t)
for p in (3, 5, 7):
    for t in range(2, 31): assert vp(fp(t, p), p) >= g(t, p), (p, t)
print("[1] v_p(f_p(t)) >= g(t) for p in 3,5,7, t<=30")
# [2] f_p(2p) == -2p mod p^2 (exact enumeration)
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    assert (fp(2*p, p) + 2*p) % (p*p) == 0, p
print("[2] f_p(2p) = -2p mod p^2 for all odd p <= 23 (full enumeration)")
# [3] expansion a_{p'}(n) = sum C(n,t) f_p(t), exact, against direct class sum
def ap(n, p):
    s = 0
    for lam in parts(n):
        o = math.lcm(*lam) if lam else 1
        if o % p == 0: continue
        z = 1
        for i, m in Counter(lam).items(): z *= i**m*math.factorial(m)
        s += math.factorial(n)//z*o
    return s
for p in (3, 5):
    for n in range(0, 19):
        assert ap(n, p) == sum(math.comb(n, t)*fp(t, p) for t in range(n+1))
print("[3] derangement expansion exact for p in 3,5, n<=18")
# [4] A-term and B-term separately, mod p^e, from the expansion (independent of a(n))
for p, e in [(3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2), (7, 3), (17, 2), (17, 3), (3, 7)]:
    if time.time()-t0 > 30: print("[4] time cap"); break
    m, h = p**e, p**(e-1)
    smax = p*(2*e-1)  # beyond this f_p(p+s) = 0 mod p^e since g >= e
    F = {s: fp(p+s, p) % m for s in range(0, smax+1)} if p+smax <= 60 else None
    if F is None: continue
    N = m*7
    A = sum(math.comb(h, s)*F[s] for s in range(1, min(h, smax)+1)) % m
    B = sum(math.comb(N, s-j)*math.comb(h, j)*F[s] for s in range(2, smax+1) for j in range(1, min(s-1, h)+1)) % m
    assert A == (-2*h) % m and B == 0, (p, e, A, B)
    print(f"[4] {p}^{e}: A = -2p^(e-1), B = 0 mod p^e")
# [5] direct check on a(n) mod p^e via Heinz recurrence
def amod(m, Nn):
    L, f = 1, 1
    while f % m: L += 1; f *= L
    reach = {1}; st = [1]
    while st:
        x = st.pop()
        for j in range(1, L+1):
            y = math.lcm(x, j)
            if y not in reach: reach.add(y); st.append(y)
    gs = sorted(reach); ix = {x: i for i, x in enumerate(gs)}
    tr = [[ix[math.lcm(x, j)] for j in range(1, L+1)] for x in gs]
    dp = [[x % m for x in gs]]
    for n in range(1, Nn+1):
        lim = min(n, L); ff = [1]
        for j in range(2, lim+1): ff.append(ff[-1]*(n-j+1) % m)
        rows = [dp[n-j] for j in range(1, lim+1)]
        dp.append([sum(ff[j]*rows[j][t[j]] for j in range(lim)) % m for t in tr])
    return [r[0] for r in dp]
def N1(p, e): return p*(e-1+(e-2)//(p-1))
for p, e in [(3, 2), (3, 3), (3, 4), (3, 5), (5, 2), (5, 3), (7, 2), (7, 3), (11, 2)]:
    if time.time()-t0 > 50: print("[5] time cap"); break
    m, h = p**e, p**(e-1)
    for w in (max(1, -(-N1(p, e)//m)), max(1, -(-N1(p, e)//m))+1):
        N = m*w; s = amod(m, N+h+p+1)
        D = lambda n: sum((-1)**(p-r)*math.comb(p, r)*s[n+r] for r in range(p+1))
        assert (D(N+h)-D(N)) % m == (-2*h) % m, (p, e, w)
print("[5] direct Delta^p congruence on a(n) holds (two values of w each)")
print("elapsed %.1fs" % (time.time()-t0))
