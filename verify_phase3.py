#!/usr/bin/env python3
"""
Independent numerical verification for Operation Cycle — Phase III (OEIS A060014).

Verifies:
  1. Claude's S_1(p) constant for all odd primes p <= 23 (and checks p = 29 if fast)
     and Claude's Theorem C residue u*(S_1(p) - x) mod p.
  2. Universal Delta^p Theorem (Phase III Main Theorem):
       (Delta^p a)(N + p^{e-1}) - (Delta^p a)(N) == -2 * p^{e-1} (mod p^e)
     for odd prime powers (3^2..3^5, 5^2..5^3, 7^2..7^3, 11^2, 13^2).
  3. Direct check of the key derangement congruence f_p(2p) == -2*p (mod p^2)
     for p = 3, 5, 7, 11, 13, 17, 19 (using partition enumeration for small p
     and exact class-valuation check for p = 17, 19).
  4. Necessity of the hypothesis p | g in Strengthened Lemma 3 (counterexamples at
     p = 2, g = 1 and p = 3, g = 2 for n = 3..8).
  5. Exact odd-prime-power preperiods N_min(p^e) vs N_1(p^e) via rigorous finite-window
     verification for 3^2..3^6, 5^2..5^4, 7^2..7^3, 11^2, 13^2.
"""

from __future__ import annotations

from collections import defaultdict
import math
import time

from verify import (
    a_mod_m_seq,
    b_exact,
    partitions,
    rigorous_minimal_period_and_preperiod,
    theoretical_N1_prime_power,
    vp,
)


def compute_S1(p: int) -> int:
    """
    Compute Claude's constant:
      S_1(p) = sum_{2 <= t <= p+1} (-1)^t * R_lambda * ord(lambda) * (prod i^{m_i})^{-1} (mod p)
    where lambda ranges over partitions of t into parts >= 2 coprime to p,
    and R_lambda = (t - 2)! / prod(m_i!).
    """
    total = 0
    for t in range(2, p + 2):
        sign = 1 if t % 2 == 0 else -1
        fact_t2 = math.factorial(t - 2)
        for part in partitions(t):
            if any(x == 1 or x % p == 0 for x in part):
                continue
            counts = defaultdict(int)
            order = 1
            prod_i = 1
            for x in part:
                counts[x] += 1
                order = math.lcm(order, x)
                prod_i = (prod_i * x) % p
            denom_m = 1
            for c in counts.values():
                denom_m *= math.factorial(c)
            R_lam = fact_t2 // denom_m
            inv_prod_i = pow(prod_i, -1, p)
            term = (sign * (R_lam % p) * (order % p) * inv_prod_i) % p
            total = (total + term) % p
    return total


def test_1_claude_S1_and_theorem_C():
    print("[Test 1] Independently computing S_1(p) and verifying Claude's Theorem C...")
    expected_S1 = {3: 2, 5: 0, 7: 5, 11: 6, 13: 4, 17: 16, 19: 7, 23: 8}
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        val = compute_S1(p)
        assert val == expected_S1[p], f"S_1({p}) = {val}, expected {expected_S1[p]}"
    exceptional = [p for p, v in expected_S1.items() if v == p - 1]
    print(f"  S_1(p) verified for p <= 23: {expected_S1}")
    print(f"  Exceptional primes (S_1(p) == -1 mod p) for p <= 23: {exceptional}")

    # Verify Theorem C prediction: (a(N'+1) - a(N+1)) / ((1-p)*p^{e-1}) == u*(S_1(p) - x) (mod p)
    for p, e in [(3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2), (11, 2), (13, 2)]:
        pe = p**e
        shift = p ** (e - 1)
        N1 = theoretical_N1_prime_power(p, e)
        N = ((N1 // pe) + 1) * pe
        seq = a_mod_m_seq(pe, N + pe + 2)
        S1 = expected_S1[p]
        for u in range(1, p):
            N_prime = N + u * shift
            diff = (seq[N_prime + 1] - seq[N + 1]) % pe
            assert diff % shift == 0
            # Divide by (1-p)*p^{e-1} mod p; note 1-p == 1 (mod p)
            observed = (diff // shift) % p
            x = (u - 1) if e == 2 else (p - 1)
            predicted = (u * (S1 - x)) % p
            assert observed == predicted, f"Thm C mismatch at p={p}, e={e}, u={u}"
    print("  PASS: S_1(p) and Theorem C verified across all tested odd prime powers.")


def test_2_universal_delta_p_theorem():
    print("[Test 2] Verifying Universal Delta^p Theorem: Delta^p(a(N+p^{e-1}) - a(N)) == -2 p^{e-1} (mod p^e)...")
    cases = [
        (3, 2), (3, 3), (3, 4), (3, 5), (3, 6),
        (5, 2), (5, 3),
        (7, 2), (7, 3),
        (11, 2),
        (13, 2),
    ]
    for p, e in cases:
        pe = p**e
        shift = p ** (e - 1)
        N1 = theoretical_N1_prime_power(p, e)
        N = ((N1 // pe) + 1) * pe
        seq = a_mod_m_seq(pe, N + shift + p + 1)
        val = 0
        for r in range(p + 1):
            coeff = ((-1) ** (p - r)) * math.comb(p, r)
            val = (val + coeff * (seq[N + shift + r] - seq[N + r])) % pe
        assert val % shift == 0
        res = (val // shift) % p
        assert res == (-2) % p, f"Delta^p failed at p={p}, e={e}: got {res}, expected {(-2)%p}"
    print(f"  PASS: Universal Delta^p congruence verified for all {len(cases)} odd prime powers (including 3^2..3^6, 7^3).")


def test_3_fp_2p_congruence():
    print("[Test 3] Verifying derangement congruence f_p(2p) == -2p (mod p^2)...")
    # Exact partition sum for p = 3, 5, 7, 11
    for p in [3, 5, 7, 11]:
        t = 2 * p
        fact_t = math.factorial(t)
        fp_2p = 0
        for part in partitions(t):
            if any(x == 1 or x % p == 0 for x in part):
                continue
            counts = defaultdict(int)
            order = 1
            for x in part:
                counts[x] += 1
                order = math.lcm(order, x)
            denom = 1
            for k, c in counts.items():
                denom *= (k**c) * math.factorial(c)
            fp_2p += (fact_t // denom) * order
        assert fp_2p % (p * p) == (-2 * p) % (p * p), f"f_{p}({2*p}) failed mod {p*p}"

    # Direct check of the unique surviving class (2^p) for p = 13, 17, 19, 23, 29
    for p in [13, 17, 19, 23, 29]:
        class_contrib = (math.factorial(2 * p) // ((2**p) * math.factorial(p))) * 2
        assert class_contrib % (p * p) == (-2 * p) % (p * p)
    print("  PASS: f_p(2p) == -2p (mod p^2) verified exactly for p = 3, 5, 7, 11 and via (2^p) for p <= 29.")


def test_4_necessity_of_p_divides_g():
    print("[Test 4] Verifying necessity of hypothesis p | g in Strengthened Lemma 3...")
    # At p = 2, g = 1: b(n, 1) = a(n) is always odd, so v_2 = 0 < floor(n/2) - floor(n/4) for n >= 2
    for n in range(2, 10):
        assert vp(b_exact(n, 1), 2) == 0 < (n // 2) - (n // 4)
    # At p = 3, g = 2: check counterexamples for n = 3..8
    failures = []
    for n in range(3, 9):
        bound = (n // 3) - (n // 9)
        actual = vp(b_exact(n, 2), 3)
        if actual < bound:
            failures.append((n, actual, bound))
    assert len(failures) == 6, f"Expected all n=3..8 to fail for p=3, g=2; got {failures}"
    print(f"  PASS: Counterexamples confirmed without p | g (p=3, g=2 fails at n=3..8: {failures}).")


def test_5_odd_prime_power_preperiods():
    print("[Test 5] Rigorous finite-window check of odd prime-power preperiods N_min vs N_1...")
    cases = [
        (3, 2), (3, 3), (3, 4), (3, 5), (3, 6),
        (5, 2), (5, 3), (5, 4),
        (7, 2), (7, 3),
        (11, 2), (13, 2),
    ]
    print(f"  {'p^e':>5} | {'N_min':>5} | {'N_1':>5} | {'P_min':>5} | {'P_0':>5}")
    print("  " + "-" * 37)
    for p, e in cases:
        pe = p**e
        N1 = theoretical_N1_prime_power(p, e)
        seq = a_mod_m_seq(pe, N1 + 2 * pe)
        N_min, P_min = rigorous_minimal_period_and_preperiod(seq, N1, pe)
        assert P_min == pe
        assert N1 - 1 <= N_min <= N1
        print(f"  {f'{p}^{e}':>5} | {N_min:5d} | {N1:5d} | {P_min:5d} | {pe:5d}")
    print(f"  PASS: All {len(cases)} odd prime powers verified (N_1 - 1 <= N_min <= N_1, P_min = p^e).")


if __name__ == "__main__":
    t0 = time.perf_counter()
    test_1_claude_S1_and_theorem_C()
    test_2_universal_delta_p_theorem()
    test_3_fp_2p_congruence()
    test_4_necessity_of_p_divides_g()
    test_5_odd_prime_power_preperiods()
    elapsed = time.perf_counter() - t0
    print(f"\nALL PHASE III VERIFICATION TESTS PASSED in {elapsed:.2f}s.")
