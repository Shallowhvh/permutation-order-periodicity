# Proof of Eventual Periodicity and Explicit Bounds for OEIS A060014 Modulo $m$

## 1. Statement of the Main Theorem

For each integer $n \ge 0$, let $S_n$ denote the symmetric group on $\{1, 2, \dots, n\}$ (with $S_0 = \{\mathrm{id}\}$), and for $\pi \in S_n$ let $\operatorname{ord}(\pi)$ denote its group-theoretic order (the least common multiple of the lengths of its disjoint cycles, with $\operatorname{ord}(\mathrm{id}) = 1$). Define
$$a(n) := \sum_{\pi \in S_n} \operatorname{ord}(\pi) \qquad (n \ge 0),$$
which is [OEIS A060014](https://oeis.org/A060014) ($a(0) = 1, a(1) = 1, a(2) = 3, a(3) = 13, a(4) = 67, \dots$).

More generally, for any integer $n \ge 0$ and any positive integer $g \ge 1$, define
$$b(n, g) := \sum_{\pi \in S_n} \operatorname{lcm}\big(g, \operatorname{ord}(\pi)\big),$$
so that $a(n) = b(n, 1)$ and $b(0, g) = g$.

**Theorem 1 (Main Theorem).**
1. *(Prime-power moduli)* Let $p$ be a prime and $e \ge 1$ an integer. Define
   $$N_0(p^e) := \begin{cases} 0 & \text{if } e = 1, \\ p(2e - 3) & \text{if } e \ge 2. \end{cases}$$
   Then for every integer $n \ge N_0(p^e)$,
   $$a(n + p^e) \equiv a(n) \pmod{p^e}.$$
   Moreover, for $p^e = 2$, $a(n) \equiv 1 \pmod{2}$ for every $n \ge 0$ (period $1$, preperiod $0$).
2. *(General moduli)* Let $m \ge 1$ be any integer with prime-power factorization $m = \prod_{i=1}^r p_i^{e_i}$. Define
   $$P_0(m) := \begin{cases} m/2 & \text{if } m \equiv 2 \pmod{4}, \\ m & \text{otherwise}, \end{cases} \qquad N_0(m) := \max_{1 \le i \le r} N_0(p_i^{e_i})$$
   (with $N_0(1) = 0$). Then for every integer $n \ge N_0(m)$,
   $$a\big(n + P_0(m)\big) \equiv a(n) \pmod{m}.$$
   In particular, $a(n) \bmod m$ is eventually periodic for every $m \ge 1$, with minimal period $P_{\min}(m) \mid P_0(m)$ and minimal preperiod $N_{\min}(m) \le N_0(m)$.

---

## 2. Three Elementary Lemmas

The proof of Theorem 1 rests on three self-contained lemmas in finite group theory and elementary combinatorics.

### Lemma 1 (Reduction to $S_n \times S_{p^e}$ via Conjugation by a $p^e$-Cycle)

*For every prime $p$, every integer $e \ge 1$, and every integer $n \ge 0$,*
$$a(n + p^e) \equiv a(n) + \sum_{\tau \in S_{p^e} \setminus \{\mathrm{id}\}} b\big(n, \operatorname{ord}(\tau)\big) \pmod{p^e}.$$

**Proof.**
Partition $\{1, 2, \dots, n + p^e\}$ into $A := \{1, \dots, n\}$ and $B := \{n+1, \dots, n+p^e\}$, and identify $\operatorname{Sym}(A) \times \operatorname{Sym}(B)$ with $S_n \times S_{p^e} \le S_{n+p^e}$. Let
$$g := (n+1,\; n+2,\; \dots,\; n+p^e) \in \operatorname{Sym}(B) \le S_{n+p^e}$$
be a $p^e$-cycle on $B$, and let $H := \langle g \rangle \cong C_{p^e}$ act on $S_{n+p^e}$ by conjugation: $h \cdot \pi := h \pi h^{-1}$.

1. Since conjugation preserves permutation order, $\operatorname{ord}(\pi)$ is constant on every $H$-orbit $\mathcal{O} \subset S_{n+p^e}$.
2. Because $H$ is a cyclic group of order $p^e$, every $H$-orbit has size dividing $p^e$. Any orbit $\mathcal{O}$ of size $p^e$ contributes $p^e \cdot \operatorname{ord}(\pi) \equiv 0 \pmod{p^e}$ to $a(n + p^e)$.
3. Suppose $\pi \in S_{n+p^e}$ has an $H$-orbit of size strictly less than $p^e$. Then its stabilizer $\operatorname{Stab}_H(\pi)$ is a nontrivial subgroup of the cyclic $p$-group $H \cong C_{p^e}$. Every nontrivial subgroup of $C_{p^e}$ contains the unique subgroup of order $p$, namely $\langle g^{p^{e-1}} \rangle$. Hence $\pi$ commutes with $g^{p^{e-1}}$.
4. Because $g$ is a single $p^e$-cycle on $B$, the power $g^{p^{e-1}}$ is a product of $p^{e-1}$ disjoint $p$-cycles on $B$ and fixes every element of $A$. Since $p \ge 2$, the fixed-point set of $g^{p^{e-1}}$ in $\{1, \dots, n+p^e\}$ is **precisely** $A$. Any permutation $\pi$ commuting with $g^{p^{e-1}}$ must preserve its fixed-point set $A$ and hence also its complement $B$; therefore $\pi \in \operatorname{Sym}(A) \times \operatorname{Sym}(B) = S_n \times S_{p^e}$.
5. Conversely, $S_n \times S_{p^e}$ is $H$-invariant (since $g \in \operatorname{Sym}(B)$), so its complement $S_{n+p^e} \setminus (S_n \times S_{p^e})$ is a disjoint union of $H$-orbits of size $p^e$.

Dropping all $H$-orbits outside $S_n \times S_{p^e}$ yields
$$a(n + p^e) \equiv \sum_{(\sigma, \tau) \in S_n \times S_{p^e}} \operatorname{ord}(\sigma, \tau) = \sum_{\tau \in S_{p^e}} \sum_{\sigma \in S_n} \operatorname{lcm}\big(\operatorname{ord}(\sigma), \operatorname{ord}(\tau)\big) = a(n) + \sum_{\tau \in S_{p^e} \setminus \{\mathrm{id}\}} b\big(n, \operatorname{ord}(\tau)\big) \pmod{p^e},$$
where the $\tau = \mathrm{id}$ term equals $\sum_{\sigma \in S_n} \operatorname{ord}(\sigma) = a(n)$. $\blacksquare$

---

### Lemma 2 (Divisibility of Conjugacy Classes of $p'$-Elements in $S_{p^e}$)

*Let $p$ be a prime and $e \ge 1$. For every non-identity permutation $\tau \in S_{p^e} \setminus \{\mathrm{id}\}$ with $p \nmid \operatorname{ord}(\tau)$, the size of the conjugacy class $C(\tau)$ of $\tau$ in $S_{p^e}$ is divisible by $p^e$. Consequently,*
$$\sum_{\substack{\tau \in S_{p^e} \setminus \{\mathrm{id}\} \\ p \nmid \operatorname{ord}(\tau)}} b\big(n, \operatorname{ord}(\tau)\big) \equiv 0 \pmod{p^e} \qquad \text{for all } n \ge 0.$$

**Proof.**
Let $\tau \in S_{p^e} \setminus \{\mathrm{id}\}$ have $m_i$ cycles of length $i$ for each $i \ge 1$, so that $\sum_{i \ge 1} i m_i = p^e$. Let $t := p^e - m_1 = \sum_{i \ge 2} i m_i$ be the number of points moved by $\tau$, and let $M := \sum_{i \ge 2} m_i$ be the number of cycles of length at least $2$.

Since $\tau \neq \mathrm{id}$, we have $2 \le t \le p^e$. Moreover,
$$2M = \sum_{i \ge 2} 2 m_i \le \sum_{i \ge 2} i m_i = t,$$
so $M \le \lfloor t/2 \rfloor \le t - 1$.

The size of the conjugacy class $C(\tau)$ in $S_{p^e}$ is
$$|C(\tau)| = \frac{(p^e)!}{m_1! \prod_{i \ge 2} i^{m_i} m_i!}.$$
Multiplying both sides by $\prod_{i \ge 2} i^{m_i}$ and rearranging factorials gives
$$|C(\tau)| \cdot \prod_{i \ge 2} i^{m_i} = \frac{(p^e)!}{(p^e - t)! \prod_{i \ge 2} m_i!} = p^e \binom{p^e - 1}{t - 1} \cdot \frac{(t - 1)!}{M!} \cdot \binom{M}{m_2, m_3, \dots}.$$
Every factor on the right-hand side is a positive integer:
- $1 \le t \le p^e$, so $\binom{p^e - 1}{t - 1} \in \mathbb{Z}_{>0}$;
- $0 \le M \le t - 1$, so $\frac{(t-1)!}{M!} \in \mathbb{Z}_{>0}$;
- $\sum_{i \ge 2} m_i = M$, so the multinomial coefficient $\binom{M}{m_2, m_3, \dots} = \frac{M!}{\prod_{i \ge 2} m_i!} \in \mathbb{Z}_{>0}$.

Hence $p^e \mid |C(\tau)| \cdot \prod_{i \ge 2} i^{m_i}$. Because $\operatorname{ord}(\tau) = \operatorname{lcm}\{i : m_i > 0\}$ and $p \nmid \operatorname{ord}(\tau)$, no cycle length $i$ with $m_i > 0$ is divisible by $p$, so $\gcd\!\big(p^e, \prod_{i \ge 2} i^{m_i}\big) = 1$. Therefore $p^e \mid |C(\tau)|$.

Finally, $b(n, \operatorname{ord}(\tau))$ depends only on $\operatorname{ord}(\tau)$, which is constant across each conjugacy class $C(\tau)$. Partitioning $\{\tau \in S_{p^e} \setminus \{\mathrm{id}\} : p \nmid \operatorname{ord}(\tau)\}$ into conjugacy classes of $S_{p^e}$, each class contributes $|C(\tau)| \cdot b(n, \operatorname{ord}(\tau)) \equiv 0 \pmod{p^e}$. $\blacksquare$

---

### Lemma 3 (Linear Growth of $v_p(b(n, g))$ When $p \mid g$)

*Let $p$ be a prime, $g \ge 1$ an integer with $p \mid g$, and $n \ge 0$ an integer. Then*
$$v_p\big(b(n, g)\big) \ge v_p(g) + \left\lceil \frac{\lfloor n / p \rfloor}{2} \right\rceil,$$
*where $v_p(\cdot)$ denotes the $p$-adic valuation.*

**Proof.**
Set $k := \lfloor n / p \rfloor$. Choose $k$ pairwise disjoint $p$-cycles $c_1, \dots, c_k \in S_n$ (for instance $c_r = ((r-1)p+1, \dots, rp)$ for $1 \le r \le k$), and let
$$E := \langle c_1, \dots, c_k \rangle \cong (\mathbb{Z}/p\mathbb{Z})^k \le S_n.$$
Then $E$ is an elementary abelian $p$-group of order $|E| = p^k$, and $w^p = \mathrm{id}$ for every $w \in E$.

For each $\pi \in S_n$, let $H_\pi := C_E(\pi) = \{w \in E : w \pi = \pi w\} \le E$ be the centralizer of $\pi$ in $E$. Define a binary relation $\sim$ on $S_n$ by
$$\pi \sim \pi' \iff \exists u \in E,\; \exists w \in H_\pi \text{ such that } \pi' = u \pi u^{-1} w.$$

**Step 1 ($\sim$ is an equivalence relation on $S_n$).**
- *Reflexivity:* Take $u = w = \mathrm{id}$.
- *Invariance of $H_\pi$:* Suppose $\pi' = u \pi u^{-1} w$ with $u \in E$ and $w \in H_\pi$. For any $v \in E$, because $E$ is abelian ($v u = u v$ and $v w = w v$),
  $$v \pi' v^{-1} = v u \pi u^{-1} w v^{-1} = u (v \pi v^{-1}) u^{-1} w.$$
  Thus $v \pi' v^{-1} = \pi' \iff v \pi v^{-1} = \pi$, so $H_{\pi'} = H_\pi$.
- *Symmetry:* If $\pi' = u \pi u^{-1} w$ ($u \in E, w \in H_\pi$), then $w^{-1} \in H_\pi = H_{\pi'}$ and $u^{-1} \in E$, and since $E$ is abelian,
  $$u^{-1} \pi' u w^{-1} = u^{-1}(u \pi u^{-1} w) u w^{-1} = \pi (u^{-1} w u) w^{-1} = \pi w w^{-1} = \pi,$$
  so $\pi' \sim \pi$.
- *Transitivity:* If $\pi_1 = u_1 \pi u_1^{-1} w_1$ ($u_1 \in E, w_1 \in H_\pi$) and $\pi_2 = u_2 \pi_1 u_2^{-1} w_2$ ($u_2 \in E, w_2 \in H_{\pi_1} = H_\pi$), then since $E$ is abelian,
  $$\pi_2 = u_2(u_1 \pi u_1^{-1} w_1)u_2^{-1} w_2 = (u_2 u_1) \pi (u_2 u_1)^{-1} (u_2 w_1 u_2^{-1}) w_2 = (u_2 u_1) \pi (u_2 u_1)^{-1} (w_1 w_2),$$
  with $u_2 u_1 \in E$ and $w_1 w_2 \in H_\pi$. Thus $\pi \sim \pi_2$.

Let $\mathcal{C}(\pi) := \{u \pi u^{-1} w : u \in E, w \in H_\pi\}$ denote the equivalence class of $\pi$.

**Step 2 ($\operatorname{lcm}(g, \operatorname{ord}(\cdot))$ is constant on $\mathcal{C}(\pi)$).**
Let $\pi' = u \pi u^{-1} w \in \mathcal{C}(\pi)$ with $u \in E$ and $w \in H_\pi$, and set $\rho := u \pi u^{-1}$. Then $\operatorname{ord}(\rho) = \operatorname{ord}(\pi)$, and since $w \in H_\pi = H_\rho$, the elements $\rho$ and $w$ commute with $w^p = \mathrm{id}$.
- For $D := \operatorname{lcm}(\operatorname{ord}(\rho), p)$, we have $(\rho w)^D = \rho^D w^D = \mathrm{id}$, so $\operatorname{ord}(\rho w) \mid \operatorname{lcm}(\operatorname{ord}(\rho), p)$.
- Conversely, $\rho = (\rho w) w^{-1}$ with $\rho w$ commuting with $w^{-1}$ and $(w^{-1})^p = \mathrm{id}$, so $\operatorname{ord}(\rho) \mid \operatorname{lcm}(\operatorname{ord}(\rho w), p)$.

Hence $\operatorname{lcm}(\operatorname{ord}(\pi'), p) = \operatorname{lcm}(\operatorname{ord}(\rho), p) = \operatorname{lcm}(\operatorname{ord}(\pi), p)$. Since $p \mid g$, we have $\operatorname{lcm}(g, p) = g$, and therefore
$$\operatorname{lcm}\big(g, \operatorname{ord}(\pi')\big) = \operatorname{lcm}\big(g, \operatorname{lcm}(\operatorname{ord}(\pi'), p)\big) = \operatorname{lcm}\big(g, \operatorname{lcm}(\operatorname{ord}(\pi), p)\big) = \operatorname{lcm}\big(g, \operatorname{ord}(\pi)\big).$$

**Step 3 ($p^{\lceil k/2 \rceil} \mid |\mathcal{C}(\pi)|$ for every $\pi \in S_n$).**
Consider the surjection $\Phi : E \times H_\pi \to \mathcal{C}(\pi)$ defined by $\Phi(u, w) := u \pi u^{-1} w$. For $(u_1, w_1), (u_2, w_2) \in E \times H_\pi$, using the commutativity of $E$ and the fact that $w_2 w_1^{-1} \in H_\pi$ commutes with $\pi$, we have
$$\Phi(u_1, w_1) = \Phi(u_2, w_2) \iff u_1 \pi u_1^{-1} w_1 = u_2 \pi u_2^{-1} w_2 \iff (u_2^{-1} u_1)\pi(u_2^{-1} u_1)^{-1}\pi^{-1} = w_2 w_1^{-1}.$$
Define the commutator $[u, \pi] := u \pi u^{-1} \pi^{-1}$ and set
$$K_\pi := \{u \in E : [u, \pi] \in H_\pi\}.$$
We check that $K_\pi$ is a subgroup of $E$ and that $\psi : K_\pi \to H_\pi$, $\psi(u) := [u, \pi]$, is a group homomorphism with $\ker(\psi) = H_\pi$:
- Clearly $\mathrm{id} \in K_\pi$.
- For $u_1, u_2 \in K_\pi$, the element $[u_2, \pi] \in H_\pi$ commutes with both $u_1 \in E$ and $\pi$, so
  $$[u_1 u_2, \pi] = u_1 (u_2 \pi u_2^{-1} \pi^{-1}) \pi u_1^{-1} \pi^{-1} = [u_2, \pi](u_1 \pi u_1^{-1} \pi^{-1}) = [u_1, \pi][u_2, \pi] \in H_\pi.$$
  Since $E$ is finite, closure under multiplication implies $K_\pi \le E$ and that $\psi$ is a group homomorphism.
- Its kernel is $\ker(\psi) = \{u \in K_\pi : u \pi u^{-1} \pi^{-1} = \mathrm{id}\} = \{u \in E : u \pi = \pi u\} = H_\pi$.

Now, for any fixed $(u_1, w_1) \in E \times H_\pi$, the solutions $(u_2, w_2) \in E \times H_\pi$ to $\Phi(u_2, w_2) = \Phi(u_1, w_1)$ are in bijection with $u := u_2^{-1} u_1 \in K_\pi$ (via $u_2 = u_1 u^{-1}$ and $w_2 = [u, \pi] w_1 \in H_\pi$). Thus every fiber of $\Phi$ has cardinality $|K_\pi|$, giving
$$|\mathcal{C}(\pi)| = \frac{|E| \cdot |H_\pi|}{|K_\pi|}.$$
By the First Isomorphism Theorem, $K_\pi / H_\pi \cong \operatorname{im}(\psi) \le H_\pi$, whence $|K_\pi| / |H_\pi| \le |H_\pi|$, i.e., $|K_\pi| \le |H_\pi|^2$. Also $K_\pi \le E$ gives $|K_\pi| \le |E|$. Combining both bounds:
$$|\mathcal{C}(\pi)| \ge \frac{|E| \cdot |H_\pi|}{|E|} = |H_\pi| \qquad \text{and} \qquad |\mathcal{C}(\pi)| \ge \frac{|E| \cdot |H_\pi|}{|H_\pi|^2} = \frac{|E|}{|H_\pi|}.$$
Multiplying these two inequalities yields $|\mathcal{C}(\pi)|^2 \ge |E| = p^k$, so $|\mathcal{C}(\pi)| \ge p^{k/2}$. Because $|E|$, $|H_\pi|$, and $|K_\pi|$ are all powers of $p$, $|\mathcal{C}(\pi)|$ is a power of $p$, and therefore $p^{\lceil k/2 \rceil} \mid |\mathcal{C}(\pi)|$.

**Step 4 (Conclusion).**
Partitioning $S_n$ into $\sim$-equivalence classes gives
$$b(n, g) = \sum_{\mathcal{C}} |\mathcal{C}| \cdot \operatorname{lcm}\big(g, \operatorname{ord}(\pi_{\mathcal{C}})\big).$$
In every summand, $p^{\lceil k/2 \rceil} \mid |\mathcal{C}|$ and $p^{v_p(g)} \mid \operatorname{lcm}(g, \operatorname{ord}(\pi_{\mathcal{C}}))$. Therefore
$$v_p\big(b(n, g)\big) \ge v_p(g) + \left\lceil \frac{k}{2} \right\rceil = v_p(g) + \left\lceil \frac{\lfloor n / p \rfloor}{2} \right\rceil. \qquad \blacksquare$$

---

## 3. Proof of Theorem 1 (Main Theorem)

### Part 1: Prime-Power Moduli $m = p^e$

Let $p$ be a prime and $e \ge 1$. Combining Lemma 1 and Lemma 2 gives, for every $n \ge 0$,
$$a(n + p^e) - a(n) \equiv \sum_{\substack{\tau \in S_{p^e} \\ p \mid \operatorname{ord}(\tau)}} b\big(n, \operatorname{ord}(\tau)\big) \pmod{p^e}.$$
For every $\tau$ in the sum on the right-hand side, we have $v_p(\operatorname{ord}(\tau)) \ge 1$. Applying Lemma 3 to each term gives
$$v_p\Big(b\big(n, \operatorname{ord}(\tau)\big)\Big) \ge 1 + \left\lceil \frac{\lfloor n / p \rfloor}{2} \right\rceil.$$
We require $1 + \lceil \lfloor n / p \rfloor / 2 \rceil \ge e$:
- If $e = 1$, this reads $1 + \lceil \lfloor n / p \rfloor / 2 \rceil \ge 1$, which holds for all $n \ge 0 = N_0(p)$.
- If $e \ge 2$, $\lceil \lfloor n / p \rfloor / 2 \rceil \ge e - 1 \iff \lfloor n / p \rfloor \ge 2(e - 1) - 1 = 2e - 3 \iff n \ge p(2e - 3) = N_0(p^e)$.

Thus for all $n \ge N_0(p^e)$, every summand is divisible by $p^e$, so
$$a(n + p^e) \equiv a(n) \pmod{p^e}.$$

**Special case $p^e = 2$:** Taking $p = 2, e = 1$ gives $a(n + 2) \equiv a(n) \pmod{2}$ for all $n \ge 0$. Since $a(0) = 1$ and $a(1) = 1$, induction yields $a(n) \equiv 1 \pmod{2}$ for all $n \ge 0$, i.e., period $1$ and preperiod $0$.

### Part 2: General Moduli $m \ge 1$

For $m = 1$, $a(n) \equiv 0 \pmod{1}$ for all $n \ge 0$, so $N_0(1) = 0, P_0(1) = 1$.

For $m \ge 2$, write the prime-power factorization $m = \prod_{i=1}^r p_i^{e_i}$. For each factor $p_i^{e_i}$, set $P_i := 1$ if $p_i^{e_i} = 2$ and $P_i := p_i^{e_i}$ otherwise. By Part 1, for every $i \in \{1, \dots, r\}$ and every $n \ge N_0(p_i^{e_i})$,
$$a(n + P_i) \equiv a(n) \pmod{p_i^{e_i}}.$$
Notice that
$$P_0(m) = \operatorname{lcm}_{1 \le i \le r} P_i = \begin{cases} m/2 & \text{if } m \equiv 2 \pmod{4}, \\ m & \text{otherwise}, \end{cases}$$
because the prime powers $p_i^{e_i}$ are pairwise coprime and the sole case where $P_i \neq p_i^{e_i}$ is when $2 \parallel m$ (i.e. $m \equiv 2 \pmod{4}$). Since $P_i \mid P_0(m)$, for every $n \ge N_0(m) = \max_{1 \le i \le r} N_0(p_i^{e_i})$ and every $i$, we have
$$a\big(n + P_0(m)\big) \equiv a(n) \pmod{p_i^{e_i}}.$$
By the Chinese Remainder Theorem,
$$a\big(n + P_0(m)\big) \equiv a(n) \pmod{m} \qquad \text{for all } n \ge N_0(m). \qquad \blacksquare$$

---

## 4. Remarks on Sharpness, Phase II Refinements, and Comparison with Skirrow's Proof

1. **Sharpness and Phase II optimal bounds (see `PHASE_II_REPORT.md` for complete proofs):**
   - *Pure periodicity for squarefree moduli:* For every prime $p$, $N_0(p) = 0$ is exact. Moreover, $P_{\min}(2) = 1 = P_0(2)$, and for every odd prime $p$, $a(0) = 1 \not\equiv 3 = a(2) \pmod p$ implies $P_{\min}(p) = p = P_0(p)$. By CRT, $P_{\min}(m) = P_0(m)$ and $N_{\min}(m) = 0$ for every squarefree $m$.
   - *Powers of $2$:* In Phase II (`PHASE_II_REPORT.md`, Theorems 2.2, 3.2, and 3.3), we prove rigorously that for every $e \ge 2$, $v_2(b(n, 2)) = \lfloor (n+2)/4 \rfloor + 1$ for all $n \ge 0$, $v_2(a(4e-7+2^e) - a(4e-7)) = e - 1$, and therefore **$N_{\min}(2^e) = 4e - 6$** and **$P_{\min}(2^e) = 2^e = P_0(2^e)$** for every $e \ge 2$.
   - *Odd prime powers:* In Phase II (`PHASE_II_REPORT.md`, Theorem 4.1), Lemma 3 is strengthened from $\lceil \lfloor n/p \rfloor / 2 \rceil$ to $\lfloor n/p \rfloor - \lfloor n/p^2 \rfloor$, improving the preperiod bound from $N_0(p^e) = p(2e - 3)$ to $N_1(p^e) = p(e - 1 + \lfloor (e - 2)/(p - 1) \rfloor)$ for $e \ge 2$. Whether $P_{\min}(p^e) = p^e$ for all odd primes $p$ and $e \ge 2$ remains open in general (rigorously verified for $3^2..3^6$, $5^2..5^3$, $7^2$, $11^2$, $13^2$).
2. **Comparison with Skirrow's Finite-State Machine Proof:**
   - On [OEISWiki](https://oeis.org/wiki/User:Natalia_L._Skirrow/A060014) (rev. oldid=1674661, edited 2026-09-11; crediting Peter Luschny), Natalia L. Skirrow proves eventual periodicity by truncating Alois P. Heinz's recurrence at $j \le m$ (using $j! \mid (n)_j$), observing that $(n)_j \bmod m$ has period dividing $m$, and applying a finite-state pigeonhole argument with state-space period bound $m^{m \cdot \text{A056793}(m) + 1}$, without giving a preperiod bound, a prime-power analysis, or the divisibility $P(m) \mid m$.
   - A minor refinement of Skirrow's truncation replaces $j \le m$ with the Kempner function $L = S(m)$ (smallest $L$ with $m \mid L!$), yielding state space $m^{1 + L |\mathcal{D}_L|}$.
   - By contrast, our group-theoretic proof (Theorem 1, sharpened in `PHASE_II_REPORT.md`) avoids the finite-state pigeonhole bound entirely and establishes the explicit period divisibility $P_{\min}(m) \mid P_0(m) \le m$ and the linear preperiod bound $N_{\min}(p^e) \le N_1(p^e) \le N_0(p^e)$.
