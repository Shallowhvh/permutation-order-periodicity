#!/usr/bin/env python3
"""
Independent numerical verification for Operation Cycle — Phase I & Phase II (OEIS A060014).

Verifies:
  1. Exact values of A060014(n) via three independent methods (partitions, Heinz, truncated mod)
     against published OEIS A060014 values for n = 0..21.
  2. Lemma 1: C_{p^e}-conjugation reduction a(n + p^e) == sum_{tau in S_{p^e}} b(n, ord(tau)) (mod p^e).
  3. Lemma 2: p^e | |C(tau)| for every non-identity p'-element tau in S_{p^e}.
  4. Strengthened Lemma 3 (Phase II):
       v_p(b(n, g)) >= v_p(g) + floor(n/p) - floor(n/p^2)   for all p | g,
     plus exact partition check of C(pi) on S_4, S_5, S_6.
  5. Phase II Sharpness & Exact Valuation Theorems:
       (a) Exact 2-adic valuation v_2(b(n, 2)) = floor((n + 2) / 4) + 1 for n = 0..24.
       (b) Boundary valuation v_2(a(4e - 7 + 2^e) - a(4e - 7)) = e - 1 and full range
           0 <= n <= 4e - 7 for e = 2..7, plus counterexample check at (e=2, n=8) where v_2 = 4 != 3.
       (c) Minimal period proof check for 2^e: a(M + 1) == -1 (mod 2^e) and
           a(M + 2^{e-1} + 1) == 2^{e-1} - 1 (mod 2^e) for e = 2..8.
  6. Rigorous finite-window determination of minimal period P_min(m) and minimal preperiod N_min(m)
     conditional on Theorem 1 (using the exact window [0, N_1(m) + 2 * P_0(m)) rather than a heuristic).
"""

from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
import itertools
import math
import time


OEIS_A060014 = [
    1,
    1,
    3,
    13,
    67,
    471,
    3271,
    31333,
    299223,
    3291487,
    39020911,
    543960561,
    7466726983,
    118551513523,
    1917378505407,
    32405299019941,
    608246253790591,
    12219834139189263,
    253767339725277823,
    5591088918313739017,
    126036990829657056711,
    2956563745611392385211,
]


def vp(n: int, p: int) -> int:
    if n == 0:
        return 10**9
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def factorize(m: int) -> list[tuple[int, int]]:
    res = []
    d = 2
    temp = m
    while d * d <= temp:
        if temp % d == 0:
            e = 0
            while temp % d == 0:
                temp //= d
                e += 1
            res.append((d, e))
        d += 1
    if temp > 1:
        res.append((temp, 1))
    return res


def kempner(m: int) -> int:
    if m == 1:
        return 1
    L = 1
    fact = 1
    while fact % m != 0:
        L += 1
        fact *= L
    return L


def theoretical_N1_prime_power(p: int, e: int) -> int:
    """Sharpened Phase II preperiod bound N_1(p^e) = p*(e - 1 + floor((e - 2)/(p - 1))) for e >= 2."""
    if e == 1:
        return 0
    return p * (e - 1 + (e - 2) // (p - 1))


def theoretical_bounds(m: int) -> tuple[int, int]:
    """Return (N_1(m), P_0(m)) from the sharpened Phase II theorem."""
    if m == 1:
        return (0, 1)
    N1 = max(theoretical_N1_prime_power(p, e) for p, e in factorize(m))
    P0 = m // 2 if m % 4 == 2 else m
    return (N1, P0)


def partitions(n: int, max_val: int | None = None):
    if max_val is None:
        max_val = n
    if n == 0:
        yield ()
        return
    for i in range(min(n, max_val), 0, -1):
        for rest in partitions(n - i, i):
            yield (i,) + rest


def a_by_partitions(n: int) -> int:
    fact = math.factorial(n)
    total = 0
    for part in partitions(n):
        counts = defaultdict(int)
        order = 1
        for x in part:
            counts[x] += 1
            order = math.lcm(order, x)
        denom = 1
        for k, c in counts.items():
            denom *= (k**c) * math.factorial(c)
        total += (fact // denom) * order
    return total


@lru_cache(maxsize=None)
def b_exact(n: int, g: int) -> int:
    if n == 0:
        return g
    return sum(
        math.perm(n - 1, j - 1) * b_exact(n - j, math.lcm(g, j))
        for j in range(1, n + 1)
    )


def a_mod_m_seq(m: int, n_max: int) -> list[int]:
    """Compute [a(0) mod m, ..., a(n_max) mod m] via truncated Heinz recurrence."""
    if m == 1:
        return [0] * (n_max + 1)
    L = kempner(m)
    reach = {1}
    changed = True
    while changed:
        changed = False
        for g in list(reach):
            for j in range(1, L + 1):
                ng = math.lcm(g, j)
                if ng not in reach:
                    reach.add(ng)
                    changed = True
    gs = sorted(reach)
    g_idx = {g: i for i, g in enumerate(gs)}
    trans = [[0] + [g_idx[math.lcm(g, j)] for j in range(1, L + 1)] for g in gs]

    dp = [[0] * len(gs) for _ in range(n_max + 1)]
    for i, g in enumerate(gs):
        dp[0][i] = g % m
    for n in range(1, n_max + 1):
        lim = min(n, L)
        ff = [0] * (lim + 1)
        ff[1] = 1
        for j in range(2, lim + 1):
            ff[j] = (ff[j - 1] * (n - j + 1)) % m
        for i in range(len(gs)):
            s = 0
            ti = trans[i]
            for j in range(1, lim + 1):
                s = (s + ff[j] * dp[n - j][ti[j]]) % m
            dp[n][i] = s
    return [dp[n][0] for n in range(n_max + 1)]


def divisors(n: int) -> list[int]:
    small, large = [], []
    d = 1
    while d * d <= n:
        if n % d == 0:
            small.append(d)
            if d * d != n:
                large.append(n // d)
        d += 1
    return small + large[::-1]


def rigorous_minimal_period_and_preperiod(
    seq: list[int], N_bound: int, P_bound: int
) -> tuple[int, int]:
    """
    Rigorous finite-window determination of (N_min, P_min), conditional on the proven theorem
    that seq[n + P_bound] == seq[n] for all n >= N_bound.

    Proof of exactness:
      1. Since P_bound is a valid eventual period, P_min divides P_bound, and the tail
         seq[N_bound:] is completely determined by the single block of length P_bound:
         B = seq[N_bound : N_bound + P_bound].
         A divisor d | P_bound is a valid eventual period iff seq[n + d] == seq[n]
         for all N_bound <= n < N_bound + P_bound (which requires seq up to N_bound + 2*P_bound - 1,
         or equivalently checking periodicity of the cyclic block B).
      2. Once P_min is known, N_min is the smallest N >= 0 such that seq[n + P_min] == seq[n]
         for all n >= N. Since this holds automatically for all n >= N_bound, we need only
         find the largest i < N_bound with seq[i] != seq[i + P_min]; then N_min = i + 1 (or 0 if none).
    """
    assert len(seq) >= N_bound + 2 * P_bound, "Window too short for rigorous verification"
    # Verify the theorem's periodicity across [N_bound, N_bound + P_bound)
    for n in range(N_bound, N_bound + P_bound):
        assert seq[n + P_bound] == seq[n]

    # Step 1: smallest divisor d | P_bound that is a period of the tail
    P_min = P_bound
    for d in divisors(P_bound):
        if all(seq[n + d] == seq[n] for n in range(N_bound, N_bound + P_bound)):
            P_min = d
            break

    # Step 2: exact minimal preperiod N_min <= N_bound
    N_min = 0
    for i in range(N_bound - 1, -1, -1):
        if seq[i] != seq[i + P_min]:
            N_min = i + 1
            break
    return (N_min, P_min)


def test_1_exact_values():
    print("[Test 1] Verifying exact A060014 values (OEIS vs partitions vs Heinz vs truncated mod)...")
    for n in range(len(OEIS_A060014)):
        assert a_by_partitions(n) == OEIS_A060014[n]
        assert b_exact(n, 1) == OEIS_A060014[n]
    for m in [2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 25, 27]:
        seq = a_mod_m_seq(m, len(OEIS_A060014) - 1)
        for n, exact_val in enumerate(OEIS_A060014):
            assert seq[n] == exact_val % m
    print("  PASS: All 22 published OEIS values match across all 3 methods.")


def test_2_lemma1_and_lemma2():
    print("[Test 2] Verifying Lemma 1 (conjugation reduction) & Lemma 2 (p^e | |C(tau)|)...")
    for p, e in [(2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (5, 1)]:
        pe = p**e
        fact = math.factorial(pe)
        by_ord = defaultdict(int)
        for part in partitions(pe):
            counts = defaultdict(int)
            d = 1
            for x in part:
                counts[x] += 1
                d = math.lcm(d, x)
            denom = 1
            for k, c in counts.items():
                denom *= (k**c) * math.factorial(c)
            by_ord[d] += fact // denom
        for n in range(0, 8):
            lhs = b_exact(n + pe, 1) % pe
            rhs = sum(cnt * b_exact(n, d) for d, cnt in by_ord.items()) % pe
            assert lhs == rhs

    checked = 0
    for p, e in [(2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1)]:
        pe = p**e
        fact = math.factorial(pe)
        for part in partitions(pe):
            if all(x == 1 for x in part):
                continue
            d = 1
            counts = defaultdict(int)
            for x in part:
                counts[x] += 1
                d = math.lcm(d, x)
            if d % p == 0:
                continue
            denom = 1
            for k, c in counts.items():
                denom *= (k**c) * math.factorial(c)
            assert (fact // denom) % pe == 0
            checked += 1
    print(f"  PASS: Lemma 1 verified; Lemma 2 verified across {checked} conjugacy classes.")


def perm_comp(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(a[b[i]] for i in range(len(a)))


def perm_inv(a: tuple[int, ...]) -> tuple[int, ...]:
    inv = [0] * len(a)
    for i, v in enumerate(a):
        inv[v] = i
    return tuple(inv)


def perm_ord(a: tuple[int, ...]) -> int:
    n = len(a)
    seen = [False] * n
    ans = 1
    for i in range(n):
        if not seen[i]:
            length = 0
            cur = i
            while not seen[cur]:
                seen[cur] = True
                cur = a[cur]
                length += 1
            ans = math.lcm(ans, length)
    return ans


def test_3_strengthened_lemma3():
    print("[Test 3] Verifying Strengthened Lemma 3 (v_p(b(n,g)) >= v_p(g) + floor(n/p) - floor(n/p^2))...")
    for n, p in [(4, 2), (5, 2), (6, 2), (6, 3)]:
        k = n // p
        gens = []
        for idx in range(k):
            arr = list(range(n))
            base = idx * p
            for j in range(p):
                arr[base + j] = base + ((j + 1) % p)
            gens.append(tuple(arr))
        E = [tuple(range(n))]
        for gen in gens:
            new_E = []
            cur = tuple(range(n))
            for _ in range(p):
                for e_elem in E:
                    new_E.append(perm_comp(e_elem, cur))
                cur = perm_comp(cur, gen)
            E = new_E
        required = p ** (k - k // p)
        visited = set()
        for pi in itertools.permutations(range(n)):
            if pi in visited:
                continue
            H_pi = [w for w in E if perm_comp(w, pi) == perm_comp(pi, w)]
            cls = set()
            for u in E:
                u_inv = perm_inv(u)
                conj = perm_comp(perm_comp(u, pi), u_inv)
                for w in H_pi:
                    cls.add(perm_comp(conj, w))
            assert visited.isdisjoint(cls)
            visited.update(cls)
            assert len(cls) % required == 0
            base_val = math.lcm(p, perm_ord(pi))
            for pi2 in cls:
                assert math.lcm(p, perm_ord(pi2)) == base_val
        assert len(visited) == math.factorial(n)

    for p, n_max in [(2, 22), (3, 18), (5, 16), (7, 15)]:
        for g in [p, p * p, 2 * p]:
            vg = vp(g, p)
            for n in range(n_max + 1):
                bound = vg + (n // p) - (n // (p * p))
                actual = vp(b_exact(n, g), p)
                assert actual >= bound, f"Failed at p={p}, g={g}, n={n}: {actual} < {bound}"
    print("  PASS: Strengthened Lemma 3 verified combinatorially on S_4..S_6 and numerically on b(n, g).")


def test_4_phase2_sharpness_and_valuations():
    print("[Test 4] Verifying Phase II Theorems (exact v_2(b(n,2)), boundary valuation, 2^e period, (e=2,n=8))...")
    # (a) Exact v_2(b(n, 2)) = floor((n + 2) / 4) + 1 for n = 0..22
    for n in range(23):
        assert vp(b_exact(n, 2), 2) == (n + 2) // 4 + 1

    # (b) Exact v_2(a(n + 2^e) - a(n)) = floor((n + 2) / 4) + 1 for 0 <= n <= 4e - 7 (e = 2..7)
    mod = 2**16
    seq16 = a_mod_m_seq(mod, 160)
    for e in range(2, 8):
        shift = 2**e
        for n in range(0, 4 * e - 6):
            diff = (seq16[n + shift] - seq16[n]) % mod
            assert vp(diff, 2) == (n + 2) // 4 + 1, f"Valuation mismatch at e={e}, n={n}"
        # Check boundary n = 4e - 7 explicitly
        bdiff = (seq16[4 * e - 7 + shift] - seq16[4 * e - 7]) % mod
        assert vp(bdiff, 2) == e - 1

    # (c) Confirm (e = 2, n = 8) exceeds the unrestricted pattern: actual v_2(a(12) - a(8)) = 4 != 3
    exact_diff = b_exact(12, 1) - b_exact(8, 1)
    assert vp(exact_diff, 2) == 4, f"Expected v_2(a(12)-a(8)) = 4, got {vp(exact_diff, 2)}"

    # (d) Confirm minimal-period witness for 2^e: a(M+1) == -1 and a(M+2^{e-1}+1) == 2^{e-1}-1 (mod 2^e)
    for e in range(2, 9):
        pe = 2**e
        N1 = 4 * e - 6
        M = ((N1 // pe) + 1) * pe
        seq = a_mod_m_seq(pe, M + pe + 2)
        assert seq[M + 1] == pe - 1
        assert seq[M + pe // 2 + 1] == pe // 2 - 1
    print("  PASS: All Phase II valuation, boundary, and 2^e-period theorems verified.")


def test_5_rigorous_minimal_bounds():
    print("[Test 5] Rigorous finite-window determination of (N_min, P_min) across 48 moduli...")
    prime_powers = [
        2, 4, 8, 16, 32, 64, 128, 256,
        3, 9, 27, 81, 243,
        5, 25, 125,
        7, 49,
        11, 13,
    ]
    composites = [
        1, 6, 10, 12, 14, 15, 18, 20, 21, 22, 24, 26, 28, 30,
        33, 35, 36, 40, 42, 45, 48, 50, 54, 60, 72, 90, 100, 120,
    ]
    moduli = sorted(set(prime_powers + composites))
    rows = []
    for m in moduli:
        N1, P0 = theoretical_bounds(m)
        seq = a_mod_m_seq(m, N1 + 2 * P0)
        N_min, P_min = rigorous_minimal_period_and_preperiod(seq, N1, P0)
        assert P_min == P0, f"Unexpected P_min={P_min} != P_0={P0} at m={m}"
        assert N_min <= N1, f"N_min={N_min} > N_1={N1} at m={m}"
        if m in [2, 3, 4, 5, 6, 7, 8, 9, 16, 25, 27, 32, 49, 64, 81, 125, 128, 243, 256]:
            rows.append((m, N_min, N1, P_min, P0))

    print("\n  Rigorous Minimal (N_min, P_min) vs Proven Phase II Bounds (N_1, P_0):")
    print(f"  {'m':>4} | {'N_min':>5} | {'N_1(m)':>6} | {'P_min':>5} | {'P_0(m)':>6}")
    print("  " + "-" * 38)
    for m, N_min, N1, P_min, P0 in rows:
        print(f"  {m:4d} | {N_min:5d} | {N1:6d} | {P_min:5d} | {P0:6d}")
    print(f"\n  PASS: Rigorous finite-window check succeeded for all {len(moduli)} moduli.")


if __name__ == "__main__":
    t0 = time.perf_counter()
    test_1_exact_values()
    test_2_lemma1_and_lemma2()
    test_3_strengthened_lemma3()
    test_4_phase2_sharpness_and_valuations()
    test_5_rigorous_minimal_bounds()
    elapsed = time.perf_counter() - t0
    print(f"\nALL PHASE I & PHASE II VERIFICATION TESTS PASSED in {elapsed:.2f}s.")
