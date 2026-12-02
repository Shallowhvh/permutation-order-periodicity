# Sources & Attribution — Operation Cycle (OEIS A060014)

## Primary OEIS & Conjecture Sources

1. **OEIS Foundation Inc.**, Entry [A060014](https://oeis.org/A060014): *Sum of orders of all permutations of n letters*. Authored by N. J. A. Sloane (Mar 17, 2001), with extensions by Vladeta Jovovic (Mar 18, 2001) and Alois P. Heinz (Feb 14, 2013).
   - **Conjecture:** Isaac Saffold (Dec 1, 2019), comment on [OEIS A060014](https://oeis.org/A060014): *"Conjecture: This sequence eventually becomes cyclic mod m for all m."*
   - **Prior proof record:** Natalia L. Skirrow (Aug 31, 2026), comment on [OEIS A060014](https://oeis.org/A060014): *"This is true; see the OEISwiki link for a proof based on Alois P. Heinz's program."*
   - **Recurrence:** Alois P. Heinz (Jul 11, 2017), Maple program on [OEIS A060014](https://oeis.org/A060014) introducing the two-variable recurrence $b(n, g) = \sum_{j=1}^n (j-1)! \binom{n-1}{j-1} b(n-j, \operatorname{lcm}(g, j))$.
2. **Natalia L. Skirrow**, [User:Natalia L. Skirrow/A060014](https://oeis.org/wiki/User:Natalia_L._Skirrow/A060014), OEISWiki (rev. oldid=1674661, edited Sept 11, 2026; crediting Peter Luschny). Truncates Heinz's recurrence at $j \le m$ (using $j! \mid (n)_j$) and derives eventual periodicity via a finite-state machine with state-space bound $m^{m \cdot \text{A056793}(m) + 1}$. *(Note: The page is publicly accessible, though our automated browsing tool returned an access error during retrieval; search snippets of its method were seen, and our proofs in `PROOF.md` and `PHASE_II_REPORT.md` were derived independently.)*

## Group-Action Congruences & Root-Counting Literature (Examined in Phase II)

3. **S. Chowla, I. N. Herstein, and W. K. Moore**, *On Recursions Connected With Symmetric Groups I*, [Canadian Journal of Mathematics](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/on-recursions-connected-withsymmetric-groups-i/49CF2834F0DE96421BA69C385BB3FE29) 3 (1951), 328–334 (DOI: `10.4153/CJM-1951-038-3`).
4. **Leo Moser and Max Wyman**, *On solutions of $x^d = 1$ in symmetric groups*, [Canadian Journal of Mathematics](https://sites.math.rutgers.edu/~zeilberg/akherim/moser1955.pdf) 7 (1955), 159–168 (DOI: `10.4153/CJM-1955-021-8`).
5. **Gian-Carlo Rota and Bruce E. Sagan**, *Congruences derived from group action*, European Journal of Combinatorics 1 (1980), 67–76 (listed on [Bruce Sagan's publication list](https://users.math.msu.edu/users/bsagan/Papers/Old/1list.html)).
6. **Bruce E. Sagan**, *Congruences via Abelian groups*, Journal of Number Theory 20(2) (1985), 210–237 (DOI: `10.1016/0022-314X(85)90041-1`; listed on [OEISWiki CiteSa](https://oeis.org/wiki/CiteSa) and [Bruce Sagan's publication list](https://users.math.msu.edu/users/bsagan/Papers/Old/1list.html)).
7. **M. Grady and M. Newman**, *Some divisibility properties of the subgroup counting function for free products*, Mathematics of Computation 58 (1992), 347–353; and *Residue periodicity in subgroup counting functions*, Contemporary Mathematics 166 (1994), 265–273 (cited in [RIMS Kokyuroku 1926](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1926-01.pdf)).
8. **M. Katsurada, Y. Takegahara, and T. Yoshida**, *The number of homomorphisms from a finite abelian group to a symmetric group*, Communications in Algebra 28 (2000), 2271–2290 (cited in [RIMS Kokyuroku 1926](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1926-01.pdf)).
9. **H. Ishihara, H. Ochiai, Y. Takegahara, and T. Yoshida**, *$p$-divisibility of the number of solutions of $x^p = 1$ in a symmetric group*, Annals of Combinatorics 5 (2001) (cited in [RIMS Kokyuroku 1926](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1926-01.pdf)).
10. **Dongsu Kim and Jang Soo Kim**, *A combinatorial approach to the power of 2 in the number of involutions*, [Journal of Combinatorial Theory, Series A](https://mathsci.kaist.ac.kr/~dskim/papers/powerof2.pdf) 117 (2010), 1082–1094 (DOI: `10.1016/j.jcta.2009.08.002`).

## Related Permutation-Order Literature

11. **Paul Erdős and Pál Turán**, *On some problems of a statistical group theory, III–IV*, Acta Math. Acad. Sci. Hungar. 18 (1967), 309–320 and 19 (1968), 413–435 (cited on [OEIS A060014](https://oeis.org/A060014)).
12. **Eric Schmutz**, *Proof of a conjecture of Erdős and Turán*, Journal of Number Theory 31(3) (1989), 260–271 (cited on [OEIS A060014](https://oeis.org/A060014)).
13. **William M. Y. Goh and Eric Schmutz**, *The expected order of a random permutation*, Bulletin of the London Mathematical Society 23(1) (1991), 34–42 (cited on [OEIS A060014](https://oeis.org/A060014)).
14. **Richard Stong**, *The Average Order of a Permutation*, The Electronic Journal of Combinatorics 5(1) (1998), #R41 (cited on [OEIS A060014](https://oeis.org/A060014)).
15. **Manoj Kumar Singh**, *Odd square roots and the sum of element orders on $S_n$ and $A_n$*, [arXiv:2609.05805](https://arxiv.org/html/2609.05805v1) [math.GM], Sept 5, 2026 (cited on [OEIS A060014](https://oeis.org/A060014) and [OEIS A060015](https://oeis.org/A060015)).

## Attribution for Deliverables

- `PROOF.md`: Phase I group-theoretic proof of Theorem 1 (Lemmas 1–3) with corrected attribution and Phase II cross-references.
- `PHASE_II_REPORT.md`: Phase II proofs (Theorem 4.1 strengthened Lemma 3 & $N_1(p^e)$, Theorems 3.2–3.3 exact $v_2(b(n,2))$ and sharpness $N_{\min}(2^e) = 4e - 6$, Theorem 2.2 minimal period $P_{\min}(2^e) = 2^e$), literature overlap review, and peer-review corrections.
- `verify.py`: Independent Python 3 verification script (0.73 s runtime, standard library only) using rigorous $[0, N_1(m) + 2P_0(m))$ finite-window verification across 48 moduli.
- `DISCOVERY.md`: Updated synthesis of Phase I & II results, originality assessment, and remaining open questions.
