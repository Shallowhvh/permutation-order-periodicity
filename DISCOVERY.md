# Discovery Report & Originality Assessment — Operation Cycle (OEIS A060014)

*(Updated in Phase II following `CLAUDE_PEER_REVIEW.md`; see `PHASE_II_REPORT.md` for full Phase II proofs.)*

## 1. Outcome Summary

The conjecture of Isaac Saffold (Dec 1, 2019) on [OEIS A060014](https://oeis.org/A060014) — that $a(n) = \sum_{\pi \in S_n} \operatorname{ord}(\pi)$ is eventually periodic modulo every positive integer $m$ — is **TRUE**.

We proved the following explicit quantitative bounds (`PROOF.md` and `PHASE_II_REPORT.md`):

- **Period divisibility ($P_{\min}(m) \mid P_0(m) \le m$):** For every $m \ge 1$, $a(n) \bmod m$ is eventually periodic with period dividing
  $$P_0(m) = \begin{cases} m/2 & \text{if } m \equiv 2 \pmod{4}, \\ m & \text{otherwise}. \end{cases}$$
  Moreover, **$P_{\min}(m) = P_0(m)$ is proved for every $m = 2^e \cdot s$ where $e \ge 0$ and $s$ is odd squarefree** (combining pure periodicity and $a(0) \not\equiv a(2) \pmod p$ for odd primes $p$ with the Phase II proof of $P_{\min}(2^e) = 2^e$ for $e \ge 2$).
- **Linear preperiod bound & exactness at $p = 2$:**
  - Phase I (`PROOF.md`) proved $N_{\min}(p^e) \le N_0(p^e) := p(2e - 3)$ for $e \ge 2$ (and $0$ for $e = 1$).
  - Phase II (`PHASE_II_REPORT.md`, Theorem 4.1) strengthened this to
    $$N_{\min}(p^e) \le N_1(p^e) := p\left(e - 1 + \left\lfloor \frac{e - 2}{p - 1} \right\rfloor\right) \qquad (e \ge 2), \qquad N_1(p) = 0.$$
  - Phase II (`PHASE_II_REPORT.md`, Theorem 3.3) proved **exact sharpness for every power of $2$**: $N_{\min}(2^e) = 4e - 6$ for every $e \ge 2$, via the boundary valuation $v_2(a(4e-7+2^e) - a(4e-7)) = e - 1$.
- **Pure periodicity for squarefree moduli:** Every squarefree modulus $m$ has $N_{\min}(m) = 0$ and $P_{\min}(m) = P_0(m)$.

---

## 2. Literature Check & Originality Assessment

### Prior Work on OEIS A060014
1. **Conjecture origin:** Isaac Saffold posted the conjecture on [OEIS A060014](https://oeis.org/A060014) on December 1, 2019.
2. **Prior proof on OEISWiki (Aug 31, 2026):** Natalia L. Skirrow posted on [OEIS A060014](https://oeis.org/A060014) that the conjecture is true, linking to [User:Natalia L. Skirrow/A060014](https://oeis.org/wiki/User:Natalia_L._Skirrow/A060014) (rev. oldid=1674661, edited Sept 11, 2026; crediting Peter Luschny). Skirrow truncates Alois P. Heinz's recurrence at $j \le m$ (using $j! \mid (n)_j$) and obtains eventual periodicity via a finite-state pigeonhole argument with state-space bound $m^{m \cdot \text{A056793}(m) + 1}$, without giving a preperiod bound, a prime-power analysis, or $P(m) \mid m$. *(Note: Our automated browsing tool returned an access error on the OEISWiki URL, though the page is publicly accessible and search snippets of its method were seen; our proofs were developed independently.)*
3. **Related older literature (examined in Phase II):**
   - **Rota & Sagan (1980)** and **Sagan (1985)** (*Congruences via Abelian groups*, J. Number Theory 20, 210–237): abelian group actions and Möbius inversion over subgroup lattices for binomial/multinomial/Stirling congruences (similar in spirit to our Lemma 1).
   - **Chowla–Herstein–Moore (1951)**, **Grady–Newman (1992, 1994)**, **Katsurada–Takegahara–Yoshida (2000)**, **Ishihara–Ochiai–Takegahara–Yoshida (2001)**, and **Kim–Kim (2010)**: $p$-adic divisibility (including the $\lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ rate) and residue periodicity for $t_d(n) = \#\{\pi \in S_n : \pi^d = 1\} = |\operatorname{Hom}(C_d, S_n)|$.

### Originality Assessment
- The qualitative eventual periodicity conjecture was already proved by Skirrow (Aug 2026).
- Compared with Skirrow's OEISWiki page and the OEIS A060014 entry, our explicit period divisibility ($P_{\min}(m) \mid P_0(m)$), linear preperiod bound $N_1(p^e)$, exact proof of $N_{\min}(2^e) = 4e - 6$, and exact minimal period proof for $m = 2^e s$ ($s$ odd squarefree) are strictly stronger and use a different group-theoretic method.
- Because related $p$-adic divisibility results for $t_d(n)$ and $|\operatorname{Hom}(G, S_n)|$ exist in the older literature, we do not claim absolute priority without a broader archival survey.

---

## 3. Rigorous Numerical Verification (`verify.py`)

All five test suites in `verify.py` passed in **0.73 seconds** using rigorous finite-window determination over $[0, N_1(m) + 2P_0(m))$ (conditional on Theorem 1 / Corollary 4.2):

| $m$ | $N_{\min}$ | $N_1(m)$ | $P_{\min}$ | $P_0(m)$ |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 1 | 1 |
| 3 | 0 | 0 | 3 | 3 |
| 4 | 2 | 2 | 4 | 4 |
| 5 | 0 | 0 | 5 | 5 |
| 8 | 6 | 6 | 8 | 8 |
| 9 | 2 | 3 | 9 | 9 |
| 16 | 10 | 10 | 16 | 16 |
| 25 | 5 | 5 | 25 | 25 |
| 27 | 5 | 6 | 27 | 27 |
| 32 | 14 | 14 | 32 | 32 |
| 49 | 7 | 7 | 49 | 49 |
| 64 | 18 | 18 | 64 | 64 |
| 81 | 11 | 12 | 81 | 81 |
| 125 | 10 | 10 | 125 | 125 |
| 128 | 22 | 22 | 128 | 128 |
| 243 | 14 | 15 | 243 | 243 |
| 256 | 26 | 26 | 256 | 256 |

---

## 4. Remaining Open Questions

1. **Minimal period for odd prime powers $p^e$ ($e \ge 2$):** Does $P_{\min}(p^e) = p^e$ hold for every odd prime $p$ and every $e \ge 2$? (Rigorously verified for $3^2..3^6$, $5^2..5^3$, $7^2$, $11^2$, $13^2$; proved for all primes $p$ and all powers of $2$.)
2. **Exact minimal preperiod for odd prime powers:** For $p = 3$, $N_{\min}(3^e) = N_1(3^e) - 1$ for $e = 2..6$, whereas for $p = 5$, $N_{\min}(5^e) = N_1(5^e)$ for $e = 2, 3$. Characterizing the exact gap $N_1(p^e) - N_{\min}(p^e)$ for general odd primes $p$ remains open.
3. **Generalization to $A_n$ ([OEIS A060015](https://oeis.org/A060015)):** Adapting the conjugation and $E$-equivalence-class framework to the alternating group $A_n$.
