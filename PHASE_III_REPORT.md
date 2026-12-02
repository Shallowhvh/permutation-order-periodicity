# Operation Cycle — Phase III Report: Complete Determination of the Minimal Eventual Period of OEIS A060014

This report completes Phase III of the [OEIS A060014](https://oeis.org/A060014) investigation following `PHASE_II_PEER_REVIEW.md`. All previous research files (`PROOF.md`, `DISCOVERY.md`, `SOURCES.md`, `verify.py`, `PHASE_II_REPORT.md`) have been preserved unchanged; new independent checks are saved in `verify_phase3.py` (passes in 18.88 s).

---

## Executive Summary of Phase III Results

| Objective | Status | Key Outcome |
|---|---|---|
| 1. Verify Claude's $P_{\min}(p^2) = p^2$ proof | **Verified** | Independently reconstructed and verified every step of Theorem C(a) (§2). |
| 2. Verify Claude's $S_1(p)$ criterion ($e \ge 3$) | **Verified** | Reconstructed Theorem C(b) and independently confirmed $S_1(p)$ for all odd $p \le 23$ (`{3:2, 5:0, 7:5, 11:6, 13:4, 17:16, 19:7, 23:8}`), with $S_1(p) \equiv -1 \pmod p$ at $p \in \{3, 17\}$ (§2). |
| 3–4. Resolve exceptional primes ($p = 3, 17, \dots$) via alternative shifts / linear combinations | **Completely proved (zero exceptions)** | Applying the $p$-th forward difference operator $\Delta^p$ annihilates all $t \le p$ and isolates the unique derangement class $\lambda = (2^p)$ in $S_{2p}$, proving $(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv -2p^{e-1} \not\equiv 0 \pmod{p^e}$ for **every** odd prime $p$ and **every** $e \ge 2$ (Theorem 1.1). |
| 5. General minimal period $P_{\min}(m) = P_0(m)$ | **Completely proved for all $m \ge 1$** | Combining Theorem 1.1 with $P_{\min}(2^e) = P_0(2^e)$, $P_{\min}(p) = P_0(p)$, and CRT proves $P_{\min}(m) = m/2$ if $m \equiv 2 \pmod 4$ and $m$ otherwise, for every $m \ge 1$ (Theorem 1.2). No counterexamples exist. |
| 6. Exact odd prime-power preperiods | **Open** | Rigorously verified $N_1 - 1 \le N_{\min} \le N_1$ across 12 odd prime powers ($3^2..3^6, 5^2..5^4, 7^2..7^3, 11^2, 13^2$), with $N_{\min} = N_1 - 1$ at $3^2..3^6$ and $5^4$; no general formula is conjectured (§4). |
| 7–8. Fill all review omissions & explicit $p \mid g$ | **Completed** | All four proof omissions from `PHASE_II_PEER_REVIEW.md` §6 are filled in full (§3), and $p \mid g$ is stated explicitly with verified counterexamples when omitted. |
| 9. Historical literature & attribution | **Completed** | Full bibliographic attribution with page numbers, explicit reading-scope disclosures (full text vs. abstract/snippet/metadata), and honest positioning of Strengthened Lemma 3 against the classical $t_p(n)$ literature (§5). |

---

## 1. Main Theorem (Objectives 3, 4, 5): Exact Minimal Eventual Period for Every $m \ge 1$

### Why Single-Point Shifts Fail at Exceptional Primes and How $\Delta^p$ Eliminates Cancellation
In `PHASE_II_PEER_REVIEW.md` §3, Claude evaluated $a(N + p^{e-1} + 1) - a(N + 1) \pmod{p^e}$ at the single residue $n \equiv 1 \pmod{p^{e-1}}$, obtaining $(1-p)p^{e-1}(S_1(p) + 1)$ for $e \ge 3$. That sum mixes contributions from all $p'$-derangement sizes $2 \le t \le p+1$ together with $\lambda = (2^p)$, allowing accidental cancellation modulo $p$ whenever $S_1(p) \equiv -1 \pmod p$ (which occurs at $p = 3$ and $p = 17$).

By instead applying the **$p$-th forward difference operator** $\Delta^p$ (a linear combination of the $p + 1$ consecutive residues $n + 0, n + 1, \dots, n + p$), every derangement size $t \le p$ is annihilated identically, every $t \in [p+1, 2p-1]$ acquires an extra factor of $p$ from $v_p(f_p(t)) \ge 1$, and every $t > 2p$ vanishes modulo $p^e$ by a uniform Legendre valuation bound. Only the **single** conjugacy class $\lambda = (2^p)$ in $S_{2p}$ survives, yielding the universal nonzero residue $-2 p^{e-1} \pmod{p^e}$ with **no exceptional primes**.

---

### Theorem 1.1 (Universal $\Delta^p$ Non-Periodicity for Odd Prime Powers)
*Let $p$ be an odd prime and $e \ge 2$ an integer. Let $N = p^e w$ be any multiple of $p^e$ with $N \ge N_1(p^e) = p(e - 1 + \lfloor (e-2)/(p-1) \rfloor)$. Define the forward difference operator $(\Delta h)(n) := h(n+1) - h(n)$, so that $(\Delta^p h)(n) = \sum_{r=0}^p (-1)^{p-r} \binom{p}{r} h(n+r)$. Then*
$$(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv -2 p^{e-1} \not\equiv 0 \pmod{p^e}.$$
*Consequently, $p^{e-1}$ is not an eventual period of $a(n) \bmod p^e$, and hence $P_{\min}(p^e) = p^e$.*

**Proof.**

**Step 1 (Reduction to $p'$-permutations).**
Let $a_{p'}(n) := \sum_{\pi \in S_n,\, p \nmid \operatorname{ord}(\pi)} \operatorname{ord}(\pi)$. Since $\operatorname{lcm}(p, \operatorname{ord}(\pi))$ equals $p \operatorname{ord}(\pi)$ when $p \nmid \operatorname{ord}(\pi)$ and $\operatorname{ord}(\pi)$ when $p \mid \operatorname{ord}(\pi)$, we have the exact identity
$$b(n, p) = a(n) + (p - 1) a_{p'}(n).$$
By Strengthened Lemma 3 (§3.1 below, applied with $g = p$, where the hypothesis $p \mid g$ holds), $b(n, p) \equiv 0 \pmod{p^e}$ for all $n \ge N_1(p^e)$. Hence for all $n \ge N_1(p^e)$,
$$a(n) \equiv (1 - p) a_{p'}(n) \pmod{p^e}.$$
Since $N \ge N_1(p^e)$, all $2(p+1)$ terms $N + r$ and $N + p^{e-1} + r$ ($0 \le r \le p$) lie in $[N_1(p^e), \infty)$, so
$$(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv (1 - p)\Big((\Delta^p a_{p'})(N + p^{e-1}) - (\Delta^p a_{p'})(N)\Big) \pmod{p^e}.$$

**Step 2 (Derangement expansion and $\Delta^p$).**
For each integer $t \ge 0$, let $f_p(t)$ denote the sum of orders of all $p'$-derangements in $S_t$ (permutations of $\{1, \dots, t\}$ with no fixed points and no cycle length divisible by $p$; $f_p(0) = 1$, $f_p(1) = 0$). Grouping $\pi \in S_n$ by its support of moved points gives
$$a_{p'}(n) = \sum_{t = 0}^{n} \binom{n}{t} f_p(t) \qquad (\forall n \ge 0).$$
By Pascal's identity $\Delta \binom{n}{t} = \binom{n}{t-1}$, induction gives $\Delta^p \binom{n}{t} = \binom{n}{t - p}$ (with $\binom{n}{s} = 0$ for $s < 0$). Therefore, for every $n \ge 0$,
$$(\Delta^p a_{p'})(n) = \sum_{s = 0}^{n} \binom{n}{s} f_p(p + s).$$
Subtracting at $N + p^{e-1}$ and $N$ (the $s = 0$ term cancels) and expanding $\binom{N + p^{e-1}}{s} - \binom{N}{s} = \sum_{j=1}^s \binom{N}{s - j} \binom{p^{e-1}}{j}$ via Vandermonde's identity gives
$$(\Delta^p a_{p'})(N + p^{e-1}) - (\Delta^p a_{p'})(N) = \underbrace{\sum_{s = 1}^{p^{e-1}} \binom{p^{e-1}}{s} f_p(p + s)}_{A} + \underbrace{\sum_{s \ge 2} \sum_{j = 1}^{\min(s - 1, p^{e-1})} \binom{N}{s - j} \binom{p^{e-1}}{j} f_p(p + s)}_{B}.$$

**Step 3 (Uniform lower bound on $v_p(f_p(t))$).**
Let $\pi \in S_t$ ($t \ge 2$) be any $p'$-derangement with cycle type $(2^{m_2}, 3^{m_3}, \dots)$ ($\sum_{i \ge 2} i m_i = t$, $p \nmid i$ for all $m_i > 0$), and set $M := \sum_{i \ge 2} m_i$. Since $2M \le t$, we have $M \le \lfloor t / 2 \rfloor$. Because $\prod_{i \ge 2} m_i! \mid M!$ and $\gcd(p, \prod_{i \ge 2} i^{m_i}) = 1$,
$$v_p(|C_{S_t}(\pi)|) = v_p(t!) - v_p\Big(\prod_{i \ge 2} m_i!\Big) \ge v_p(t!) - v_p(\lfloor t / 2 \rfloor!).$$
Define $g(t) := v_p(t!) - v_p(\lfloor t / 2 \rfloor!) = \sum_{r \ge 1} \big(\lfloor t/p^r \rfloor - \lfloor t/(2p^r) \rfloor\big) = \sum_{r \ge 1} \lceil \lfloor t/p^r \rfloor / 2 \rceil$. Then $v_p(f_p(t)) \ge g(t)$ for all $t \ge 2$. In particular:
- For all $t \ge p + 1$, $g(t) \ge \lceil \lfloor t/p \rfloor / 2 \rceil \ge 1$.
- For all $t \ge p^2 + p$, summing the $r = 1$ and $r = 2$ terms gives $g(t) \ge \lceil (p + 1)/2 \rceil + \lceil 1/2 \rceil \ge 2 + 1 = 3$ (since $p \ge 3$).

**Step 4 (Exact evaluation of $A \bmod p^e$).**
Recall that for $1 \le s \le p^{e-1}$, $\binom{p^{e-1}}{s} = \frac{p^{e-1}}{s} \binom{p^{e-1} - 1}{s - 1}$, so $v_p\binom{p^{e-1}}{s} = e - 1 - v_p(s)$.
- *$1 \le s \le p - 1$:* Here $v_p(s) = 0$ and $p + s \ge p + 1$, so $v_p\big(\binom{p^{e-1}}{s} f_p(p + s)\big) \ge (e - 1) + 1 = e$.
- *$s = p$ (the unique surviving term):* Since $p^{e-1} - 1 \equiv p - 1 \pmod p$ for all $e \ge 2$, Lucas's theorem gives $\binom{p^{e-1} - 1}{p - 1} \equiv \binom{p - 1}{p - 1} = 1 \pmod p$, so $\binom{p^{e-1}}{p} \equiv p^{e-2} \pmod{p^{e-1}}$.

  Next we evaluate $f_p(2p) \pmod{p^2}$. In $S_{2p}$, $v_p((2p)!) = 2$, so any $p'$-derangement class $\lambda$ has $p^2 \mid |C_{S_{2p}}(\lambda)|$ unless $v_p(\prod m_i!) \ge 1$, i.e., some $m_i \ge p$. Since $i \ge 2$ and $\sum i m_i = 2p$, this forces $i = 2$ and $m_2 = p$, i.e., the **unique** class $\lambda = (2^p)$ of order $2$. Its contribution is
  $$|C_{S_{2p}}((2^p))| \cdot 2 = \frac{(2p)!}{2^p \cdot p!} \cdot 2 = p \cdot \frac{2 \cdot (2p - 1)(2p - 2)\cdots(p + 1)}{2^{p - 1}}.$$
  By Wilson's theorem $(2p - 1)(2p - 2)\cdots(p + 1) \equiv (p - 1)! \equiv -1 \pmod p$, and by Fermat's Little Theorem $2^{p - 1} \equiv 1 \pmod p$ (since $p$ is odd). Hence $f_p(2p) \equiv -2p \pmod{p^2}$. Multiplying gives
  $$\binom{p^{e-1}}{p} f_p(2p) \equiv p^{e-2} \cdot (-2p) = -2 p^{e-1} \pmod{p^e}.$$
- *$p + 1 \le s \le p^{e-1}$ (only present if $e \ge 3$):* Set $a := v_p(s)$. We need $(e - 1 - a) + g(p + s) \ge e$, i.e., $g(p + s) \ge a + 1$:
  - If $a = 0$: $g(p + s) \ge 1 = a + 1$.
  - If $a = 1$: since $s > p$ and $p \mid s$, we have $s \ge 2p$, so $t = p + s \ge 3p$ and $g(t) \ge \lceil 3/2 \rceil = 2 = a + 1$.
  - If $a = 2$: $s \ge p^2$, so $t = p + s \ge p^2 + p$ and $g(t) \ge 3 = a + 1$ (Step 3).
  - If $a \ge 3$: $t = p + s \ge p^a + p$, so $g(t) \ge \lceil (p^{a-1} + 1)/2 \rceil \ge (3^{a-1} + 1)/2 \ge a + 1$ (holds at $a = 3$: $5 \ge 4$, and for $a \ge 3$ the LHS increases by $3^{a-1} \ge 9 > 1$ at each step).

Thus $A \equiv -2 p^{e-1} \pmod{p^e}$.

**Step 5 (Vanishing of $B \bmod p^e$).**
Consider any summand $\binom{N}{s - j} \binom{p^{e-1}}{j} f_p(p + s)$ in $B$ ($s \ge 2$, $1 \le j \le \min(s - 1, p^{e-1})$). Set $a := v_p(s - j) \ge 0$ and $b := v_p(j) \ge 0$, so $b \le e - 1$ and $v_p\binom{p^{e-1}}{j} = e - 1 - b \ge 0$.
- *Case $a \ge e$:* Then $t = p + s > s - j \ge p^e$, so $g(t) \ge \lceil p^{e-1}/2 \rceil \ge \lceil 3^{e-1}/2 \rceil \ge e$ (for $e = 2$: $2 \ge 2$; for $e \ge 3$: $(3^{e-1}+1)/2 \ge e$). Thus $v_p(f_p(p+s)) \ge e$ already.
- *Case $a \le e - 1$:* Since $p^e \mid N$ and $s - j \ge 1$, $\binom{N}{s - j} = \frac{N}{s - j}\binom{N - 1}{s - j - 1}$ has $v_p\binom{N}{s - j} \ge e - a$. The total $p$-adic valuation is at least $(e - a) + (e - 1 - b) + g(p + s) = e + (e - 1 + g(p + s) - a - b)$. Since $e \ge 2$, it suffices to show $g(p + s) \ge a + b - 1$. Put $c := \max(a, b)$; then $t = p + s \ge p + p^a + p^b \ge p + p^c + 1$:
  - If $c \le 1$: $a + b - 1 \le 1 \le g(t)$ (since $t \ge p + 2$).
  - If $c = 2$: $a + b - 1 \le 3$, and $t > p^2 + p \implies g(t) \ge 3$ (Step 3).
  - If $c \ge 3$: $a + b - 1 \le 2c - 1$, while $g(t) \ge \lceil (p^{c-1} + 1)/2 \rceil \ge (3^{c-1} + 1)/2 \ge 2c - 1$ (holds at $c = 3$: $5 \ge 5$, and for $c \ge 3$ the LHS grows by $3^{c-1} \ge 9 > 2$ at each step).

Hence every term of $B$ is divisible by $p^e$, so $B \equiv 0 \pmod{p^e}$.

**Step 6 (Conclusion).**
Combining Steps 1, 2, 4, and 5 gives
$$(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv (1 - p)(-2 p^{e-1}) \equiv -2 p^{e-1} \pmod{p^e}.$$
Since $p$ is odd, $p \nmid (-2)$, so $-2 p^{e-1} \not\equiv 0 \pmod{p^e}$. If $a(n) \bmod p^e$ had eventual period $p^{e-1}$, then $a(n + p^{e-1}) \equiv a(n) \pmod{p^e}$ for all sufficiently large $n$, forcing $(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv 0 \pmod{p^e}$ for all sufficiently large $N = p^e w$, a contradiction. Because $P_{\min}(p^e) \mid p^e$ (Phase I Theorem 1), we conclude $P_{\min}(p^e) = p^e$. $\blacksquare$

---

### Theorem 1.2 (Complete Characterization of the Minimal Eventual Period for All $m \ge 1$)
*For every positive integer $m \ge 1$, the minimal eventual period of OEIS A060014 modulo $m$ is*
$$P_{\min}(m) = P_0(m) := \begin{cases} m/2 & \text{if } m \equiv 2 \pmod 4, \\ m & \text{otherwise}. \end{cases}$$

**Proof.**
Write $m = \prod_{i=1}^r p_i^{e_i}$. By the Chinese Remainder Theorem (and the fact that the minimal preperiod is invariant under replacing a period by a multiple), $P_{\min}(m) = \operatorname{lcm}_{1 \le i \le r} P_{\min}(p_i^{e_i})$. For each prime power $p^e$:
- $p = 2, e = 1$: $a(n) \equiv 1 \pmod 2$ for all $n \ge 0$, so $P_{\min}(2) = 1 = P_0(2)$.
- $p$ odd, $e = 1$: $P_{\min}(p) \mid p$ and $a(0) = 1 \not\equiv 3 = a(2) \pmod p$ (since $p \nmid 2$), so $P_{\min}(p) = p = P_0(p)$.
- $p = 2, e \ge 2$: $P_{\min}(2^e) = 2^e = P_0(2^e)$ (Phase II Theorem 2.2).
- $p$ odd, $e \ge 2$: $P_{\min}(p^e) = p^e = P_0(p^e)$ (Theorem 1.1 above).

Taking the least common multiple over all prime-power factors yields $P_{\min}(m) = P_0(m)$. $\blacksquare$

---

## 2. Independent Verification of Claude's Theorem C (Objectives 1 & 2)

We independently reconstructed and verified Claude's Theorem C (`PHASE_II_PEER_REVIEW.md` §3):

1. **Integrality of $R_\lambda = (t - 2)! / \prod m_i!$:** For $t \in \{2, 3\}$, the only partitions into parts $\ge 2$ are $(2)$ and $(3)$, both having $R_\lambda = 1$. For $t \ge 4$, $M = \sum m_i \le \lfloor t/2 \rfloor \le t - 2$, so $\prod m_i! \mid M! \mid (t - 2)!$, confirming $R_\lambda \in \mathbb{Z}_{>0}$.
2. **Factorization of $|C_\lambda| \cdot \operatorname{ord}(\lambda)$ in $S_{N+1}$ ($p^{e-1} \parallel N$, $N = p^{e-1} v$):**
   $$|C_\lambda| \cdot \operatorname{ord}(\lambda) = N \cdot \underbrace{(N + 1) \binom{N - 1}{t - 2} R_\lambda \frac{\operatorname{ord}(\lambda)}{\prod i^{m_i}}}_{X_\lambda},$$
   where $X_\lambda$ is $p$-integral because $p \nmid \prod i^{m_i}$.
3. **Vanishing of $R_\lambda \bmod p$ for $t \ge p + 2$ except $\lambda = (2^p)$:**
   - For $t \ge 2p + 3$, $t - 2 - M \ge \lceil t/2 \rceil - 2 \ge p$, so $(t - 2)!/M!$ is a product of at least $p$ consecutive integers, hence $p \mid R_\lambda$.
   - For $p + 2 \le t \le 2p + 1$ ($p \le t - 2 \le 2p - 1$), $v_p((t-2)!) = 1$, so $p \nmid R_\lambda$ requires some $m_i \ge p$; since $i \ge 2$, $2p \le \sum i m_i = t \le 2p + 1$, forcing $t = 2p$ and $\lambda = (2^p)$ (as $2p + 1$ cannot be partitioned with $m_2 = p$ and remaining part $1$).
   - For $t = 2p + 2$ ($t - 2 = 2p$), $v_p((2p)!) = 2$, so $p \nmid R_\lambda$ requires $v_p(\prod m_i!) \ge 2$, i.e., either one $m_i \ge 2p$ (forcing $t \ge 4p > 2p + 2$) or two distinct $m_i, m_j \ge p$ (forcing $t \ge (2+3)p = 5p > 2p + 2$). Impossible!
   - For $\lambda = (2^p)$, $R_{(2^p)} = (2p - 2)!/p! = (2p - 2)\cdots(p + 1) \equiv (p - 2)! \equiv 1 \pmod p$ (by Wilson's theorem, $(p-1)! \equiv -1$ and $p-1 \equiv -1$) and $\operatorname{ord}(\lambda) / 2^p = 2^{1-p} \equiv 1 \pmod p$ (Fermat).
4. **Lucas's theorem:** Writing $N - 1 = (p - 1) + x p + \cdots$, for $0 \le j \le p - 1$ we have $\binom{N - 1}{j} \equiv \binom{p - 1}{j} \equiv (-1)^j \pmod p$, and $\binom{N - 1}{2p - 2} \equiv \binom{p - 1}{p - 2} \binom{x}{1} \equiv -x \pmod p$. Since $N + 1 \equiv 1 \pmod p$, $\sum_\lambda X_\lambda \equiv S_1(p) - x \pmod p$.
5. **Deduction for $e = 2$ and $e \ge 3$:** Taking $N = p^e w$ and $N' = N + p^{e-1} u$ ($1 \le u \le p - 1$) gives $a(N' + 1) - a(N + 1) \equiv (1 - p) p^{e-1} u (S_1(p) - x) \pmod{p^e}$.
   - For $e = 2$, $x = u - 1$; since $p \ge 3$, one of $u \in \{1, 2\}$ satisfies $u - 1 \not\equiv S_1(p) \pmod p$, proving **$P_{\min}(p^2) = p^2$ for every odd prime $p$**.
   - For $e \ge 3$, $x = p - 1 \equiv -1 \pmod p$, yielding $S_1(p) + 1 \pmod p$, which proves **$P_{\min}(p^e) = p^e$ for all $e \ge 3$ whenever $S_1(p) \not\equiv -1 \pmod p$**.

Independent computation in `verify_phase3.py` (Test 1) confirms Claude's values of $S_1(p)$ for all odd $p \le 23$:
$$S_1(3) = 2,\; S_1(5) = 0,\; S_1(7) = 5,\; S_1(11) = 6,\; S_1(13) = 4,\; S_1(17) = 16,\; S_1(19) = 7,\; S_1(23) = 8,$$
with $S_1(p) \equiv -1 \pmod p$ occurring at $p = 3$ and $p = 17$, and confirms the exact residue $u(S_1(p) - x) \bmod p$ across all tested prime powers. Theorem 1.1 above now supersedes the $S_1(p) \not\equiv -1 \pmod p$ restriction completely.

---

## 3. Resolution of All Proof Omissions & Explicit $p \mid g$ Hypothesis (Objectives 7 & 8)

Each item raised in `PHASE_II_PEER_REVIEW.md` §§1, 2, 6 is resolved rigorously below.

### 3.1 Strengthened Lemma 3 (Explicit $p \mid g$ Hypothesis & Complete Step 1)
**Statement (with explicit hypothesis $p \mid g$):** *Let $p$ be a prime, $g \ge 1$ an integer **satisfying $p \mid g$**, and $n \ge 0$. Then $v_p(b(n, g)) \ge v_p(g) + \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$.*

- **Necessity of $p \mid g$:** The condition $p \mid g$ is used in Lemma 3 Step 2 to guarantee $\operatorname{lcm}(g, \operatorname{ord}(\pi')) = \operatorname{lcm}(g, \operatorname{ord}(\pi))$ on each equivalence class $\mathcal{C}(\pi)$. Without $p \mid g$, the bound fails: for $p = 2, g = 1$, $v_2(b(n, 1)) = v_2(a(n)) = 0$ for all $n \ge 0$; for $p = 3, g = 2$, `verify_phase3.py` Test 4 confirms $v_3(b(n, 2)) < \lfloor n/3 \rfloor - \lfloor n/9 \rfloor$ for all $n \in \{3, 4, 5, 6, 7, 8\}$ (actual valuations $0, 0, 0, 1, 1, 1$ vs. bounds $1, 1, 1, 2, 2, 2$).
- **Filled Step 1 omission ($T(K_\pi) \subseteq K_\pi$):** Recall $\psi : K_\pi \to H_\pi$, $\psi(u) = [u, \pi]$, is a group homomorphism with $\ker(\psi) = H_\pi$. For any $u \in K_\pi$, set $h := [u, \pi]^{-1} \in H_\pi$. Then $T(u) = \pi u \pi^{-1} = u [u, \pi]^{-1} = u h$. Since $h \in H_\pi = \ker(\psi)$,
  $$[T(u), \pi] = [u h, \pi] = [u, \pi][h, \pi] = [u, \pi] \cdot \mathrm{id} = [u, \pi] \in H_\pi,$$
  so $T(u) \in K_\pi$. Thus $T(K_\pi) \subseteq K_\pi$ (and equality holds since $T$ is injective and $K_\pi$ is finite).

### 3.2 Lemma 3.1 (Complete Proof that $z_e \in C_{S_{2^e}}(P_e)$)
In the induction for $P_e = (P_{e-1}^{(1)} \times P_{e-1}^{(2)}) \rtimes \langle s \rangle$ with $z_e = z_{e-1}^{(1)} z_{e-1}^{(2)}$ (where $z_{e-1}^{(2)} = s z_{e-1}^{(1)} s^{-1}$), we verify explicitly that $z_e \in C_{S_{2^e}}(P_e)$:
- For any $(g_1, g_2) \in P_{e-1}^{(1)} \times P_{e-1}^{(2)}$, $z_{e-1}^{(1)}$ commutes with $g_1$ (by the induction hypothesis) and with $g_2$ (disjoint supports), and similarly $z_{e-1}^{(2)}$ commutes with $g_1$ and $g_2$; hence $z_e$ commutes with $P_{e-1}^{(1)} \times P_{e-1}^{(2)}$.
- For the swap $s$ ($s^2 = \mathrm{id}$), $s z_e s^{-1} = (s z_{e-1}^{(1)} s^{-1})(s z_{e-1}^{(2)} s^{-1}) = z_{e-1}^{(2)} z_{e-1}^{(1)} = z_e$ (disjoint supports).
Thus $z_e \in C_{S_{2^e}}(P_e)$, completing $C_{S_{2^e}}(P_e) = \{\mathrm{id}, z_e\}$ and $|T \cap C_{S_{2^e}}(P_e)| = 1$.

### 3.3 Theorem 3.2 (Complete Converse Computation of $\dim H_\pi$, $\dim K_\pi$, and Class Disjointness)
We explicitly compute $|H_\pi|$, $|K_\pi|$, and $|\mathcal{C}(\pi)| = |E| |H_\pi| / |K_\pi|$ for every listed permutation $\pi$ in Theorem 3.2 (where $E = \langle c_1, \dots, c_k \rangle \cong \mathbb{F}_2^k$, $k = \lfloor n/2 \rfloor$, and $q(n) = \lfloor (n+2)/4 \rfloor$):

1. **Non-merging of distinct block pairings:** Every $u, w \in E$ preserves each block $B_i$ ($1 \le i \le k$) setwise. Therefore $\pi' = u \pi u^{-1} w$ induces the exact same action on the set of blocks $\{B_1, \dots, B_k\}$ as $\pi$. Hence permutations inducing different block pairings $\sigma$ can never lie in the same equivalence class $\mathcal{C}(\pi)$.
2. **Exact class sizes for each residue class $n \bmod 4$:**
   - *$n = 4r$ and $n = 4r + 1$ ($k = 2r$, $q = r$):* For each of the $(2r-1)!!$ pairings $\sigma$ of $B_1, \dots, B_{2r}$ into $r$ pairs $\{B_{i_m}, B_{j_m}\}$, let $\pi$ act as an order-$2$ involution swapping each pair (and fixing $4r+1$ if $n = 4r+1$). Then $\pi c_{i_m} \pi^{-1} = c_{j_m}$ and $\pi c_{j_m} \pi^{-1} = c_{i_m}$ for every pair, so $H_\pi = \langle c_{i_1} c_{j_1}, \dots, c_{i_r} c_{j_r} \rangle$ has $\dim_{\mathbb{F}_2} H_\pi = r$. Moreover, $[c_{i_m}, \pi] = c_{i_m} c_{j_m} \in H_\pi$ for every $m$, so $K_\pi = E$ ($\dim_{\mathbb{F}_2} K_\pi = 2r$). Hence $|\mathcal{C}(\pi)| = 2^{2r} \cdot 2^r / 2^{2r} = 2^r = 2^{q(n)}$. Since conjugating by $c_{i_m}$ toggles between the $2$ order-$2$ involutions on $\{B_{i_m}, B_{j_m}\}$, all $2^r$ order-$2$ permutations realizing a given pairing $\sigma$ form a single class of size $2^r$.
   - *$n = 4r + 2$ ($k = 2r + 1$, $q = r + 1$):* With unpaired block $B_0$ and $\pi|_{B_0} \in \{\mathrm{id}, c_0\}$, we have $c_0 \in H_\pi$, so $\dim_{\mathbb{F}_2} H_\pi = r + 1$ and $K_\pi = E$ ($\dim_{\mathbb{F}_2} K_\pi = 2r + 1$). Thus $|\mathcal{C}(\pi)| = 2^{2r+1} \cdot 2^{r+1} / 2^{2r+1} = 2^{r+1} = 2^{q(n)}$, and all $2 \cdot 2^r = 2^{r+1}$ permutations realizing the same $(B_0, \sigma)$ form a single class.
   - *$n = 4r + 3$ ($k = 2r + 1$, $q = r + 1$, leftover element $y = 4r + 3$):* For a fixed $(B_0, \sigma)$, $\pi$ acts on $B_0 \cup \{y\} = \{x_1, x_2, y\}$ as one of the $6$ elements of $S_3$ (all having $4 \nmid \operatorname{ord}(\pi)$):
     - If $\pi(y) = y$ ($\pi|_{B_0} \in \{\mathrm{id}, c_0\}$): $\dim H_\pi = r + 1$, $\dim K_\pi = 2r + 1$, giving $1$ class of size $2^{r+1}$.
     - If $\pi(y) \neq y$ (transpositions $(x_1, y), (x_2, y)$ or $3$-cycles $(x_1, x_2, y), (x_1, y, x_2)$): then $\pi c_0 \pi^{-1}$ moves $y$, so $\pi c_0 \pi^{-1} \notin E$ (indeed $[c_0, \pi]$ is a $3$-cycle for the transpositions and a transposition moving $y$ for the $3$-cycles), hence $c_0 \notin K_\pi$. Therefore $\dim_{\mathbb{F}_2} H_\pi = r$ and $\dim_{\mathbb{F}_2} K_\pi = 2r$, giving $|\mathcal{C}(\pi)| = 2^{2r+1} \cdot 2^r / 2^{2r} = 2^{r+1} = 2^{q(n)}$. Conjugation by $c_0$ pairs $\{(x_1, y), (x_2, y)\}$ into $1$ class and $\{(x_1, x_2, y), (x_1, y, x_2)\}$ into $1$ class.
     Together, the $6$ permutations on $B_0 \cup \{y\}$ form **exactly $3$** classes of size $2^{r+1}$, giving $M(4r+3) = 3(2r+1)!! \equiv 1 \pmod 2$.

### 3.4 Remark Label & Removal of Unsupported Explanation
- **Remark (replacing Phase II Theorem 3.3(3)):** For $n \ge 4e - 6$, Lemma 1 only holds modulo $2^e$, so only $v_2(a(n+2^e) - a(n)) \ge e$ is guaranteed; the counterexample $v_2(a(12) - a(8)) = 4 \neq 3$ at $e = 2, n = 8$ is a remark illustrating the sharpness of the hypothesis $n \le 4e - 7$, not a theorem part.
- The unsupported Phase II remark attributing $N_{\min}(3^e) = N_1(3^e) - 1$ to $3^2 \mid b(2, 3)$ is retracted (see §4).

---

## 4. Exact Preperiods for Odd Prime Powers (Objective 6)

Using the rigorous finite-window verifier (`verify_phase3.py`, Test 5, over $[0, N_1(p^e) + 2p^e)$ conditional on Corollary 4.2), we independently verified all 12 odd prime-power cases:

| $p^e$ | $3^2$ | $3^3$ | $3^4$ | $3^5$ | $3^6$ | $5^2$ | $5^3$ | $5^4$ | $7^2$ | $7^3$ | $11^2$ | $13^2$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $N_{\min}(p^e)$ | 2 | 5 | 11 | 14 | 20 | 5 | 10 | 14 | 7 | 14 | 11 | 13 |
| $N_1(p^e)$ | 3 | 6 | 12 | 15 | 21 | 5 | 10 | 15 | 7 | 14 | 11 | 13 |
| $N_1 - N_{\min}$ | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

**Status: Open.** In all 12 computed cases, $N_1(p^e) - 1 \le N_{\min}(p^e) \le N_1(p^e)$. Notably, $N_{\min} = N_1 - 1$ occurs not only for $p = 3$ ($e = 2..6$) but also at $5^4 = 625$ ($N_{\min} = 14 < 15 = N_1$). Because cancellation at the boundary $n = N_1(p^e) - 1$ depends on $p$-adic sums over multiple leading-valuation classes (analogous to $S_1(p)$), determining the exact value of $N_{\min}(p^e)$ for general odd prime powers remains an open problem, and we do not extrapolate a general formula from these 12 data points.

---

## 5. Historical Literature Review & Updated Originality Assessment (Objective 9)

### Complete Bibliographic Attribution (with Reading-Scope Disclosure)

To maintain full scholarly accuracy, each reference below explicitly states what was directly verified during our investigation:

1. **S. Chowla, I. N. Herstein, and W. K. Moore**, *On Recursions Connected With Symmetric Groups I*, [Canadian Journal of Mathematics](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/on-recursions-connected-withsymmetric-groups-i/49CF2834F0DE96421BA69C385BB3FE29) **3** (1951), 328–334 (DOI: `10.4153/CJM-1951-038-3`). *(Verified via Cambridge Core extract and secondary citations in Moser–Wyman 1955 and Kim–Kim 2010; full text not read.)* Proved $v_2(t_2(n)) \ge \lfloor n/2 \rfloor - \lfloor n/4 \rfloor$ for the involution count $t_2(n) = \#\{\pi \in S_n : \pi^2 = 1\}$, periodicity of $t_2(n) \bmod m$ with period dividing $m$ for odd $m$, and eventual periodicity for even $m$.
2. **Leo Moser and Max Wyman**, *On solutions of $x^d = 1$ in symmetric groups*, [Canadian Journal of Mathematics](https://sites.math.rutgers.edu/~zeilberg/akherim/moser1955.pdf) **7** (1955), 159–168 (DOI: `10.4153/CJM-1955-021-8`). *(Introduction and §2 verified from indexed PDF snippet.)*
3. **Gian-Carlo Rota and Bruce E. Sagan**, *Congruences derived from group action*, European Journal of Combinatorics **1** (1980), 67–76; and **Bruce E. Sagan**, *Congruences via Abelian groups*, Journal of Number Theory **20**(2) (1985), 210–237 (DOI: `10.1016/0022-314X(85)90041-1`; listed on [Bruce Sagan's publication list](https://users.math.msu.edu/users/bsagan/Papers/Old/1list.html)). *(Verified via abstract/bibliographic records; full text not read.)* Uses abelian group actions and Möbius inversion over subgroup lattices to obtain congruences for binomial/multinomial coefficients and Stirling numbers; our Lemma 1 ($C_{p^e}$-conjugation) is in this classical tradition.
4. **M. Grady and M. Newman**, *Some divisibility properties of the subgroup counting function for free products*, Mathematics of Computation **58** (1992), 347–353; and *Residue periodicity in subgroup counting functions*, Contemporary Mathematics **166** (1994), 265–273. *(Verified via citations in Kim–Kim 2010 and [RIMS Kokyuroku 1926](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1926-01.pdf); full text not read.)* Established $v_p(t_p(n)) \ge \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ via generating functions and residue periodicity for $t_d(n)$.
5. **H. Ochiai**, *A $p$-adic property of the Taylor series of $\exp(x + x^p/p)$*, Hokkaido Mathematical Journal **28** (1999), 71–85; **M. Katsurada, Y. Takegahara, and T. Yoshida**, *The number of homomorphisms from a finite abelian group to a symmetric group*, Communications in Algebra **28** (2000), 2271–2290; and **H. Ishihara, H. Ochiai, Y. Takegahara, and T. Yoshida**, *$p$-divisibility of the number of solutions of $x^p = 1$ in a symmetric group*, Annals of Combinatorics **5** (2001), 197–206. *(Verified via Crossref metadata in `PHASE_II_PEER_REVIEW.md` and citations in Kim–Kim 2010 and RIMS Kokyuroku 1926; full texts not read.)*
6. **Dongsu Kim and Jang Soo Kim**, *A combinatorial approach to the power of 2 in the number of involutions*, [Journal of Combinatorial Theory, Series A](https://mathsci.kaist.ac.kr/~dskim/papers/powerof2.pdf) **117**(8) (2010), 1082–1094 (DOI: `10.1016/j.jcta.2009.08.002`). *(Introduction, main theorems, and combinatorial equivalence-class outline verified via PDF snippet and Crossref.)* Gave a combinatorial equivalence-class proof of $v_p(t_p(n)) \ge \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ and Ochiai's exact $v_2(t_2(n))$, and determined the exact minimal period and preperiod of $t_2(n) \bmod m$.
7. **OEIS A060014 & Prior Proof of Saffold's Conjecture:** [OEIS A060014](https://oeis.org/A060014) (conjecture by Isaac Saffold, Dec 1, 2019; recurrence by Alois P. Heinz, Jul 11, 2017; prior proof by Natalia L. Skirrow, Aug 31, 2026 on [OEISWiki](https://oeis.org/wiki/User:Natalia_L._Skirrow/A060014), rev. oldid=1674661, edited Sept 11, 2026, crediting Peter Luschny). *(OEIS A060014 read in full; Skirrow's OEISWiki page verified via search snippets and `CLAUDE_PEER_REVIEW.md`.)*

### Updated Originality Assessment
- **Prior qualitative proof:** Skirrow (Aug 31, 2026) is the first known proof of Saffold's qualitative eventual periodicity conjecture for A060014 (via a finite-state machine on Heinz's recurrence with period bound $m^{m \cdot \text{A056793}(m) + 1}$).
- **Positioning of Strengthened Lemma 3 (Theorem 4.1):** The exponent $\lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ is classical for $t_p(n)$ (Chowla–Herstein–Moore 1951; Grady–Newman 1992; Kim–Kim 2010), and Kim–Kim (2010) also use a combinatorial equivalence-class method. Accordingly, our Strengthened Lemma 3 should be credited as a **weighted extension of this classical bound to $b(n, g) = \sum_{\pi \in S_n} \operatorname{lcm}(g, \operatorname{ord}(\pi))$ (for $p \mid g$) via an analogous equivalence-class and monomial-operator argument**.
- **Novel results for OEIS A060014 (relative to OEIS A060014, Skirrow's wiki page, and the checked literature):**
  1. **Complete determination of the minimal eventual period** for every positive integer $m \ge 1$: $P_{\min}(m) = m/2$ if $m \equiv 2 \pmod 4$ and $P_{\min}(m) = m$ otherwise (Theorem 1.2), proved uniformly for all odd prime powers via the Universal $\Delta^p$ Theorem (Theorem 1.1) with zero exceptional primes.
  2. **Exact minimal preperiod for every power of $2$**: $N_{\min}(2^e) = 4e - 6$ for all $e \ge 2$, together with the exact $2$-adic valuation $v_2(b(n, 2)) = \lfloor (n+2)/4 \rfloor + 1$ for all $n \ge 0$ and $v_2(a(n + 2^e) - a(n)) = \lfloor (n+2)/4 \rfloor + 1$ for all $0 \le n \le 4e - 7$.
  3. **Explicit linear preperiod bound for all odd prime powers**: $N_{\min}(p^e) \le N_1(p^e) = p\big(e - 1 + \lfloor (e-2)/(p-1) \rfloor\big)$ for $e \ge 2$ (and $N_{\min}(p) = 0$).

---

## 6. Verification Evidence (`verify_phase3.py`)

Running `python3 verify_phase3.py` (18.88 s, standard library only) confirms all five Phase III test suites:
- **Test 1:** $S_1(p)$ matches `{3: 2, 5: 0, 7: 5, 11: 6, 13: 4, 17: 16, 19: 7, 23: 8}` (exceptional primes $p \in \{3, 17\}$), and Claude's Theorem C residue $u(S_1(p) - x) \bmod p$ holds across all tested odd prime powers.
- **Test 2:** Universal $\Delta^p$ congruence $(\Delta^p a)(N + p^{e-1}) - (\Delta^p a)(N) \equiv -2 p^{e-1} \pmod{p^e}$ verified for all 11 tested odd prime powers ($3^2..3^6$, $5^2..5^3$, $7^2..7^3$, $11^2$, $13^2$).
- **Test 3:** $f_p(2p) \equiv -2p \pmod{p^2}$ verified by full partition enumeration for $p \in \{3, 5, 7, 11\}$ and via the unique surviving class $(2^p)$ for $p \in \{13, 17, 19, 23, 29\}$.
- **Test 4:** Counterexamples without $p \mid g$ verified ($p = 2, g = 1$ for $n = 2..9$; $p = 3, g = 2$ for $n = 3..8$).
- **Test 5:** Rigorous finite-window determination of $(N_{\min}, P_{\min})$ across all 12 odd prime powers ($3^2..3^6$, $5^2..5^4$, $7^2..7^3$, $11^2$, $13^2$) confirms $P_{\min}(p^e) = p^e$ and $N_1(p^e) - 1 \le N_{\min}(p^e) \le N_1(p^e)$.
