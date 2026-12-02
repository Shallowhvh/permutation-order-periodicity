# Operation Cycle (OEIS A060014): Final Independent Mathematical Review

**Reviewer:** Claude (Opus 5.5) · **Date:** 2026-12-02
**Scope:** `PHASE_III_REPORT.md` and the whole package (`PROOF.md`, `PHASE_II_REPORT.md`, `DISCOVERY.md`, `SOURCES.md`, `verify*.py`).
**Computation:** about 24 s in total. My new script `claude_final_check.py` took 4.9 s; Neon's `verify_phase3.py` took 18.7 s and passes. Neon's script must be run from its own folder (it imports `verify`), so it fails under `python3 -I`.
**Nothing was published or submitted.**

---

## 0. Verdict

**The minimal-period theorem is correct.** For every m ≥ 1,

  P_min(m) = m/2 if m ≡ 2 (mod 4), and P_min(m) = m otherwise.

I rebuilt every step of the Universal Δ^p Theorem (Phase III Thm 1.1) by hand and found **no gap**. The remaining issues are about presentation, notation and literature. None affects correctness.

| Objective | Result |
|---|---|
| 1. Reconstruct the Δ^p theorem | Done; every step is valid (§1) |
| 2. All contributions except λ = (2^p) vanish mod p^e | Verified for both the A sum and the B sum (§1, Steps 4–5) |
| 3. Hypotheses on N; passage from a_{p′} to a | Correct: needs p^e \| N and N ≥ N₁(p^e) (§2) |
| 4. Every proper divisor of the period is ruled out | Correct (§3) |
| 5. CRT step for composite m | Correct (§3) |
| 6. Counterexamples and hidden assumptions | None found (§4) |
| 7. Already published? | No publication found; the search was limited (§5) |
| 8. Ready for the Journal of Integer Sequences? | Mathematically ready; **needs one consolidated manuscript and the revisions in §6** |

---

## 1. Reconstruction of Theorem 1.1

**Setting.** p is an odd prime, e ≥ 2, h = p^{e−1}, and N = p^e·w with N ≥ N₁(p^e).

**Step 1: reduce to permutations of order prime to p.** Let a_{p′}(n) be the sum of ord π over π ∈ S_n with p ∤ ord π.
- b(n,p) = a(n) + (p−1)·a_{p′}(n). This is exact: lcm(p, o) is p·o when p ∤ o, and o when p \| o.
- Strengthened Lemma 3 with g = p (so the hypothesis p \| g holds) gives v_p(b(n,p)) ≥ 1 + ⌊n/p⌋ − ⌊n/p²⌋. This is ≥ e for n ≥ N₁ (Cor 4.2).
- So a(n) ≡ (1−p)·a_{p′}(n) at all 2(p+1) points used, because they are all ≥ N ≥ N₁. ✔

**Step 2: binomial expansion.** A p′-element of S_n is determined by its support T, with \|T\| = t, and a p′-derangement on T of the same order. Hence

  a_{p′}(n) = Σ_t C(n,t)·f_p(t),

where f_p(t) is the sum of orders of the p′-derangements of S_t (f_p(0) = 1, f_p(1) = 0). ✔
- Applying Δ^p to C(n,t) gives C(n, t−p), so (Δ^p a_{p′})(n) = Σ_s C(n,s)·f_p(p+s). ✔
- By Vandermonde, C(N+h, s) − C(N, s) = Σ_{j≥1} C(h,j)·C(N, s−j). Splitting off j = s gives the A sum; j < s gives the B sum. ✔

**Step 3: the valuation bound.** For a p′-derangement class, ∏ i^{m_i} is prime to p and ∏ m_i! divides M!, with M ≤ ⌊t/2⌋. So

  v_p(f_p(t)) ≥ G(t) := v_p(t!) − v_p(⌊t/2⌋!) = Σ_{r≥1} ⌈⌊t/p^r⌋/2⌉.

The last equality uses ⌊⌊x⌋/2⌋ = ⌊x/2⌋. The bounds G ≥ 1 for t ≥ p+1 and G ≥ 3 for t ≥ p²+p (with p ≥ 3) both hold. ✔ *(Check [1] confirms the bound for p = 3, 5, 7 and t ≤ 30.)*

**Step 4: the A sum.** Kummer gives v_p C(p^{e−1}, s) = e−1−v_p(s).
- **1 ≤ s ≤ p−1:** valuation ≥ (e−1) + 1. ✔
- **s = p:** C(p^{e−1}, p) = p^{e−2}·C(p^{e−1}−1, p−1), and the second factor is ≡ 1 mod p by Lucas, so C(p^{e−1}, p) ≡ p^{e−2} (mod p^{e−1}).

  In f_p(2p), v_p((2p)!) = 2. A class escapes divisibility by p² only if some m_i ≥ p. Since i ≥ 2 and i·m_i ≤ 2p, that forces λ = (2^p). Its contribution is 2·(2p−1)⋯(p+1)·p/2^{p−1}, which is ≡ −2p (mod p²) by Wilson and Fermat.

  Multiplying, the cross terms are divisible by p^e, so this term is ≡ −2p^{e−1}. ✔ *(Check [2] confirms f_p(2p) ≡ −2p mod p² by full enumeration for every odd p ≤ 23.)*
- **p < s ≤ p^{e−1}, with v_p(s) = α:** we need G(p+s) ≥ α+1.
  - α = 0: holds since p+s ≥ p+1.
  - α = 1: s ≥ 2p, so p+s ≥ 3p and G ≥ 2.
  - α = 2: p+s ≥ p²+p, so G ≥ 3.
  - α ≥ 3: G ≥ (3^{α−1}+1)/2 ≥ α+1.

  The endpoint s = p^{e−1}, where C(h,s) = 1, is covered by α = e−1. ✔

**Step 5: the B sum.** Take a term with s ≥ 2 and 1 ≤ j ≤ min(s−1, h). Let α = v_p(s−j) and β = v_p(j) ≤ e−1.
- **α ≥ e:** then s−j ≥ p^e, so G(p+s) ≥ ⌈p^{e−1}/2⌉ ≥ e, and f_p(p+s) alone is ≡ 0. ✔
- **α ≤ e−1:** C(N, s−j) = (N/(s−j))·C(N−1, s−j−1) has valuation ≥ e−α, because v_p(N) ≥ e. The total valuation is at least e + (e−1−α−β+G).
  - Since e ≥ 2, it is enough that G(p+s) ≥ α+β−1, a weaker requirement than needed.
  - With c = max(α, β) we have p+s ≥ p+p^c+1, and the three cases c ≤ 1, c = 2 and c ≥ 3 all hold. At c = 3 the inequality (3²+1)/2 ≥ 5 is tight but true. ✔

*(Check [4] evaluates the A and B sums directly from the expansion, independently of a(n). It gives A ≡ −2p^{e−1} and B ≡ 0 at 3², 3³, 3⁴, 3⁷, 5², 5³, 7², 7³.)*

**Step 6: conclusion.**
- The difference is (1−p)(−2p^{e−1}) ≡ −2p^{e−1}, which is not ≡ 0 mod p^e because p is odd. ✔
- If p^{e−1} were an eventual period, then Δ^p a, which is a fixed linear combination of p+1 shifts, would also have period p^{e−1} eventually. That contradicts the nonzero residue for large w. ✔ *(Check [5] confirms the congruence directly on a(n) mod p^e, for two values of w each, at 3², 3³, 3⁴, 3⁵, 5², 5³, 7², 7³, 11².)*

**The method.** Taking Δ^p wipes out every derangement size t ≤ p and leaves the single class (2^p) as the only term below p^e. This is what removes the exceptional primes (3 and 17) left open by my Theorem C in Phase II. It is a genuine improvement on Theorem C and makes it unnecessary.

---

## 2. Hypotheses and the passage back to a(n)

- **p^e \| N** is used in Step 5, through v_p C(N, s−j) ≥ e−α. If only p^{e−1} \| N, that bound drops by one and the B sum is no longer controlled. The theorem only needs infinitely many N, so the hypothesis costs nothing.
- **N ≥ N₁(p^e)** is used only in Step 1, so that all evaluation points lie where a ≡ (1−p)·a_{p′}.
- **Δ^p is linear:** this is what lets the congruence pass from a_{p′} to a (multiplying by the unit 1−p). ✔
- **Only odd p is used:** in Step 4 (Fermat with 2^{p−1}) and in Step 6 (−2 is a unit). For p = 2 the residue −2·2^{e−1} ≡ 0, so the theorem rightly excludes p = 2, which Phase II Thm 2.2 covers instead.

---

## 3. Proper divisors and the CRT step

- **Proper divisors.** Phase I Theorem 1 shows p^e is an eventual period, so P_min(p^e) divides p^e. Every proper divisor of p^e divides p^{e−1}, and p^{e−1} is excluded. So P_min = p^e. ✔
- **Small prime powers.** P_min(2) = 1, since a(n) is odd. For odd p, P_min(p) = p, because a(0) = 1 and a(2) = 3 are different mod p. P_min(2^e) = 2^e for e ≥ 2 by Phase II Thm 2.2, which I verified in Phase II.
- **CRT.**
  - A sequence of residues mod m is eventually periodic with period P iff each of its prime-power components is. The set of eventual periods is exactly the set of multiples of the minimal one. So P_min(m) = lcm over prime powers of P_min(p^e). ✔
  - For m ≡ 2 (mod 4) this gives lcm(1, P_min(odd part)) = m/2, and otherwise it gives m. m = 1 gives 1. ✔
  - The phrase in the report about "preperiod invariance" belongs to the preperiod statement, not this one. It is harmless.

---

## 4. Counterexamples and hidden assumptions

I found none. Here is what I checked:
- **Direct a(n) computation** (Heinz recurrence mod m), not only the derangement expansion; check [5].
- **The expansion itself:** a_{p′}(n) = Σ C(n,t)·f_p(t) holds exactly for p = 3, 5 and n ≤ 18, compared against a class-by-class sum; check [3].
- **Over many moduli:** P_min = P₀ was already confirmed directly in Phases I–III for 48 moduli and 12 odd prime powers. Given the CRT reduction (§3), separate composite checks would add nothing.
- **Conventions:** the offset a(0) = 1 does not affect eventual behaviour. The minimal eventual period is the standard notion, so no convention-dependent loophole exists.
- **Dependencies:** the proof chain relies on Phase I Theorem 1, Strengthened Lemma 3 / Cor 4.2 and Phase II Thm 2.2. I verified each of them in my earlier reviews. No result is used outside its stated hypotheses; in particular p \| g holds wherever Lemma 3 is applied.

---

## 5. Has this been published before?

**What I searched:**
- the OEIS A060014 entry;
- Skirrow's OEIS-wiki proof (rev. 1674661), which gives eventual periodicity and a period bound of m^{m·A056793(m)+1}, but **no exact period and no preperiod**;
- two web searches, one extended and one standard, for periodicity mod m and minimal-period results on the sum of permutation orders (Sept–Nov 2026 arXiv and older).

**What I found:** nothing stating P_min(m), the explicit preperiods, or N_min(2^e) = 4e−6. The nearest items are not about periodicity: arXiv:2611.29409 (mean orders of even and odd permutations) and arXiv:1807.10450 and 1702.07406 (counting permutations by order).

**Note for SOURCES.md:** the search now shows arXiv:2611.29409 does exist. It could be restored as a related reference, with its authors.

**Caveat:** zbMATH refused automated access, and Neon reports that several of the classical papers were read only in snippets. "Not previously published" is therefore an assessment, not a certainty. A human author should check MathSciNet/zbMATH for "symmetric group" + "sum of element orders" + "congruence/periodic" before submitting.

**Overlap to disclose:** the exponent ⌊n/p⌋ − ⌊n/p²⌋ in Lemma 3 and its equivalence-class method appear to be classical, from the work on #{π : π^p = 1}: Chowla–Herstein–Moore 1951, Grady–Newman 1992/94, Ishihara–Ochiai–Takegahara–Yoshida 2001, Kim–Kim 2010. Phase III §5 already presents Lemma 3 as a weighted extension of this bound. That is the right framing; keep it.

---

## 6. Revisions needed before human academic review

**A. Manuscript (essential)**
1. **Write one self-contained paper.** The results are spread over four reports with superseded parts: the Phase I sharpness claim, Phase II §3 "open", and Theorem C. JIS referees need one linear document:
   - definitions and Heinz's recurrence;
   - Lemmas 1–2;
   - Lemma 3 (strengthened);
   - the explicit preperiod bound;
   - the exact 2-adic results (Thm 3.2, Lemma 3.1, Thm 3.3);
   - the period theorems (Thm 2.2 and Thm 1.1);
   - the CRT corollary;
   - open problems (the exact odd preperiod).
2. **Notation clashes:**
   - g is both the parameter of b(n,g) and the valuation function g(t); rename the function, for example G(t).
   - a is both the sequence and the valuation v_p(s−j); use α and β.
   - M is used for a cycle count and for a multiple of 2^e; N is a modulus multiple in one place and a bound in another.
3. **State all hypotheses inside each theorem:** p \| g; N ≡ 0 (mod p^e); N ≥ N₁; p odd.
4. **Add the one-line arguments currently left implicit:**
   - P_min(m) = lcm of P_min(p^e) needs a short justification;
   - say explicitly that the minimal period divides every eventual period.
5. **Prefer printed proofs to computer checks.** Put the verification scripts in an appendix or a repository as supporting evidence. The proofs do not depend on them, and the paper should say so.

**B. Attribution and literature (essential)**
6. Cite Saffold (conjecture), Heinz (recurrence) and Skirrow (first proof of eventual periodicity; also credit Luschny).
7. **Read in full** at least Kim–Kim 2010, Ishihara–Ochiai–Takegahara–Yoshida 2001 and Grady–Newman 1992/1994. Then state exactly which parts of Lemma 3 and its method are known.
8. Credit Phase II Theorem C (the reviewer's) in the acknowledgements as superseded intermediate work, or simply drop it.

**C. Authorship and process (essential)**
9. A human author must take responsibility for the paper and check every proof personally. This review is no substitute for referee review.
10. Disclose AI assistance according to JIS's current policy, which I did not check.
11. Do not submit until the author has done this.

**D. Optional**
12. List the open problem with its data: N₁−1 ≤ N_min(p^e) ≤ N₁ in all 12 computed odd cases.
13. Propose an OEIS comment or formula for A060014: "a(n) mod m has eventual period exactly m (m/2 if m ≡ 2 mod 4)". Submit it only after peer review or with a link to the preprint.

---

## 7. Assessment for the Journal of Integer Sequences

The package settles more than the original OEIS question:
- the **exact minimal eventual period of A060014 modulo every m**;
- the **exact preperiod modulo every power of 2**;
- **explicit linear preperiod bounds** for odd prime powers.

The proofs are elementary and checkable, which suits JIS well. **Mathematical readiness: yes.** **Submission readiness: not yet.** It needs the single manuscript, the full literature reading and human authorship described in §6. After that I would expect it to be a strong JIS submission. Acceptance is the referees' decision.

---

## 8. Files
- `claude_final_check.py`: this review's checks [1]–[5] (4.9 s, standard library).
- `claude_phase2_check.py`, `claude_review_check.py`: earlier review checks, kept unchanged.
- Neon's `verify.py` and `verify_phase3.py` both pass. Run `verify_phase3.py` without `-I` from the package folder.
