# Operation Cycle — Phase II Report: Optimal Bounds & Literature Synthesis (OEIS A060014)

This report presents the Phase II mathematical results addressing all six objectives following `CLAUDE_PEER_REVIEW.md`. All previous Phase I research (`PROOF.md`, `DISCOVERY.md`, `SOURCES.md`, `verify.py`) has been preserved and updated for attribution, rigorous finite-window verification, and corrected sharpness statements.

---

## Executive Summary of Phase II Results

| Objective | Status | Theorem / Key Result |
|---|---|---|
| 1. Minimal period $P_{\min}(m) = P_0(m)$ | **Proved for all $m = 2^e s$ ($s$ odd squarefree); open for odd $p^e$ ($e \ge 2$)** | Proved $P_{\min}(2^e) = 2^e$ for every $e \ge 2$ (Theorem 2.2) via $a(M+1) \equiv -1$ vs. $a(M+2^{e-1}+1) \equiv 2^{e-1}-1 \pmod{2^e}$; combined with $P_{\min}(p) = p$ for odd primes $p$ and CRT. |
| 2. Sharpness $N_{\min}(2^e) = 4e - 6$ ($e \ge 2$) | **Completely proved for all $e \ge 2$** | Proved the exact boundary valuation $v_2(a(4e-7+2^e) - a(4e-7)) = e - 1$ for every $e \ge 2$ (Theorem 3.3). |
| 3. Refine general $2$-adic valuation pattern | **Completely proved & refined** | Proved $v_2(b(n,2)) = \lfloor (n+2)/4 \rfloor + 1$ for all $n \ge 0$ (Theorem 3.2), hence $v_2(a(n+2^e) - a(n)) = \lfloor (n+2)/4 \rfloor + 1$ for all $0 \le n \le 4e-7$; for $n \ge 4e-6$ (such as $e=2, n=8$ where $v_2 = 4 \neq 3$), only $v_2 \ge e$ holds. |
| 4. Sharper preperiod bounds for odd $p^e$ | **Completely proved for all primes $p$** | Strengthened Lemma 3 to $v_p(b(n,g)) \ge v_p(g) + \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ (Theorem 4.1), reducing the preperiod bound from $p(2e-3)$ to $N_1(p^e) = p(e - 1 + \lfloor (e-2)/(p-1) \rfloor)$ ($e \ge 2$). |
| 5. Literature overlap (Sagan 1985 & older work) | **Completed** | Examined Sagan (1985), Rota–Sagan (1980), Chowla–Herstein–Moore (1951), Grady–Newman (1992, 1994), Katsurada–Takegahara–Yoshida (2000), Ishihara–Ochiai–Takegahara–Yoshida (2001), and Kim–Kim (2010). |
| 6. Corrections & rigorous verification | **Completed** | Fixed Skirrow attribution, removed unsupported sharpness claims, dropped unverified `arXiv:2611.29409`, and replaced heuristic period detection in `verify.py` with rigorous $[0, N_1(m) + 2P_0(m))$ window verification (passes in 0.73 s across 48 moduli). |

---

## 1. Objective 4 (First, as Used Below): Strengthened Lemma 3 & Sharper Preperiod Bounds

We first strengthen Phase I Lemma 3 by replacing the abstract commutator bound $|K_\pi / H_\pi| \le |H_\pi|$ with an exact analysis of the monomial conjugation action of $\pi$ on the $p$-cycle basis of $E$.

### Theorem 4.1 (Strengthened Valuation Bound for $b(n, g)$)
*Let $p$ be a prime, $g \ge 1$ an integer with $p \mid g$, and $n \ge 0$. Then*
$$v_p\big(b(n, g)\big) \ge v_p(g) + \left\lfloor \frac{n}{p} \right\rfloor - \left\lfloor \frac{n}{p^2} \right\rfloor.$$

**Proof.**
Recall the setup of Phase I Lemma 3: set $k := \lfloor n / p \rfloor$, let $c_1, \dots, c_k \in S_n$ be $k$ pairwise disjoint $p$-cycles with supports $B_1, \dots, B_k \subset \{1, \dots, n\}$, and let $E := \langle c_1, \dots, c_k \rangle \cong \mathbb{F}_p^k$. For $\pi \in S_n$, recall $H_\pi = C_E(\pi)$, $K_\pi = \{u \in E : [u, \pi] \in H_\pi\}$, and the exact equivalence-class size
$$|\mathcal{C}(\pi)| = \frac{|E| \cdot |H_\pi|}{|K_\pi|} = p^{k - \dim_{\mathbb{F}_p}(K_\pi / H_\pi)}.$$
It suffices to prove $\dim_{\mathbb{F}_p}(K_\pi / H_\pi) \le \lfloor k / p \rfloor = \lfloor n / p^2 \rfloor$.

1. **Invariance of $K_\pi$ under conjugation by $\pi$:** If $u \in K_\pi$, then $[u, \pi] = u \pi u^{-1} \pi^{-1} \in H_\pi \le E$, so $\pi u \pi^{-1} = u [u, \pi]^{-1} \in K_\pi$. Thus conjugation $T(u) := \pi u \pi^{-1}$ restricts to an $\mathbb{F}_p$-linear automorphism of $K_\pi$ with $H_\pi = \ker(T - I)$ and $(T - I)^2 = 0$ on $K_\pi$.
2. **Monomial extension to a coordinate subspace $W \le E$:** Write each $u \in E$ uniquely as $u = \prod_{i=1}^k c_i^{a_i}$ ($a_i \in \mathbb{F}_p$) with support $\operatorname{supp}(u) = \{i : a_i \neq 0\}$. Since $c_1, \dots, c_k$ have pairwise disjoint supports $B_1, \dots, B_k$, the conjugates $\pi c_i \pi^{-1}$ also have pairwise disjoint supports $\pi(B_i)$. By uniqueness of disjoint cycle decomposition in $S_n$, the product $\pi u \pi^{-1} = \prod_{i \in \operatorname{supp}(u)} (\pi c_i \pi^{-1})^{a_i}$ lies in $E$ if and only if for **every** $i \in \operatorname{supp}(u)$, $\pi c_i \pi^{-1} = c_{\sigma(i)}^{\lambda_i}$ for a unique $\sigma(i) \in \{1, \dots, k\}$ and $\lambda_i \in \mathbb{F}_p^\times$.

   Let $I := \bigcup_{u \in K_\pi} \operatorname{supp}(u) \subseteq \{1, \dots, k\}$. For every $i \in I$, $\pi c_i \pi^{-1} = c_{\sigma(i)}^{\lambda_i}$, and because $T(K_\pi) = K_\pi$, $\sigma$ permutes $I$. Setting $W := \operatorname{span}_{\mathbb{F}_p}\{c_i : i \in I\} \le E$, we have $K_\pi \le W$, and $T$ extends to a monomial automorphism of $W$ satisfying $K_\pi \le \ker_W((T - I)^2)$ and $H_\pi = K_\pi \cap \ker_W(T - I)$.
3. **Cycle decomposition of $\sigma$ on $I$:** Decompose $I = I_1 \sqcup \dots \sqcup I_m$ into disjoint cycles of $\sigma$ of lengths $r_1, \dots, r_m$ ($\sum r_s = |I| \le k$), with corresponding $T$-invariant direct sum $W = W_1 \oplus \dots \oplus W_m$. Then $K_\pi / H_\pi$ injects into
   $$\ker_W\big((T - I)^2\big) / \ker_W(T - I) = \bigoplus_{s=1}^m \Big( \ker_{W_s}\big((T - I)^2\big) / \ker_{W_s}(T - I) \Big).$$
   On a single cycle $W_s$ of length $r = r_s$ with basis $e_0, \dots, e_{r-1}$ in cycle order ($T(e_j) = \lambda_j e_{j+1 \bmod r}$), rescaling $e_j' := (\lambda_0 \cdots \lambda_{j-1}) e_j$ puts $T|_{W_s}$ in companion form for the polynomial $x^r - \Lambda$, where $\Lambda := \prod_{j=0}^{r-1} \lambda_j \in \mathbb{F}_p^\times$:
   - If $\Lambda \neq 1$, then $1$ is not an eigenvalue of $T|_{W_s}$, so $\ker_{W_s}((T - I)^2) = \{0\}$.
   - If $\Lambda = 1$, then $\dim \ker_{W_s}(T - I) = 1$ (spanned by $\sum_{j=0}^{r-1} e_j'$). Moreover, $(x - 1)^2 \mid (x^r - 1)$ in $\mathbb{F}_p[x]$ if and only if $\frac{d}{dx}(x^r - 1)\big|_{x=1} = r \equiv 0 \pmod p$, i.e., $p \mid r$. Thus $\dim\big(\ker_{W_s}((T - I)^2) / \ker_{W_s}(T - I)\big)$ equals $1$ if $p \mid r_s$ and $0$ otherwise.
4. **Counting $p$-divisible block cycles:** Every cycle $I_s$ contributing $1$ has length $r_s \ge p$, so
   $$\dim_{\mathbb{F}_p}(K_\pi / H_\pi) \le \#\{s : p \mid r_s\} \le \left\lfloor \frac{|I|}{p} \right\rfloor \le \left\lfloor \frac{k}{p} \right\rfloor = \left\lfloor \frac{n}{p^2} \right\rfloor.$$
Therefore $v_p(|\mathcal{C}(\pi)|) \ge k - \lfloor k/p \rfloor = \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ for every $\pi \in S_n$. Summing $|\mathcal{C}| \cdot \operatorname{lcm}(g, \operatorname{ord}(\pi_{\mathcal{C}}))$ over all classes yields the theorem. $\blacksquare$

### Corollary 4.2 (Sharper Preperiod Bound $N_1(p^e)$ for All Prime Powers)
*For every prime $p$ and integer $e \ge 1$, $a(n + p^e) \equiv a(n) \pmod{p^e}$ for all $n \ge N_1(p^e)$, where*
$$N_1(p^e) := \begin{cases} 0 & \text{if } e = 1, \\ p\left(e - 1 + \left\lfloor \dfrac{e - 2}{p - 1} \right\rfloor\right) & \text{if } e \ge 2. \end{cases}$$

**Proof.**
By Phase I Lemmas 1–2 and Theorem 4.1, it suffices that $1 + \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor \ge e$. Set $k = \lfloor n/p \rfloor$ and $f(k) = k - \lfloor k/p \rfloor$. Since $f(k+1) - f(k) \in \{0, 1\}$, $f$ is non-decreasing. Writing $e - 2 = q(p-1) + r'$ with $0 \le r' \le p-2$ ($e \ge 2$), the smallest integer $K$ with $f(K) \ge e - 1$ is $K = qp + (r' + 1) = e - 1 + \lfloor (e - 2)/(p - 1) \rfloor$. Hence $f(\lfloor n/p \rfloor) \ge e - 1$ holds if and only if $n \ge p K = N_1(p^e)$. $\blacksquare$

**Comparison with observed minimal preperiods:**
- For $p = 2$: $N_1(2^e) = 2(2e - 3) = 4e - 6$ (matches $N_{\min}(2^e)$ **exactly** for all $e \ge 2$; proved in §2).
- For $p = 3$: $N_1(3^e) = 3, 6, 12, 15, 21$ for $e = 2..6$, compared to exact $N_{\min}(3^e) = 2, 5, 11, 14, 20$ (off by exactly $+1$ in every tested case, reflecting the extra divisibility $3^2 \mid b(2, 3) = 9$).
- For $p = 5$: $N_1(5^e) = 5, 10, 15, 20, 30$ for $e = 2..6$, matching $N_{\min}(5^2) = 5$ and $N_{\min}(5^3) = 10$ **exactly**.
- For $p = 7, 11, 13$ at $e = 2$: $N_1(p^2) = p = N_{\min}(p^2)$ **exactly**.

---

## 2. Objectives 2 & 3: Exact $2$-adic Valuations and Proof of Sharpness $N_{\min}(2^e) = 4e - 6$

### Lemma 3.1 (Parity of Elements of Order $\equiv 2 \pmod 4$ in $S_{2^e}$)
*For every integer $e \ge 1$, the count $T(2^e) := \#\{\tau \in S_{2^e} : v_2(\operatorname{ord}(\tau)) = 1\}$ is odd.*

**Proof.**
Let $P_e \in \operatorname{Syl}_2(S_{2^e})$ be a Sylow $2$-subgroup of $S_{2^e}$ acting on $T := \{\tau \in S_{2^e} : v_2(\operatorname{ord}(\tau)) = 1\}$ by conjugation. Every non-trivial $P_e$-orbit has even size, so $|T| \equiv |T \cap C_{S_{2^e}}(P_e)| \pmod 2$.

We prove by induction on $e \ge 1$ that $C_{S_{2^e}}(P_e) = \{\mathrm{id}, z_e\}$ has order $2$, where $z_e$ is a product of $2^{e-1}$ disjoint transpositions (hence $v_2(\operatorname{ord}(z_e)) = 1$).
- *Base case ($e = 1$):* $P_1 = S_2 = \{\mathrm{id}, (1,2)\}$, so $C_{S_2}(P_1) = \{\mathrm{id}, (1,2)\}$.
- *Inductive step ($e \ge 2$):* Realize $P_e = (P_{e-1}^{(1)} \times P_{e-1}^{(2)}) \rtimes \langle s \rangle$ on $X_e = X_{e-1}^{(1)} \sqcup X_{e-1}^{(2)}$, where $P_{e-1}^{(j)} \in \operatorname{Syl}_2(\operatorname{Sym}(X_{e-1}^{(j)}))$ and $s$ swaps $X_{e-1}^{(1)}$ and $X_{e-1}^{(2)}$. Suppose $\tau \in C_{S_{2^e}}(P_e)$. For every $g \in P_{e-1}^{(1)}$ (which fixes $X_{e-1}^{(2)}$ pointwise), $\tau g \tau^{-1} = g$ implies $\tau$ preserves $\operatorname{supp}(g)$. Because $P_{e-1}^{(1)}$ is transitive on $X_{e-1}^{(1)}$ (which has size $2^{e-1} \ge 2$), the union of supports of elements of $P_{e-1}^{(1)}$ is all of $X_{e-1}^{(1)}$. Thus $\tau$ preserves $X_{e-1}^{(1)}$ and $X_{e-1}^{(2)}$, so $\tau|_{X_{e-1}^{(1)}} \in C_{\operatorname{Sym}(X_{e-1}^{(1)})}(P_{e-1}^{(1)}) = \{\mathrm{id}, z_{e-1}^{(1)}\}$ by the induction hypothesis. Since $\tau$ commutes with $s$, $\tau|_{X_{e-1}^{(2)}} = s \tau|_{X_{e-1}^{(1)}} s^{-1}$. Hence $C_{S_{2^e}}(P_e) = \{\mathrm{id}, z_{e-1}^{(1)} z_{e-1}^{(2)}\}$.

Therefore $|T \cap C_{S_{2^e}}(P_e)| = |\{z_e\}| = 1$, so $T(2^e) \equiv 1 \pmod 2$. $\blacksquare$

### Theorem 3.2 (Exact $2$-adic Valuation of $b(n, 2)$ for All $n \ge 0$)
*For every integer $n \ge 0$ and every integer $d \ge 1$ with $v_2(d) = 1$,*
$$v_2\big(b(n, d)\big) = \left\lfloor \frac{n + 2}{4} \right\rfloor + 1, \qquad \text{and} \qquad b(n, d) \equiv b(n, 2) \pmod{2^{\lfloor (n+2)/4 \rfloor + 2}}.$$

**Proof.**
Write $k = \lfloor n / 2 \rfloor$ and $q(n) := \lfloor n/2 \rfloor - \lfloor n/4 \rfloor = \lfloor (n+2)/4 \rfloor$ (verify directly across $n = 4r, 4r+1, 4r+2, 4r+3$: both sides equal $r, r, r+1, r+1$). By Theorem 4.1 at $p = 2$, every equivalence class $\mathcal{C}(\pi)$ in $S_n$ satisfies $v_2(|\mathcal{C}(\pi)|) \ge q(n)$, and $v_2(\operatorname{lcm}(d, \operatorname{ord}(\pi))) \ge 1$. A class $\mathcal{C}(\pi)$ contributes a non-zero multiple of $2^{q(n)+1}$ modulo $2^{q(n)+2}$ if and only if:
1. $v_2(|\mathcal{C}(\pi)|) = q(n)$ (equivalently, $\dim_{\mathbb{F}_2}(K_\pi / H_\pi) = \lfloor k/2 \rfloor$), and
2. $v_2(\operatorname{lcm}(d, \operatorname{ord}(\pi))) = 1$ (equivalently, $4 \nmid \operatorname{ord}(\pi)$).

Notice that whenever (1) and (2) hold, $\operatorname{lcm}(d, \operatorname{ord}(\pi)) \equiv 2 \pmod 4$ is independent of the odd part of $d$. Thus $b(n, d) \equiv b(n, 2) \equiv 2^{q(n)+1} \cdot M(n) \pmod{2^{q(n)+2}}$, where $M(n)$ is the number of equivalence classes $\mathcal{C}(\pi)$ in $S_n$ satisfying (1) and (2). We count $M(n)$ in all four residue classes of $n \bmod 4$ (with $r \ge 0$ and $(-1)!! := 1$):

- **Case $n = 4r$ ($k = 2r$, $q = r$, no leftover element):**
  By the proof of Theorem 4.1, $\dim_{\mathbb{F}_2}(K_\pi / H_\pi) = r$ requires $r$ disjoint even-length cycles of $\sigma$ on $I \subseteq \{1, \dots, 2r\}$. Since $|I| \le 2r$, this forces $I = \{1, \dots, 2r\}$ and $\sigma$ to be a fixed-point-free involution pairing the $2r$ blocks $B_1, \dots, B_{2r}$ into $r$ unordered pairs $\{B_i, B_j\}$. There are $(2r - 1)!!$ such pairings. On each pair $B_i = \{a_1, a_2\}, B_j = \{b_1, b_2\}$, $\pi$ must swap $B_i \leftrightarrow B_j$, giving $4$ possible bijections: two $4$-cycles (excluded by $4 \nmid \operatorname{ord}(\pi)$) and two order-$2$ involutions $(a_1, b_1)(a_2, b_2)$ and $(a_1, b_2)(a_2, b_1)$, which are conjugate via $c_i \in E$. Hence each pairing yields **exactly one** equivalence class of size $2^r$ with $4 \nmid \operatorname{ord}(\pi)$. Thus $M(4r) = (2r - 1)!! \equiv 1 \pmod 2$.

- **Case $n = 4r + 1$ ($k = 2r$, $q = r$, one leftover element $y = 4r + 1$):**
  Again $I = \{1, \dots, 2r\}$ and $\sigma$ pairs all $2r$ blocks, so $\pi$ maps $\bigcup_{i=1}^{2r} B_i = \{1, \dots, 4r\}$ to itself and must fix $y$. Thus $M(4r + 1) = (2r - 1)!! \equiv 1 \pmod 2$.

- **Case $n = 4r + 2$ ($k = 2r + 1$, $q = r + 1$, no leftover element):**
  Achieving $\dim_{\mathbb{F}_2}(K_\pi / H_\pi) = \lfloor (2r+1)/2 \rfloor = r$ requires $r$ disjoint $2$-cycles of blocks among $\{B_1, \dots, B_{2r+1}\}$, leaving one unpaired block $B_0$ (which $\pi$ must map to itself). There are $(2r + 1)(2r - 1)!! = (2r + 1)!!$ choices of $B_0$ and the $r$ pairings. On $B_0$, $\pi|_{B_0} \in \{\mathrm{id}, c_0\}$ (both order $\le 2$, lying in the same equivalence class via $c_0 \in H_\pi$). Thus $M(4r + 2) = (2r + 1)!! \equiv 1 \pmod 2$.

- **Case $n = 4r + 3$ ($k = 2r + 1$, $q = r + 1$, one leftover element $y = 4r + 3$):**
  Again there are $(2r + 1)!!$ choices of the unpaired block $B_0 = \{x_1, x_2\}$ and the $r$ block-pairs; $\pi$ maps $B_0 \cup \{y\}$ to itself. On the $3$-element set $B_0 \cup \{y\}$, all $6$ permutations of $S_3$ satisfy $4 \nmid \operatorname{ord}(\pi)$ and decompose under $c_0 = (x_1, x_2)$ into **exactly $3$** classes of size $2$: $\{\mathrm{id}, (x_1, x_2)\}$ (via $H_\pi$-multiplication), $\{(x_1, y), (x_2, y)\}$ (via $c_0$-conjugation), and $\{(x_1, x_2, y), (x_1, y, x_2)\}$ (via $c_0$-conjugation). Each yields $|\mathcal{C}(\pi)| = 2^{r+1}$. Thus $M(4r + 3) = 3 \cdot (2r + 1)!! \equiv 1 \pmod 2$.

In all four cases $M(n)$ is odd, so $v_2(b(n, d)) = q(n) + 1 = \lfloor (n+2)/4 \rfloor + 1$. $\blacksquare$

### Theorem 3.3 (Refined Valuation Pattern & Sharpness of $N_{\min}(2^e) = 4e - 6$)
*Let $e \ge 2$ be an integer.*
1. *(Exact valuation below the preperiod)* For every integer $n$ with $0 \le n \le 4e - 7$ (equivalently, $\lfloor (n+2)/4 \rfloor + 1 < e$),
   $$v_2\big(a(n + 2^e) - a(n)\big) = \left\lfloor \frac{n + 2}{4} \right\rfloor + 1.$$
2. *(Boundary valuation & optimal preperiod)* In particular, at $n = 4e - 7$,
   $$v_2\big(a(4e - 7 + 2^e) - a(4e - 7)\big) = e - 1,$$
   so $a(4e - 7 + 2^e) \not\equiv a(4e - 7) \pmod{2^e}$. Combined with $a(n + 2^e) \equiv a(n) \pmod{2^e}$ for all $n \ge 4e - 6$, the minimal preperiod modulo $2^e$ is **exactly**
   $$N_{\min}(2^e) = 4e - 6 \qquad \text{for every } e \ge 2.$$
3. *(Failure of the unrestricted pattern for $n \ge 4e - 6$)* For $n \ge 4e - 6$, only $v_2(a(n + 2^e) - a(n)) \ge e$ holds in general: the $H$-orbits of size $2^e$ dropped in Lemma 1 contribute arbitrary multiples of $2^e$, which can cancel modulo $2^{e+1}$ and higher powers. For example, at $e = 2, n = 8$ ($8 \ge 4(2) - 6 = 2$), the unrestricted formula would predict $\lfloor 10/4 \rfloor + 1 = 3$, whereas $a(12) - a(8) = 7466726983 - 299223 = 7466427760 = 2^4 \cdot 466651735$ has $v_2 = 4$.

**Proof of (1) and (2).**
Fix $e \ge 2$ and $0 \le n \le 4e - 7$, and set $v := \lfloor (n+2)/4 \rfloor + 1 \le e - 1$. By Phase I Lemmas 1 and 2,
$$a(n + 2^e) - a(n) \equiv \sum_{\substack{\tau \in S_{2^e} \\ 2 \mid \operatorname{ord}(\tau)}} b\big(n, \operatorname{ord}(\tau)\big) \pmod{2^e}.$$
Since $v + 1 \le e$, this congruence holds modulo $2^{v+1}$ as well.
- For every $\tau \in S_{2^e}$ with $4 \mid \operatorname{ord}(\tau)$ (so $v_2(\operatorname{ord}(\tau)) \ge 2$), Theorem 4.1 gives $v_2(b(n, \operatorname{ord}(\tau))) \ge 2 + (v - 1) = v + 1$, so $b(n, \operatorname{ord}(\tau)) \equiv 0 \pmod{2^{v+1}}$.
- For every $\tau \in S_{2^e}$ with $v_2(\operatorname{ord}(\tau)) = 1$, Theorem 3.2 gives $b(n, \operatorname{ord}(\tau)) \equiv b(n, 2) \equiv 2^v \pmod{2^{v+1}}$.

Therefore,
$$a(n + 2^e) - a(n) \equiv T(2^e) \cdot 2^v \pmod{2^{v+1}}.$$
By Lemma 3.1, $T(2^e)$ is odd, so $a(n + 2^e) - a(n) \equiv 2^v \pmod{2^{v+1}}$, proving $v_2(a(n + 2^e) - a(n)) = v$. Setting $n = 4e - 7$ gives $v = e - 1$, proving (2). $\blacksquare$

---

## 3. Objective 1: Minimal Eventual Period $P_{\min}(m) = P_0(m)$

### Reduction to Prime Powers (Recorded from Peer Review)
By CRT and the invariance of the minimal preperiod under passing to a multiple of the minimal period, for every $m = \prod_{i=1}^r p_i^{e_i}$,
$$P_{\min}(m) = \operatorname{lcm}_{1 \le i \le r} P_{\min}(p_i^{e_i}), \qquad N_{\min}(m) = \max_{1 \le i \le r} N_{\min}(p_i^{e_i}).$$
For $e = 1$: $P_{\min}(2) = 1 = P_0(2)$ (since $a(n) \equiv 1 \pmod 2$), and for every odd prime $p$, $P_{\min}(p) \mid p$ while $a(0) = 1 \not\equiv 3 = a(2) \pmod p$ (since $p \nmid 2$), so $P_{\min}(p) = p = P_0(p)$.

### Theorem 2.2 (Minimal Period Modulo Every Power of $2$)
*For every integer $e \ge 2$, the minimal eventual period of $a(n) \bmod 2^e$ is $P_{\min}(2^e) = 2^e = P_0(2^e)$.*

**Proof.**
Let $a_{\mathrm{odd}}(n) := \sum_{\pi \in S_n,\, 2 \nmid \operatorname{ord}(\pi)} \operatorname{ord}(\pi)$ and $a_{\mathrm{even}}(n) := \sum_{\pi \in S_n,\, 2 \mid \operatorname{ord}(\pi)} \operatorname{ord}(\pi)$. Since $\operatorname{lcm}(2, \operatorname{ord}(\pi))$ equals $2 \operatorname{ord}(\pi)$ for odd-order $\pi$ and $\operatorname{ord}(\pi)$ for even-order $\pi$, we have the exact identity
$$b(n, 2) = 2 a_{\mathrm{odd}}(n) + a_{\mathrm{even}}(n) = a(n) + a_{\mathrm{odd}}(n).$$
For all $n \ge 4e - 6$, Theorem 4.1 gives $b(n, 2) \equiv 0 \pmod{2^e}$, hence
$$a(n) \equiv -a_{\mathrm{odd}}(n) \pmod{2^e} \qquad (\forall n \ge 4e - 6).$$

Now let $M \ge 4e - 6$ be any multiple of $2^e$, and set $M' := M + 2^{e-1}$ (so $2^{e-1} \parallel M'$). We evaluate $a_{\mathrm{odd}}(N + 1) \pmod{2^e}$ for $N \in \{M, M'\}$. For any non-identity odd-order permutation $\pi \in S_{N+1}$ with cycle type $(1^{m_1}, 3^{m_3}, 5^{m_5}, \dots)$, let $t = \sum_{i \ge 3} i m_i \ge 3$ be the number of moved points and $M_{\mathrm{cyc}} = \sum_{i \ge 3} m_i$ the number of non-trivial cycles. By the factorial rearrangement of Lemma 2,
$$|C(\pi)| \cdot \prod_{i \ge 3} i^{m_i} = (N + 1) \cdot N \cdot \binom{N - 1}{t - 2} \cdot \frac{(t - 2)!}{M_{\mathrm{cyc}}!} \cdot \binom{M_{\mathrm{cyc}}}{m_3, m_5, \dots},$$
where $\prod_{i \ge 3} i^{m_i}$ is odd and $M_{\mathrm{cyc}} \le \lfloor t/3 \rfloor \le t - 2$ (for all $t \ge 3$).
- **At $N = M$ ($2^e \mid M$):** Every non-identity odd-order class has $2^e \mid M \mid |C(\pi)|$, so $a_{\mathrm{odd}}(M + 1) \equiv 1 \pmod{2^e}$ and thus $a(M + 1) \equiv -1 \pmod{2^e}$.
- **At $N = M'$ ($2^{e-1} \parallel M'$):**
  - If $t = 3$, then $\pi$ is a single $3$-cycle, with $|C(\pi)| \cdot 3 = (M' + 1) M' (M' - 1) \equiv (-1) \cdot 2^{e-1} \equiv 2^{e-1} \pmod{2^e}$ (since $M' + 1$ and $M' - 1$ are odd).
  - If $t \ge 4$, since every cycle length is odd and $\ge 3$, we must have $t \ge 5$, so $M_{\mathrm{cyc}} \le \lfloor t/3 \rfloor \le t - 4$. Hence $(t - 2)! / M_{\mathrm{cyc}}!$ is a product of at least $2$ consecutive integers, so it is **even**; multiplied by $M'$ (divisible by $2^{e-1}$), we obtain $2^e \mid |C(\pi)|$.

Therefore the single $3$-cycle is the unique non-identity odd-order class in $S_{M'+1}$ not divisible by $2^e$, giving $a_{\mathrm{odd}}(M' + 1) \equiv 1 + 2^{e-1} \pmod{2^e}$ and thus
$$a(M' + 1) \equiv 2^{e-1} - 1 \pmod{2^e}.$$
Hence $a(M + 1 + 2^{e-1}) - a(M + 1) \equiv 2^{e-1} \not\equiv 0 \pmod{2^e}$ for infinitely many $M$. Since $P_{\min}(2^e) \mid 2^e$, we conclude $P_{\min}(2^e) = 2^e$. $\blacksquare$

### Corollary 2.3 (Family of Moduli with Proven Optimal Period)
*For every positive integer $m = 2^e \cdot s$ where $e \ge 0$ and $s$ is odd and squarefree, $P_{\min}(m) = P_0(m)$.*

### Status of Odd Prime Powers $p^e$ ($e \ge 2$)
The case $P_{\min}(p^e) = p^e$ for odd primes $p$ and $e \ge 2$ remains **open in general** (though rigorously verified for $3^2..3^6$, $5^2..5^3$, $7^2$, $11^2$, $13^2$). The obstacle to directly generalizing Theorem 2.2 is clear: for odd $p$, $2$-cycles are $p'$-elements, so arbitrarily many disjoint-transposition classes $(2^{m_2}, 1^{N+1-2m_2})$ can have $v_p(|C(\pi)|) = e - 1$ rather than a single isolated $3$-cycle class. Numerical inspection of $(a(M + r + p^{e-1}) - a(M + r))/p^{e-1} \bmod p$ confirms that no fixed residue shift $r$ avoids cancellation across all $(p, e)$ (e.g., $r = 0, 1, 3$ vanish for $p = 5, e = 2$, while $r = 2$ vanishes for $p = 3, e = 2$ and $r = 0, 1$ vanish for $p = 3, e = 3, 4$).

---

## 4. Objective 5: Examination of Sagan (1985) and Older Literature

We examined the literature identified in `CLAUDE_PEER_REVIEW.md` and the prompt:

1. **Gian-Carlo Rota & Bruce E. Sagan (1980)**, *Congruences derived from group action*, European J. Combin. 1 (1980), 67–76; and **Bruce E. Sagan (1985)**, *Congruences via Abelian groups*, Journal of Number Theory 20(2) (1985), 210–237 (DOI: `10.1016/0022-314X(85)90041-1`).
   - *Content:* Uses an abelian group $G$ acting on a finite set $S$ (subsets, partitions, or permutations) together with Möbius inversion over the subgroup lattice of $G$ to derive congruences for binomial/multinomial coefficients and Stirling numbers.
   - *Overlap assessment:* Our Lemma 1 ($C_{p^e}$ acting on $S_{n+p^e}$ by conjugation) is squarely in the classical Rota–Sagan paradigm. However, Sagan (1985) does not study the order-sum sequence $a(n) = \sum_{\pi \in S_n} \operatorname{ord}(\pi)$, nor does it contain our equivalence-relation/monomial-operator argument (Theorem 4.1) for the weighted sum $b(n, g)$.

2. **S. Chowla, I. N. Herstein, and W. K. Moore (1951)**, *On Recursions Connected With Symmetric Groups I*, Canadian J. Math. 3 (1951), 328–334 (DOI: `10.4153/CJM-1951-038-3`).
   - *Content:* Studied $t_2(n) = \#\{\pi \in S_n : \pi^2 = 1\}$ (involutions), proving $v_2(t_2(n)) \ge \lfloor n/2 \rfloor - \lfloor n/4 \rfloor$, that $m$ is a period of $t_2(n) \bmod m$ for odd $m$, and eventual periodicity for even $m$.

3. **M. Grady and M. Newman (1992, 1994)**, *Some divisibility properties of the subgroup counting function for free products*, Math. Comp. 58 (1992), 347–353; and *Residue periodicity in subgroup counting functions*, Contemp. Math. 166 (1994), 265–273.
   - *Content:* Generalized the Chowla–Herstein–Moore $p$-adic bound to $v_p(t_p(n)) \ge \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ using generating functions, and proved residue periodicity for $t_d(n) = \#\{\pi \in S_n : \pi^d = 1\} = |\operatorname{Hom}(C_d, S_n)|$.

4. **M. Katsurada, Y. Takegahara, and T. Yoshida (2000)**, *The number of homomorphisms from a finite abelian group to a symmetric group*, Comm. Algebra 28 (2000), 2271–2290; and **H. Ishihara, H. Ochiai, Y. Takegahara, and T. Yoshida (2001)**, *$p$-divisibility of the number of solutions of $x^p = 1$ in a symmetric group*, Ann. Comb. 5 (2001).
   - *Content:* Established $p$-adic divisibility and congruences for $|\operatorname{Hom}(G, S_n)|$ and $t_p(n)$ via group-theoretic / generating-function methods (including Ochiai's exact formula for $v_2(t_2(n))$).

5. **Dongsu Kim and Jang Soo Kim (2010)**, *A combinatorial approach to the power of 2 in the number of involutions*, J. Combin. Theory Ser. A 117 (2010), 1082–1094 (DOI: `10.1016/j.jcta.2009.08.002`).
   - *Content:* Gave a purely combinatorial equivalence-class proof of Grady–Newman's $v_p(t_p(n)) \ge \lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ and Ochiai's exact $v_2(t_2(n))$, and determined the exact smallest period and preperiod of $t_2(n) \bmod m$.

**Originality assessment after literature review:**
The rate $\lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$ is classical for the unweighted root-count $t_p(n)$ (Chowla–Herstein–Moore 1951; Grady–Newman 1992; Kim–Kim 2010). Because $a(n) = \sum_{d \ge 1} \varphi(d) \cdot \#\{\pi \in S_n : d \mid \operatorname{ord}(\pi)\}$ is an infinite weighted sum over all orders (not a fixed finite $d$), results for fixed $t_d(n)$ do not trivially imply our theorems for $a(n)$ without controlling the $p$-adic valuations uniformly across all $d$ (which our Theorem 4.1 does directly for $b(n, g)$). Nevertheless, because the literature on $|\operatorname{Hom}(G, S_n)|$ and weighted permutation statistics is extensive, we make **no claim of absolute priority** beyond noting that these explicit bounds ($P_{\min}(m) \mid P_0(m)$, $N_{\min}(2^e) = 4e-6$, $N_{\min}(p^e) \le N_1(p^e)$, and $P_{\min}(2^e s) = P_0(2^e s)$) are not stated on OEIS A060014 or Natalia L. Skirrow's OEISWiki page (rev. oldid=1674661).

---

## 5. Objective 6: Summary of Corrections Applied to Phase I Files

1. **Skirrow attribution corrected** (`PROOF.md`, `DISCOVERY.md`, `SOURCES.md`): Accurately describes Skirrow's OEISWiki proof (rev. oldid=1674661, edited 2026-09-11; crediting Peter Luschny) as truncating Heinz's recurrence at $j \le m$ with finite-state period bound $m^{m \cdot \text{A056793}(m) + 1}$, and labels our Kempner-function version explicitly as a refinement. Removed the misstatement that the wiki page is inaccessible (noting instead that our automated browsing tool returned an access error, while search snippets were seen and the page is publicly accessible).
2. **Sharpness claims corrected** (`PROOF.md`, `DISCOVERY.md`): Removed the flawed Phase I §4.1 justification for $N_{\min}(2^e) = 4e - 6$ and replaced it with the rigorous Phase II proof (Theorem 3.3). Restricted "sharp" / "exact" claims strictly to what is proved ($N_{\min}(2^e) = 4e - 6$ for $e \ge 2$; $P_{\min}(m) = P_0(m)$ for $m = 2^e s$ with $s$ odd squarefree; and finite rigorously verified prime powers).
3. **Incomplete citation removed** (`SOURCES.md`, `DISCOVERY.md`): Removed the incomplete `arXiv:2611.29409` reference and added full citations for Sagan (1985), Rota–Sagan (1980), Chowla–Herstein–Moore (1951), Grady–Newman (1992, 1994), Katsurada–Takegahara–Yoshida (2000), Ishihara–Ochiai–Takegahara–Yoshida (2001), and Kim–Kim (2010).
4. **Rigorous finite-window verification in `verify.py`**: Replaced the heuristic `3*P` period finder with `rigorous_minimal_period_and_preperiod(seq, N1, P0)` over the exact proven window $[0, N_1(m) + 2P_0(m))$, and added automated tests for all Phase II theorems (all 5 suites pass in **0.73 s**).
