# Operation Cycle (OEIS A060014): Phase II Independent Peer Review

**Reviewer:** Claude (Opus 5.5) · **Date:** 2026-12-02 · **Reviewed:** `PHASE_II_REPORT.md` and the updated `PROOF.md`, `DISCOVERY.md`, `SOURCES.md`, `verify.py`
**Scripts kept:** `claude_review_check.py` (Phase I) and `claude_phase2_check.py` (this phase, 9.7 s). Neon's `verify.py` also passes (0.73 s). Nothing was published.

**How to read this review.** The numerical checks only support the hand proofs below; they are not proofs. Each claim is labelled **proved**, **checked (finite)** or **open**.

---

## 0. Verdicts by objective

| # | Claim | Verdict |
|---|---|---|
| 1 | P_min(2^e) = 2^e for every e ≥ 2 (Thm 2.2) | **Proof correct.** |
| 2 | Exact 2-adic valuation (Thm 3.2, Lemma 3.1, Thm 3.3) and N_min(2^e) = 4e−6 | **Proofs correct.** Two small gaps can be filled (§2). |
| 3 | Odd preperiod bound N₁(p^e) = p(e−1+⌊(e−2)/(p−1)⌋) (Thm 4.1, Cor 4.2) | **Proof correct.** |
| 4 | Hypothesis p \| g in Thm 4.1 | **Necessary.** Every use of the theorem in the report satisfies it (§1). |
| 5–6 | P_min(p^e) = p^e for odd p, e ≥ 2 | **New: proved for e = 2 and every odd p.** For e ≥ 3 it holds for every p with S₁(p) ≢ −1 (mod p), which covers all p ≤ 23 except 3 and 17 (§3). |
| 7 | Exact preperiod for odd prime powers | **Open.** In all 11 cases computed, N₁−1 ≤ N_min ≤ N₁. No formula is justified yet (§4). |
| 8 | Originality and literature | Partly verified. The main novelty risk is Thm 4.1, whose exponent matches a classical one (§5). |
| 9 | Errors and unsupported claims | All minor and fixable (§6). |
| 10 | Fit for the Journal of Integer Sequences | **Suitable after revision** (§7). |

---

## 1. Theorem 4.1 (the strengthened Lemma 3), checked line by line

The claim is v_p(|𝒞(π)|) ≥ k − ⌊k/p⌋, where k = ⌊n/p⌋. I checked each step.

- **Step 1.** For u ∈ K, πuπ⁻¹ = u[u,π]⁻¹ = uh with h ∈ H. Then [uh,π] = [u,π] because ψ is a homomorphism and h ∈ ker ψ. So T(K) ⊆ K. The report does not state this last equality; it should. Also (T−I)K ⊆ H and (T−I)H = 0, so (T−I)² = 0 on K, and H = K ∩ ker(T−I). ✔
- **Step 2.** For u ∈ K, πuπ⁻¹ lies in E. By uniqueness of disjoint-cycle decomposition, π sends each block B_i (i ∈ supp u) onto some block B_σ(i), and σ permutes I. ✔ K/H embeds into ker_W(T−I)²/ker_W(T−I) with kernel exactly H. ✔
- **Step 3.** A monomial cycle of length r acts with characteristic polynomial x^r − Λ, and this equals its minimal polynomial. The quotient has dimension 1 iff Λ = 1 and p \| r. ✔
- **Step 4.** The count gives dim(K/H) ≤ ⌊\|I\|/p⌋ ≤ ⌊k/p⌋, and ⌊k/p⌋ = ⌊n/p²⌋. ✔

**Corollary 4.2.** f(K) = K − ⌊K/p⌋ is nondecreasing. The least K with f(K) ≥ e−1 is e−1+⌊(e−2)/(p−1)⌋. ✔ For p = 2 this gives 4e−6, the same as before.

**Is p \| g required? Yes.**
- It is used in Lemma 3, Step 2: lcm(g, ord ·) is constant on a class only because lcm(ord, p) is, and that needs p \| g.
- Without it the bound fails. With g = 1, b(n,1) = a(n) is always odd. With p = 3, g = 2, v₃(b(n,2)) falls below the bound at n = 3, …, 8 (check [A′]).
- Every use in the report has p \| g: Thm 2.2 uses b(n,2) at p = 2; Thm 3.3 uses ord τ with 4 \| ord τ; Cor 4.2 only uses τ with p \| ord τ.

Check [A] confirms the bound for p ≤ 7, n ≤ 30.

---

## 2. The powers of 2

### Lemma 3.1 (T(2^e) is odd): correct, with one gap
The induction shows that the centraliser C(P_e) is contained in {id, z_e}. To conclude \|T ∩ C(P_e)\| = 1 you also need z_e ∈ C(P_e). This is easy: z^{(1)}z^{(2)} commutes with P^{(1)} × P^{(2)} because each z^{(j)} is central in its own factor, and it commutes with s because z^{(2)} = s z^{(1)} s⁻¹. Please add this line. (Check [C]: T(4) = 9, and T is odd for e ≤ 5.)

### Theorem 3.2 (v₂(b(n,d)) = ⌊(n+2)/4⌋ + 1 when v₂(d) = 1): correct
- The necessity half is right. Reaching dim(K/H) = ⌊k/2⌋ forces ⌊k/2⌋ σ-cycles of length 2, and Λ = 1 is automatic over F₂.
- **Gap:** the report asserts the converse (that the listed π do reach that dimension) and the class sizes without computing them. I computed them all:
  - n = 4r: H has dimension r and K = E, so \|𝒞\| = 2^r.
  - n = 4r+2: H has dimension r+1 and K has dimension 2r+1, so \|𝒞\| = 2^{r+1}.
  - n = 4r+3: for a transposition through y, c₀ ∉ K because [c₀,π] is a 3-cycle. This still gives \|𝒞\| = 2^{r+1}, and the 6 elements of S₃ form exactly 3 classes.

  All of these agree with the report and should be written out.
- Classes coming from different block pairings never merge, because u and w preserve every block.

Check [B] confirms exact equality for n ≤ 40 and d ∈ {2, 6, 10, 30}.

### Theorem 3.3 (N_min(2^e) = 4e−6): proved
- The terms with 4 \| ord τ have v₂ ≥ v+1 by Thm 4.1.
- The terms with v₂(ord τ) = 1 are each ≡ 2^v (mod 2^{v+1}).
- Their count T(2^e) is odd, so the sum has valuation exactly v. Since v ≤ e−1 when n ≤ 4e−7, the congruence mod 2^e is enough. ✔
- Preperiods do not depend on which period you use, so this gives the minimal preperiod.
- Part 3 (what happens for n ≥ 4e−6) is an informal remark. Its numerical example is right: a(12) − a(8) = 2⁴·466651735.

### Theorem 2.2 (P_min(2^e) = 2^e): proved
- The identity b(n,2) = a(n) + a_odd(n) holds, and b(n,2) ≡ 0 mod 2^e for n ≥ 4e−6.
- The factorisation \|C\|·∏i^{m_i} = (N+1)·N·C(N−1,t−2)·(t−2)!/∏m_i! is correct, with M ≤ ⌊t/3⌋ ≤ t−2.
- For t ≥ 5, (t−2)!/M! is a product of at least 2 consecutive integers, so it is even. A sum of odd parts can't equal 4, so t = 4 cannot occur. ✔
- Check [D] confirms the residues −1 and 2^{e−1}−1 for e ≤ 8.

---

## 3. New result: the minimal period for odd prime powers

The method of Thm 2.2 carries over to odd p. The difference is that the sum does not collapse to a single class; it reduces to one constant mod p.

**Definition.** For an odd prime p, let λ run over cycle types with every part ≥ 2 and coprime to p, and write t = \|λ\| (the number of moved points). Set

  S₁(p) := Σ_{2 ≤ t ≤ p+1} (−1)^t · R_λ · ord(λ) · (∏ i^{m_i})⁻¹ (mod p),  where R_λ := (t−2)! / ∏ m_i!.

R_λ is an integer: it equals 1 for t = 2, 3, and for t ≥ 4 we have ∏m_i! \| M! \| (t−2)!.

**Theorem C.** Let p be odd.
- (a) P_min(p²) = p² for **every** odd p.
- (b) If S₁(p) ≢ −1 (mod p), then P_min(p^e) = p^e for **every** e ≥ 3.

**Proof.**
1. **Reduce to p′-elements.** Write a_{p′}(n) = Σ_{p∤ord π} ord π. Then b(n,p) = a(n) + (p−1)a_{p′}(n). By Thm 4.1, b(n,p) ≡ 0 (mod p^e) for n ≥ N₁(p^e). So a(n) ≡ (1−p)·a_{p′}(n) there, and 1−p is a unit mod p^e.

2. **Factor out N.** Let p^{e−1} \| N with N = p^{e−1}v. For a non-identity p′-class λ in S_{N+1}:

   \|C_λ\|·ord λ = N·X_λ,  where X_λ = (N+1)·C(N−1, t−2)·R_λ·ord λ·(∏i^{m_i})⁻¹ is p-integral.

   Hence a_{p′}(N+1) ≡ 1 + p^{e−1}·v·Σ_λ X_λ (mod p^e), so only Σ X_λ mod p matters.

3. **Which classes survive mod p.**
   - If t ≥ 2p+3, R_λ ≡ 0: the factor (t−2)!/M! is a product of at least ⌈t/2⌉−2 ≥ p consecutive integers.
   - If p ≤ t−2 ≤ 2p, R_λ ≢ 0 requires v_p(∏ m_i!) = v_p((t−2)!). For p ≤ t−2 ≤ 2p−1 this needs some m_i ≥ p. For t−2 = 2p it needs two of them, or one m_i ≥ 2p, and either would force t > 2p+2.
   - So the only surviving class in that range is λ = (2^p), with t = 2p. For it, R = (2p−2)!/p! ≡ (p−2)! ≡ 1 (Wilson's theorem), and ord/∏ i^{m_i} = 2^{1−p} ≡ 1 (Fermat).

4. **Apply Lucas's theorem.** Write N−1 = (p−1) + x·p + …, where x is the second base-p digit of N−1.
   - For j ≤ p−1, C(N−1, j) ≡ (−1)^j.
   - C(N−1, 2p−2) ≡ C(p−1, p−2)·C(x, 1) ≡ −x.
   - Also N+1 ≡ 1.

   Therefore **Σ X_λ ≡ S₁(p) − x (mod p).**

5. **Compare two residue classes.** Take N = p^e w and N′ = N + p^{e−1}u with 1 ≤ u ≤ p−1, and w large enough that N+1 ≥ N₁(p^e). Then a_{p′}(N+1) ≡ 1, so

   a(N′+1) − a(N+1) ≡ (1−p)·p^{e−1}·u·(S₁(p) − x) (mod p^e).

   - **e = 2:** x = u−1. Pick u ∈ {1, 2} with u−1 ≢ S₁(p); this is possible because p ≥ 3. The difference is then nonzero mod p² for infinitely many w. So p is not an eventual period, and since P_min \| p², P_min = p².
   - **e ≥ 3:** p² \| N′, so x = p−1 ≡ −1, and the factor becomes S₁(p)+1. ∎

**Corollary.** P_min(m) = P₀(m) for every m whose odd part is cube-free. Together with Thm 2.2, this extends Neon's Cor 2.3 from odd squarefree parts to odd cube-free parts.

**Evidence and remaining gaps.**
- Check [E] confirms the reduction against direct computation for 3², 3³, 3⁴, 5², 5³, 7².
- Check [G] confirms the predicted residue u(S₁ − x) for every u at 3², 5², 7², 11², 3³, 5³, 7³, 3⁴.
- S₁(p) for p = 3, 5, 7, 11, 13, 17, 19, 23 is 2, 0, 5, 6, 4, 16, 7, 8. So S₁ ≡ −1 only for p = 3 and p = 17.
- **Open:** P_min(3^e) for e ≥ 8 (e ≤ 7 was checked directly, see [H] and Phase I), P_min(17^e) for e ≥ 3, and any larger prime with S₁(p) ≡ −1. These cases need a different residue class (for example n ≡ r ≠ 1 mod p^{e−1}). Neon's remark that "no fixed shift avoids cancellation" was premature: varying the digit u already settles e = 2.

**Attribution.** Theorem C is the reviewer's contribution and is not in Neon's package. It needs independent checking before anyone cites it.

---

## 4. Exact preperiods for odd prime powers

All values below are rigorous given Cor 4.2 (the N₀+2P₀ window method); the entries for 5⁴ and 7³ are new in check [F].

| p^e | 3² | 3³ | 3⁴ | 3⁵ | 3⁶ | 5² | 5³ | 5⁴ | 7² | 7³ | 11², 13² |
|---|---|---|---|---|---|---|---|---|---|---|---|
| N_min | 2 | 5 | 11 | 14 | 20 | 5 | 10 | **14** | 7 | 14 | p |
| N₁ | 3 | 6 | 12 | 15 | 21 | 5 | 10 | 15 | 7 | 14 | p |

- **Correction to Neon:** the pattern is not "N₁−1 only for p = 3". 5⁴ also gives N₁−1.
- **Observation (not a conjecture):** N₁−1 ≤ N_min ≤ N₁ in all 11 cases.
- **Why no formula yet:** an exact formula would need an odd-p version of Thm 3.2 and Lemma 3.1, and §3 shows that for odd p the leading terms cancel according to p-dependent constants such as S₁(p). I don't recommend proposing a formula from this data.
- **Unsupported:** the report's explanation that the off-by-one "reflects 3² \| b(2,3)" is not backed by any argument.

---

## 5. Originality and literature

**What I could verify.** Crossref confirms the Kim–Kim citation: *J. Combin. Theory Ser. A* 117(8) (2010) 1082–1094, doi:10.1016/j.jcta.2009.08.002. Its reference list includes:
- Chowla–Herstein–Moore, Canad. J. Math. 3 (1951) 328
- Ishihara–Ochiai–Takegahara–Yoshida, Ann. Comb. 5 (2001) 197; **add the page number**, which the report omits
- Ochiai, Hokkaido Math. J. 28 (1999) 71
- Grady–Newman, Contemp. Math. 166 (1994) 265

**What I could not verify.** zbMATH refused automated access, so none of the theorem *statements* attributed to these papers in `PHASE_II_REPORT.md` §4 are confirmed. The report says they were "examined", and should say whether the full texts were actually read.

**Novelty risk.** The exponent ⌊n/p⌋ − ⌊n/p²⌋ in Thm 4.1 is, by Neon's own account, the classical bound for t_p(n) = #{π : π^p = 1}. Kim–Kim's combinatorial proof is reportedly also an equivalence-class argument. So Thm 4.1 should be presented as **a weighted extension of a known bound by a related method**, with credit, unless a check of the texts shows the techniques differ.

**What looks new**, compared with the OEIS entry, Skirrow's wiki page (oldid=1674661), and the papers as described:
- the explicit results for a(n): P_min \| P₀(m), N_min(2^e) = 4e−6, and the N₁ bound;
- the exact b(n,2) valuation and the minimal-period results.

**Priority.** Skirrow's wiki proof (2026-08-31) is the first proof of the qualitative conjecture. It is not peer-reviewed, but any paper must cite it as prior.

---

## 6. Errors and unsupported claims (all fixable)

1. Thm 4.1, Step 1: the argument that T(K) ⊆ K is missing the line [uh,π] = [u,π].
2. Lemma 3.1: the proof never checks that z_e is in C(P_e).
3. Thm 3.2: the converse (that the listed π have \|𝒞\| = 2^q) is asserted but not computed. See §2 for the computation.
4. §1 comparison: the "3² \| b(2,3)" explanation is unsupported. The pattern also appears at 5⁴.
5. §3 "Status of odd prime powers": now largely superseded by Theorem C.
6. §4 literature: paper contents are stated without evidence of having been read, and a page number is missing.
7. Thm 3.3(3) is an informal remark, not a theorem part. It should be labelled as a remark.

I found **no errors that invalidate a stated theorem.**

---

## 7. Is it ready for the Journal of Integer Sequences?

**Fit with the journal.** It fits JIS well: elementary proofs that settle an OEIS conjecture, with explicit and partly sharp constants.

**Strengths:**
- a clean, self-contained proof of eventual periodicity with period dividing m;
- exact minimal period and preperiod for every power of 2;
- linear preperiod bounds.

**Needed before submission:**
1. Read and cite the t_p(n) literature properly, and position Thm 4.1 against it.
2. Cite Skirrow's proof as prior to the qualitative result.
3. Write out the missing proof steps from §6.
4. State the odd-prime-power period result accurately: Thm C if it is adopted, with the open cases listed.
5. Present the exact odd preperiod as an open problem.
6. Name a responsible human author and disclose AI assistance, according to the journal's current policy (not checked here).

**My assessment.** With these revisions the paper is a plausible JIS submission. Whether to accept it is the referees' and editors' decision.

---

## 8. Reproducibility
`python3 -I claude_phase2_check.py` runs blocks [A]–[H] in about 10 s using only the standard library. `python3 -I claude_review_check.py` reproduces the Phase I checks.
